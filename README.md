# Healthcare Partners Eligibility Data Pipeline

## Overview
This pipeline ingests member eligibility files from multiple healthcare partners with varying formats (CSV, Pipe-delimited, etc.) and outputs a single, standardized dataset ready for downstream consumption.

## Prerequisites
* **Python 3.x**
* **Pandas Library**: Install via `pip install pandas`

## How to Run the Pipeline
1. Ensure the following files are in the same directory:
   * `ingestion_pipeline.py` (The source code)
   * `partners_configuration.json` (The central configuration)
   * Input data files (e.g., `acme.txt`, `bettercare.csv`)
2. Open your terminal or command prompt in this directory.
3. Run the script:
   ```bash
   python ingestion_pipeline.py
4. The script will:
	Read the configuration.
	Process each partner's file.
	Validate data (dropping rows with missing IDs).
	Generate a file named unified_partners_data.csv.

## Adding a New Partner
1. Add the raw file to the `data/` folder
2. Add a new entry to `config/partners_configuration.json` specifying:
   - delimiter
   - column mappings
   - date format
   - partner_code
3. No code changes are required.

## Design Principles
- Configuration-driven ingestion
- Scalable and maintainable
- Graceful error handling and validation

## Technical Choices

1. Configuration: JSON was selected over YAML for its native support in Python's standard library, reducing dependency complexity.

2. Scalability: The process_pipeline function utilizes a generic loop that relies entirely on the config file, ensuring O(1) code changes when scaling to N partners.