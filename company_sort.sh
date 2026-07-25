#!/bin/bash

python <<EOF
import csv
import urllib.request

URL = "https://raw.githubusercontent.com/datasets/s-and-p-500-companies/refs/heads/main/data/constituents.csv"

with urllib.request.urlopen(URL) as response:
    text = response.read().decode("utf-8").splitlines()

reader = csv.DictReader(text)

rows = []

for row in reader:
    rows.append((
        row["Founded"],
        row["Security"],
        row["Headquarters Location"]
    ))

rows.sort()

print("Company Name | Location | Founded")
print("-" * 80)

for founded, company, location in rows:
    print(f"{company} | {location} | {founded}")
EOF