import csv
import re
import os

csv_path = r"c:\Users\24h\Desktop\thuc_hanh_giang_vien\03-practices\day-01\session-01-use-case-selection\synthetic-data\sample-noc-alerts.csv"
output_csv_path_outputs = r"c:\Users\24h\Desktop\thuc_hanh_giang_vien\outputs\sample-noc-alerts-clean.csv"
output_csv_path_source = r"c:\Users\24h\Desktop\thuc_hanh_giang_vien\03-practices\day-01\session-01-use-case-selection\synthetic-data\sample-noc-alerts-clean.csv"

# Ensure directories exist
os.makedirs(os.path.dirname(output_csv_path_outputs), exist_ok=True)
os.makedirs(os.path.dirname(output_csv_path_source), exist_ok=True)

# Regex patterns for PII
email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
phone_pattern = r'\b\d{10}\b'
names = ["Nguyen Van A", "Nguyen Hoang E", "Tran Thi B", "Le Van C", "Pham Xuan D"]

def sanitize_pii(text):
    sanitized = text
    # Replace email
    sanitized = re.sub(email_pattern, '[REDACTED_PII]', sanitized)
    # Replace phone
    sanitized = re.sub(phone_pattern, '[REDACTED_PII]', sanitized)
    # Replace names
    for name in names:
        sanitized = re.sub(re.escape(name), '[REDACTED_PII]', sanitized)
    return sanitized

# Read and process
rows = []
with open(csv_path, mode='r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames
    for row in reader:
        row['summary'] = sanitize_pii(row['summary'])
        rows.append(row)

# Write to outputs/sample-noc-alerts-clean.csv
with open(output_csv_path_outputs, mode='w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

# Write to synthetic-data/sample-noc-alerts-clean.csv
with open(output_csv_path_source, mode='w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f"Successfully created clean CSV at:")
print(f"1. {output_csv_path_outputs}")
print(f"2. {output_csv_path_source}")
