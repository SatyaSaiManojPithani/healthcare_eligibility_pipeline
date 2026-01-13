# -*- coding: utf-8 -*-
import json
import re
import pandas as pd

def clean_phone(phone_str):

    if pd.isna(phone_str):
        return None
    # Removing all non-numeric characters
    digits = re.sub(r'\D', '', str(phone_str))
    if len(digits) == 10:
        return f"{digits[:3]}-{digits[3:6]}-{digits[6:]}"
    return phone_str  # Return original if not 10 digits or handle as error

def process_pipeline(config_path):
    # Load Configuration
    with open(config_path, 'r') as f:
        partners_configuration = json.load(f)

    all_data = []
    for partner_name, config in partners_configuration.items():
        print(f"Processing {partner_name}...")

        try:
            df = pd.read_csv(config['source_file'], sep=config['delimiter'], dtype=str)

            df = df.rename(columns=config['mappings'])

            standard_cols = list(config['mappings'].values())
            df = df[standard_cols].copy()

            df['partner_code'] = config['partner_code']

            df['first_name'] = df['first_name'].str.title()
            df['last_name'] = df['last_name'].str.title()

            df['email'] = df['email'].str.lower()

            df['phone'] = df['phone'].apply(clean_phone)

            df['dob'] = pd.to_datetime(df['dob'], errors='coerce').dt.strftime('%Y-%m-%d')

            initial_count = len(df)
            df = df.dropna(subset=['external_id'])
            if len(df) < initial_count:
                print(f"  - Dropped {initial_count - len(df)} rows due to missing external_id.")

            all_data.append(df)

        except Exception as e:
            print(f"Error processing {partner_name}: {e}")

    if all_data:
        final_df = pd.concat(all_data, ignore_index=True)
        cols_order = ['partner_code', 'external_id', 'first_name', 'last_name', 'dob', 'email', 'phone']
        final_df = final_df[cols_order]

        print("\nFinal Unified Output:")
        print(final_df)

        final_df.to_csv("unified_partners_data.csv", index=False)
        print("\nSaved to unified_partners_data.csv")

if __name__ == "__main__":
    # Created dummy data files for demonstration
    with open("acme.txt", "w") as f:
        f.write("MBI|FNAME|LNAME|DOB|EMAIL|PHONE\n1234567890A|John|Doe|03/15/1955|JOHN.DOE@EMAIL.COM|5551234567\n9876543210B|Jane|Smith|07/22/1948|jane.smith@email.com|5559876543")
    with open("bettercare.csv", "w") as f:
        f.write("subscriber_id,first_name,last_name,date_of_birth,email,phone\nBC-001,Alice,Johnson,1965-08-10,alice.j@test.com,555-222-3333\nBC-002,Charlie,Brown,1972-03-25,charlie.b@test.com,5554445555")

    process_pipeline('partners_configuration.json')

