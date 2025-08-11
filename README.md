ETL Pipeline: API → JSON → CSV
This project is a small but complete ETL (Extract, Transform, Load) pipeline.
It fetches nested JSON data from an API, flattens it, and stores it as CSV for easy analysis.

Purpose
We needed to pull data from the [API name here] API, which returns deeply nested JSON.
Our goal was to:

Extract data automatically from the API.

Transform it into a flat table by expanding lists and structs.

Load it into CSV format for reporting, analytics, or further processing.

Stack
Python 3.9+

Polars — for super-fast data handling and flattening.

Requests — for calling the API.

How It Works
Extract

A script calls the API using your API_KEY and saves the raw JSON to the data/ folder.

Transform

Reads each JSON file in data/.

Explodes List columns into multiple rows.

Unnests Struct columns into separate fields.

Repeats until no nested data remains.

Load

Saves the final clean table as .csv in the same folder.

Requirements
Install dependencies:

bash
Copy
Edit
pip install polars requests
Usage
Put your API key in the script and run:

bash
Copy
Edit
python fetch_api_data.py
Transform and flatten:

bash
Copy
Edit
python transform.py
CSV files will appear in the data/ folder.

Example
Input JSON:

json
Copy
Edit
[
  {
    "id": 1,
    "name": "John",
    "scores": [85, 90],
    "address": {
      "city": "London",
      "zip": "SW1A"
    }
  }
]
Output CSV:

bash
Copy
Edit
id,name,scores,address_city,address_zip
1,John,85,London,SW1A
1,John,90,London,SW1A
