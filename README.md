# Newcastle Weather ETL

A small Python ETL pipeline that pulls the 7-day maximum temperature
forecast for Newcastle, NSW from the Open-Meteo API and saves it as CSV.

## What it does

1. **Extract** – requests the daily forecast from the Open-Meteo API
2. **Transform** – picks out the dates and max temperatures from the JSON response
3. **Load** – writes them to `weather_data.csv`

## Run it

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python weather.py

## Output

    date,max_temp_c
    2026-12-15,27.3
    ...

## Next steps

- Store results in a database instead of CSV
- Schedule daily runs
- Add data quality checks