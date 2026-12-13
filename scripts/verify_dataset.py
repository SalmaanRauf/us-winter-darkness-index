#!/usr/bin/env python3
"""Verify integrity, parity, NOAA solar math, and headline findings for the
2026 US Winter Darkness Index dataset (https://calibrate.day/studies/us-winter-darkness-index).

Zero third-party dependencies (Python 3.9+ standard library only).
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import math
import sys
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

REPO_ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = REPO_ROOT / "data" / "us-winter-darkness-index-2026.csv"
JSON_PATH = REPO_ROOT / "data" / "us-winter-darkness-index-2026.json"
LIVE_JSON_URL = "https://calibrate.day/studies/us-winter-darkness-index/data.json"

REQUIRED_CSV_COLUMNS = [
    "rank_latest_sunrise",
    "population_rank",
    "city",
    "state",
    "population",
    "latitude",
    "longitude",
    "iana_timezone",
    "solstice_date",
    "civil_dawn_local",
    "sunrise_local",
    "solar_noon_local",
    "sunset_local",
    "daylight_minutes",
    "daylight_hours",
    "minutes_dark_after_7am",
    "solar_noon_offset_minutes",
    "rank_earliest_sunset",
    "rank_shortest_daylight",
    "calibrate_light_url",
]


def parse_12h_to_minutes(label: str) -> int:
    time_part, meridiem = label.strip().split(" ")
    hour_str, minute_str = time_part.split(":")
    hour = int(hour_str)
    minute = int(minute_str)
    if meridiem == "PM" and hour != 12:
        hour += 12
    elif meridiem == "AM" and hour == 12:
        hour = 0
    elif meridiem not in {"AM", "PM"}:
        raise ValueError(f"Unexpected meridiem in {label!r}")
    return hour * 60 + minute


def noaa_solstice_minutes(lat: float, lon: float, tz_name: str, date_str: str) -> dict[str, int]:
    """Independent NOAA solar position check for civil dawn (-6 deg),
    sunrise/sunset (-0.833 deg), and solar noon in local standard time minutes.
    """
    year, month, day = map(int, date_str.split("-"))
    tz = ZoneInfo(tz_name)
    local_noon = dt.datetime(year, month, day, 12, 0, tzinfo=tz)
    tz_offset_hours = local_noon.utcoffset().total_seconds() / 3600.0

    # Julian Day at 12:00 UTC on date
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12 * a - 3
    jdn = day + ((153 * m + 2) // 5) + 365 * y + y // 4 - y // 100 + y // 400 - 32045
    jd = float(jdn)
    t = (jd - 2451545.0) / 36525.0

    l0 = (280.46646 + t * (36000.76983 + 0.0003032 * t)) % 360.0
    m_anom = 357.52911 + t * (35999.05029 - 0.0001537 * t)
    ecc = 0.016708634 - t * (0.000042037 + 0.0000001267 * t)
    m_rad = math.radians(m_anom)
    eq_center = (
        math.sin(m_rad) * (1.914602 - t * (0.004817 + 0.000014 * t))
        + math.sin(2 * m_rad) * (0.019993 - 0.000101 * t)
        + math.sin(3 * m_rad) * 0.000289
    )
    true_long = l0 + eq_center
    omega = 125.04 - 1934.136 * t
    app_long = true_long - 0.00569 - 0.00478 * math.sin(math.radians(omega))

    mean_obliq = 23.0 + (26.0 + (21.448 - t * (46.815 + t * (0.00059 - t * 0.001813))) / 60.0) / 60.0
    corr_obliq = mean_obliq + 0.00256 * math.cos(math.radians(omega))
    decl_rad = math.asin(math.sin(math.radians(corr_obliq)) * math.sin(math.radians(app_long)))

    y_var = math.tan(math.radians(corr_obliq / 2.0)) ** 2
    l0_rad = math.radians(l0)
    eq_time = 4.0 * math.degrees(
        y_var * math.sin(2.0 * l0_rad)
        - 2.0 * ecc * math.sin(m_rad)
        + 4.0 * ecc * y_var * math.sin(m_rad) * math.cos(2.0 * l0_rad)
        - 0.5 * y_var * y_var * math.sin(4.0 * l0_rad)
        - 1.25 * ecc * ecc * math.sin(2.0 * m_rad)
    )

    solar_noon_min = 720.0 - 4.0 * lon - eq_time + tz_offset_hours * 60.0

    def hour_angle_deg(zenith_deg: float) -> float:
        lat_rad = math.radians(lat)
        cos_ha = (
            math.cos(math.radians(zenith_deg)) / (math.cos(lat_rad) * math.cos(decl_rad))
            - math.tan(lat_rad) * math.tan(decl_rad)
        )
        cos_ha = max(-1.0, min(1.0, cos_ha))
        return math.degrees(math.acos(cos_ha))

    ha_sunrise = hour_angle_deg(90.833)
    ha_civil = hour_angle_deg(96.0)

    return {
        "civilDawnMin": round(solar_noon_min - 4.0 * ha_civil),
        "sunriseMin": round(solar_noon_min - 4.0 * ha_sunrise),
        "solarNoonMin": round(solar_noon_min),
        "sunsetMin": round(solar_noon_min + 4.0 * ha_sunrise),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify the 2026 US Winter Darkness Index dataset.")
    parser.add_argument(
        "--check-live",
        action="store_true",
        help="Also fetch live calibrate.day data.json and confirm exact parity.",
    )
    args = parser.parse_args()

    errors: list[str] = []

    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != REQUIRED_CSV_COLUMNS:
            errors.append(f"CSV header mismatch: {reader.fieldnames}")
        csv_rows = list(reader)

    with JSON_PATH.open("r", encoding="utf-8") as f:
        payload = json.load(f)

    json_rows = payload.get("rows", [])

    if len(csv_rows) != 100:
        errors.append(f"Expected 100 CSV rows, found {len(csv_rows)}")
    if payload.get("cityCount") != 100 or len(json_rows) != 100:
        errors.append(f"Expected 100 JSON rows (cityCount=100), found cityCount={payload.get('cityCount')}, rows={len(json_rows)}")
    if payload.get("solsticeDate") != "2026-12-21":
        errors.append(f"Unexpected solsticeDate: {payload.get('solsticeDate')}")
    if payload.get("referenceWakeTime") != "07:00":
        errors.append(f"Unexpected referenceWakeTime: {payload.get('referenceWakeTime')}")

    seen_cities: set[tuple[str, str]] = set()
    max_noaa_diff = 0

    for idx, (c_row, j_row) in enumerate(zip(csv_rows, json_rows), start=1):
        rank = int(c_row["rank_latest_sunrise"])
        if rank != idx or j_row["rank"] != idx:
            errors.append(f"Row {idx}: rank mismatch csv={rank} json={j_row['rank']}")

        city_key = (c_row["city"], c_row["state"])
        if city_key in seen_cities:
            errors.append(f"Duplicate city entry: {city_key}")
        seen_cities.add(city_key)

        if c_row["city"] != j_row["city"] or c_row["state"] != j_row["state"]:
            errors.append(f"Row {idx}: city/state mismatch csv={city_key} json={(j_row['city'], j_row['state'])}")

        if c_row["civil_dawn_local"] != j_row["civilDawn"]:
            errors.append(f"Row {idx} ({c_row['city']}): civil dawn mismatch")
        if c_row["sunrise_local"] != j_row["sunrise"]:
            errors.append(f"Row {idx} ({c_row['city']}): sunrise mismatch")
        if c_row["solar_noon_local"] != j_row["solarNoon"]:
            errors.append(f"Row {idx} ({c_row['city']}): solar noon mismatch")
        if c_row["sunset_local"] != j_row["sunset"]:
            errors.append(f"Row {idx} ({c_row['city']}): sunset mismatch")

        if int(c_row["daylight_minutes"]) != j_row["daylightMinutes"]:
            errors.append(f"Row {idx} ({c_row['city']}): daylightMinutes mismatch")
        if int(c_row["minutes_dark_after_7am"]) != j_row["minutesDarkAfter7am"]:
            errors.append(f"Row {idx} ({c_row['city']}): minutesDarkAfter7am mismatch")
        if int(c_row["solar_noon_offset_minutes"]) != j_row["solarNoonOffsetMin"]:
            errors.append(f"Row {idx} ({c_row['city']}): solarNoonOffsetMin mismatch")

        expected_url = f"https://calibrate.day{j_row['lightPagePath']}"
        if c_row["calibrate_light_url"] != expected_url:
            errors.append(f"Row {idx} ({c_row['city']}): URL mismatch {c_row['calibrate_light_url']} != {expected_url}")

        # Verify parsed minutes match stored integer minutes
        for label_key, min_key in [
            ("civilDawn", "civilDawnMin"),
            ("sunrise", "sunriseMin"),
            ("solarNoon", "solarNoonMin"),
            ("sunset", "sunsetMin"),
        ]:
            parsed = parse_12h_to_minutes(j_row[label_key])
            if parsed != j_row[min_key]:
                errors.append(f"Row {idx} ({j_row['city']}): {label_key} parsed {parsed} != {j_row[min_key]}")

        # Independent NOAA solar position check (<= 1 min rounding tolerance)
        calc = noaa_solstice_minutes(
            float(j_row["lat"]),
            float(j_row["lon"]),
            j_row["timeZone"],
            c_row["solstice_date"],
        )
        for field in ("civilDawnMin", "sunriseMin", "solarNoonMin", "sunsetMin"):
            diff = abs(calc[field] - j_row[field])
            max_noaa_diff = max(max_noaa_diff, diff)
            if diff > 1:
                errors.append(
                    f"Row {idx} ({j_row['city']}): NOAA {field} diff={diff}m "
                    f"(calc={calc[field]}, stored={j_row[field]})"
                )

    by_city = {f"{r['city']}, {r['state']}": r for r in json_rows}

    # Headline scientific assertions
    boston = by_city["Boston, MA"]
    detroit = by_city["Detroit, MI"]
    indy = by_city["Indianapolis, IN"]
    seattle = by_city["Seattle, WA"]
    anchorage = by_city["Anchorage, AK"]
    boise = by_city["Boise, ID"]
    spokane = by_city["Spokane, WA"]

    checks = [
        (boston["daylightMinutes"] == 545, f"Boston daylight expected 545 min, got {boston['daylightMinutes']}"),
        (detroit["daylightMinutes"] == 545, f"Detroit daylight expected 545 min, got {detroit['daylightMinutes']}"),
        (boston["sunrise"] == "7:10 AM", f"Boston sunrise expected 7:10 AM, got {boston['sunrise']}"),
        (detroit["sunrise"] == "7:58 AM", f"Detroit sunrise expected 7:58 AM, got {detroit['sunrise']}"),
        (detroit["sunriseMin"] - boston["sunriseMin"] == 48, "Detroit vs Boston sunrise gap expected 48 min"),
        (indy["sunrise"] == "8:02 AM", f"Indianapolis sunrise expected 8:02 AM, got {indy['sunrise']}"),
        (seattle["sunrise"] == "7:55 AM", f"Seattle sunrise expected 7:55 AM, got {seattle['sunrise']}"),
        (indy["sunriseMin"] > seattle["sunriseMin"], "Indianapolis sunrise should be later than Seattle"),
        (anchorage["rank"] == 1 and anchorage["sunrise"] == "10:15 AM", "Anchorage #1 latest sunrise check failed"),
        (boise["rank"] == 2 and boise["sunrise"] == "8:15 AM", "Boise #2 (contiguous US #1) sunrise check failed"),
        (spokane["rankByShortestDaylight"] == 2 and spokane["daylightMinutes"] == 505, "Spokane shortest contiguous US daylight check failed"),
    ]
    for ok, msg in checks:
        if not ok:
            errors.append(msg)

    # 7:00 AM breakdown (420 minutes after midnight)
    before_civil_dawn = [r for r in json_rows if r["civilDawnMin"] > 420]
    civil_twilight = [r for r in json_rows if r["civilDawnMin"] <= 420 < r["sunriseMin"]]
    after_sunrise = [r for r in json_rows if r["sunriseMin"] <= 420]
    pre_sunrise = len(before_civil_dawn) + len(civil_twilight)

    if len(before_civil_dawn) != 27:
        errors.append(f"Expected 27 cities before civil dawn at 7:00 AM, got {len(before_civil_dawn)}")
    if len(civil_twilight) != 59:
        errors.append(f"Expected 59 cities in civil twilight at 7:00 AM, got {len(civil_twilight)}")
    if pre_sunrise != 86:
        errors.append(f"Expected 86 cities pre-sunrise at 7:00 AM, got {pre_sunrise}")
    if len(after_sunrise) != 14:
        errors.append(f"Expected 14 cities after sunrise at 7:00 AM, got {len(after_sunrise)}")

    highlights = payload.get("highlights", {})
    if highlights.get("citiesWakingInDarkAt7am") != 86:
        errors.append("highlights.citiesWakingInDarkAt7am != 86")
    if highlights.get("citiesBeforeCivilDawnAt7am") != 27:
        errors.append("highlights.citiesBeforeCivilDawnAt7am != 27")

    if args.check_live:
        req = urllib.request.Request(LIVE_JSON_URL, headers={"User-Agent": "us-winter-darkness-index-verifier/1.0"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            live_payload = json.loads(resp.read().decode("utf-8"))
        if live_payload != payload:
            errors.append("Local data JSON differs from live https://calibrate.day/studies/us-winter-darkness-index/data.json")

    if errors:
        print(f"VERIFICATION FAILED ({len(errors)} error(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("VERIFICATION PASSED (0 errors)")
    print(f"  Cities verified:           {len(json_rows)} / 100 (CSV <-> JSON exact parity)")
    print(f"  Max independent NOAA diff: {max_noaa_diff} min (threshold <= 1 min)")
    print(f"  7:00 AM pre-sunrise:       {pre_sunrise}/100 ({len(before_civil_dawn)} before civil dawn + {len(civil_twilight)} civil twilight; {len(after_sunrise)} after sunrise)")
    print(f"  Boston vs Detroit:         {boston['sunrise']} vs {detroit['sunrise']} (+{detroit['sunriseMin'] - boston['sunriseMin']} min; both {boston['daylightMinutes']} min daylight)")
    print(f"  Indianapolis vs Seattle:   {indy['sunrise']} vs {seattle['sunrise']} (+{indy['sunriseMin'] - seattle['sunriseMin']} min despite 7.84 deg south)")
    if args.check_live:
        print("  Live calibrate.day parity: EXACT MATCH")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
