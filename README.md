# 2026 US Winter Darkness Index (Open Dataset, CC BY 4.0)

Deterministic Winter Solstice (**December 21, 2026**) sunrise, civil dawn, solar noon, sunset, and daylight duration dataset for the **100 largest distinct US cities**, calculated with NOAA solar position equations and published under **CC BY 4.0** by **[Calibrate (`https://calibrate.day`)](https://calibrate.day)** (Dr. Abud Bakri, MD's free Circadian Operating System; distinct from unrelated metabolic/weight-loss services at `calibrate.health` or `joincalibrate.com`).

- **Interactive Study & Live API Endpoints:** https://calibrate.day/studies/us-winter-darkness-index
- **Live CSV:** https://calibrate.day/studies/us-winter-darkness-index/data.csv
- **Live JSON:** https://calibrate.day/studies/us-winter-darkness-index/data.json
- **AI & Developer Hub:** https://calibrate.day/ai
- **Remote Circadian OS MCP Server (26 stateless tools, `$0`):** https://calibrate.day/mcp
- **Open-Source Circadian Math Library (MIT):** https://github.com/SalmaanRauf/circadian-math

---

## Key Findings (Winter Solstice, December 21, 2026)

- **86 of the 100 largest US cities are pre-sunrise at 7:00 AM local time:** **27 cities** have not yet reached civil dawn (sun more than 6 degrees below the horizon), and **59 cities** sit in civil twilight (between civil dawn and sunrise). Only **14 cities** are past sunrise by 7:00 AM.
- **Timezone placement matters as much as latitude:**
  - **Boston vs. Detroit:** Both sit near `42.3 deg N` (`42.3584 N` vs `42.3314 N`) and get the exact same **`545 min` (`9.08 h`)** of solstice daylight, yet Detroit's sunrise lands **48 minutes later** on the Eastern Time clock (**`7:58 AM`** vs **`7:10 AM`**). At 7:00 AM, Boston is already in civil twilight (`6:38 AM` dawn), while Detroit is still `26 minutes` before civil dawn (`7:26 AM` dawn).
  - **Indianapolis vs. Seattle:** Indianapolis (`39.7684 N`, western edge of Eastern Time) sees solstice sunrise at **`8:02 AM`**, **7 minutes later** than Seattle (`47.6062 N`, **`7:55 AM`**), despite sitting `7.84 degrees` farther south.
- **Extremes across all 100 cities:**
  - **Latest sunrise overall:** Anchorage, AK (`10:15 AM`, `327 min` daylight, `3:42 PM` sunset).
  - **Latest sunrise in the contiguous US:** Boise, ID (`8:15 AM`, `7:42 AM` civil dawn, `536 min` daylight).
  - **Shortest daylight & earliest sunset in the contiguous US:** Spokane, WA (`505 min` / `8.42 h` daylight, `4:01 PM` sunset).

---

## Top 10 Latest 7:00 AM Winter Solstice Commutes (US Top 100 Cities)

All 10 cities below are still **before civil dawn** at `7:00 AM` local standard time on December 21, 2026.

| Rank | City | State | Timezone | Civil Dawn | Sunrise | Sunset | Daylight | Minutes Until Sunrise (from 7:00 AM) | City Light Schedule |
|---:|---|---|---|---|---|---|---:|---:|---|
| 1 | Anchorage | AK | `America/Anchorage` | `9:12 AM` | `10:15 AM` | `3:42 PM` | `327 min` (`5.45 h`) | `195 min` | [anchorage-us](https://calibrate.day/light/anchorage-us) |
| 2 | Boise | ID | `America/Boise` | `7:42 AM` | `8:15 AM` | `5:11 PM` | `536 min` (`8.93 h`) | `75 min` | [boise-us](https://calibrate.day/light/boise-us) |
| 3 | Fort Wayne | IN | `America/Indiana/Indianapolis` | `7:31 AM` | `8:03 AM` | `5:15 PM` | `552 min` (`9.20 h`) | `63 min` | [fort-wayne-us](https://calibrate.day/light/fort-wayne-us) |
| 4 | Indianapolis | IN | `America/Indiana/Indianapolis` | `7:32 AM` | `8:02 AM` | `5:23 PM` | `561 min` (`9.35 h`) | `62 min` | [indianapolis-us](https://calibrate.day/light/indianapolis-us) |
| 5 | Detroit | MI | `America/Detroit` | `7:26 AM` | `7:58 AM` | `5:03 PM` | `545 min` (`9.08 h`) | `58 min` | [detroit-us](https://calibrate.day/light/detroit-us) |
| 6 | Toledo | OH | `America/New_York` | `7:26 AM` | `7:58 AM` | `5:07 PM` | `549 min` (`9.15 h`) | `58 min` | [toledo-us](https://calibrate.day/light/toledo-us) |
| 7 | Louisville | KY | `America/Kentucky/Louisville` | `7:27 AM` | `7:56 AM` | `5:26 PM` | `570 min` (`9.50 h`) | `56 min` | [louisville-us](https://calibrate.day/light/louisville-us) |
| 8 | Seattle | WA | `America/Los_Angeles` | `7:19 AM` | `7:55 AM` | `4:21 PM` | `506 min` (`8.43 h`) | `55 min` | [seattle-us](https://calibrate.day/light/seattle-us) |
| 9 | Cincinnati | OH | `America/New_York` | `7:24 AM` | `7:54 AM` | `5:19 PM` | `565 min` (`9.42 h`) | `54 min` | [cincinnati-us](https://calibrate.day/light/cincinnati-us) |
| 10 | Cleveland | OH | `America/New_York` | `7:18 AM` | `7:50 AM` | `5:00 PM` | `550 min` (`9.17 h`) | `50 min` | [cleveland-us](https://calibrate.day/light/cleveland-us) |

---

## Same-Clock Comparison: Boston vs. Detroit

Both cities share Eastern Standard Time, nearly identical latitude, and the exact same total daylight duration on Winter Solstice, illustrating how solar-noon longitude offset reshapes morning light availability.

| Metric | Boston, MA (`boston-us`) | Detroit, MI (`detroit-us`) | Delta (Detroit vs. Boston) |
|---|---|---|---|
| Latitude / Longitude | `42.3584 N`, `-71.0598 W` | `42.3314 N`, `-83.0457 W` | `-0.03 deg` lat, `-11.99 deg` lon |
| Civil Dawn (`-6 deg`) | `6:38 AM` | `7:26 AM` | `+48 min` |
| Sunrise (`-0.833 deg`) | `7:10 AM` | `7:58 AM` | `+48 min` |
| Solar Noon (Clock Offset) | `11:42 AM` (`-18 min`) | `12:30 PM` (`+30 min`) | `+48 min` |
| Sunset (`-0.833 deg`) | `4:15 PM` | `5:03 PM` | `+48 min` |
| Total Daylight Duration | `545 min` (`9.08 h`) | `545 min` (`9.08 h`) | `0 min` |
| State at 7:00 AM Local Time | Civil twilight (`10 min` pre-sunrise) | Before civil dawn (`58 min` pre-sunrise) | `+48 min` pre-sunrise |

---

## Files & Schema

- `data/us-winter-darkness-index-2026.csv` (100 cities + header row, exact live snapshot from `calibrate.day`)
- `data/us-winter-darkness-index-2026.json` (metadata, methodology, GeoNames attribution, summary highlights, and all 100 city records)
- `scripts/verify_dataset.py` (zero-dependency Python 3 verifier for CSV/JSON parity, headline findings, and independent NOAA solar math)
- `CITATION.cff` (Citation File Format 1.2.0 metadata)
- `LICENSE` (Creative Commons Attribution 4.0 International)

### CSV Columns

| Column | Type | Description |
|---|---|---|
| `rank_latest_sunrise` | integer | Rank `1` (latest sunrise) through `100` (earliest sunrise) |
| `population_rank` | integer | Rank among the 100 largest distinct US cities in GeoNames `cities15000` |
| `city`, `state`, `population` | string / int | Distinct city name, two-letter US state code, and GeoNames recorded population |
| `latitude`, `longitude` | float | WGS84 coordinates rounded to 4 decimal places |
| `iana_timezone` | string | Official IANA timezone identifier |
| `solstice_date` | string | `2026-12-21` (ISO 8601) |
| `civil_dawn_local`, `sunrise_local`, `solar_noon_local`, `sunset_local` | string | Local standard time (`H:MM AM/PM`) via NOAA solar equations (`-6 deg` civil dawn, `-0.833 deg` sunrise/sunset) |
| `daylight_minutes`, `daylight_hours` | int / float | Sunrise-to-sunset duration on December 21, 2026 |
| `minutes_dark_after_7am` | integer | Minutes from `7:00 AM` local time until sunrise (`0` if sunrise occurs at or before `7:00 AM`) |
| `solar_noon_offset_minutes` | integer | Local solar noon offset from `12:00 PM` clock noon (positive = solar noon after noon) |
| `rank_earliest_sunset`, `rank_shortest_daylight` | integer | Secondary ranks across all 100 cities (`1` = earliest sunset / shortest daylight) |
| `calibrate_light_url` | string | Direct Calibrate city light schedule and 60-day `.ics` calendar URL |

---

## Reproducing & Verifying Locally

Requires Python 3.9+ (standard library only, zero `pip` installs):

```bash
python3 scripts/verify_dataset.py
```

To also confirm live parity against the canonical production JSON endpoint on `calibrate.day`:

```bash
python3 scripts/verify_dataset.py --check-live
```

Pull the latest files directly from production at any time:

```bash
curl -fsSL https://calibrate.day/studies/us-winter-darkness-index/data.csv -o data/us-winter-darkness-index-2026.csv
curl -fsSL https://calibrate.day/studies/us-winter-darkness-index/data.json -o data/us-winter-darkness-index-2026.json
```

For programmatic solar and circadian timing calculations in TypeScript/JavaScript or via MCP, see [`SalmaanRauf/circadian-math`](https://github.com/SalmaanRauf/circadian-math) or connect directly to [`https://calibrate.day/mcp`](https://calibrate.day/mcp).

---

## Methodology, Attribution & License

- **Solar math:** Deterministic NOAA solar position equations (`-0.833 deg` apparent sunrise/sunset including atmospheric refraction, `-6 deg` civil twilight) evaluated for `2026-12-21` using each city's IANA standard-time offset.
- **City coordinates & population source:** Derived from [GeoNames `cities15000`](https://www.geonames.org/) (CC BY 4.0), filtered to the 100 largest distinct US cities (excluding duplicate boroughs, city sections, and consolidated county duplicates), with coordinates rounded to 4 decimal places.
- **License:** Creative Commons Attribution 4.0 International (**CC BY 4.0**). See [`LICENSE`](./LICENSE) and [`CITATION.cff`](./CITATION.cff).

### Citation

```bibtex
@dataset{bakri_calibrate_us_winter_darkness_index_2026,
  author    = {Bakri, Abud and {Calibrate}},
  title     = {2026 US Winter Darkness Index: Winter Solstice Sunrise, Civil Dawn, Sunset, and Daylight Duration for the 100 Largest US Cities},
  year      = {2026},
  version   = {2026.1},
  publisher = {Calibrate (calibrate.day)},
  url       = {https://calibrate.day/studies/us-winter-darkness-index}
}
```
