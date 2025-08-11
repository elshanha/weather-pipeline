# ETL Pipeline: API → JSON → CSV

This project is a small but complete **ETL (Extract, Transform, Load)** pipeline.  
It fetches nested JSON data from an API, flattens it, and stores it as CSV for easy analysis.  

## Purpose
We needed to pull data from the **[API name here]** API, which returns deeply nested JSON.  
Our goal was to:
1. **Extract** data automatically from the API.  
2. **Transform** it into a flat table by expanding lists and structs.  
3. **Load** it into CSV format for reporting, analytics, or further processing.  

## Stack
- **Python 3.9+**  
- **Polars** — for super-fast data handling and flattening.  
- **Requests** — for calling the API.  

## How It Works
1. **Extract**  
   - A script calls the OPENWEATHER API using your `API_KEY` and saves the raw JSON to the `data/` folder.  

2. **Transform**  
   - Reads each JSON file in `data/`.  
   - Explodes `List` columns into multiple rows.  
   - Unnests `Struct` columns into separate fields.  
   - Repeats until no nested data remains.  

3. **Load**  
   - Saves the final clean table as `.csv` in the same folder.  
   - Then loads it into postgres database.

## Requirements
Install dependencies:
```bash
pip install -r requirements.txt

