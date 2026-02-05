# Data Dictionary: `northern_utah_environment_daily.csv`

| Column | Type | Description |
|---|---|---|
| `date` | datetime | Calendar day used as join key across USGS and Open-Meteo datasets. |
| `lake_elevation_ft` | float | Daily Great Salt Lake elevation (USGS parameter 62614), in feet above reference datum. |
| `temperature_c` | float | Daily mean near-surface temperature in Ogden from Open-Meteo archive. |
| `precipitation_mm` | float | Daily accumulated precipitation in millimeters. |
| `wind_speed_kmh` | float | Daily maximum wind speed at 10m elevation in km/h. |
| `humidity_pct` | float | Daily mean relative humidity percentage. |
| `lake_level_change_7d` | float | Difference between current lake elevation and value 7 days earlier. |
| `day_of_year` | int | Day index (1-366) for seasonal effects. |
| `month` | int | Month number (1-12). |
| `is_high_wind_day` | int | Binary flag set to 1 for top-20% windy days by project threshold. |

## Data Sources
1. **USGS NWIS Daily Values** (Great Salt Lake station 10010000): open tabular service.
2. **Open-Meteo Archive API** (Ogden lat/lon daily weather fields): open JSON API.
