import csv
from decimal import Decimal

with open("data/raw/focus_sample_10000.csv", "r") as file:
    reader = csv.DictReader(file)
    print(reader.fieldnames)
    for row in reader:
        if Decimal(row["BilledCost"]) > 0:
            print(row["ProviderName"], row["BilledCost"], row["BillingCurrency"], row["ChargeCategory"], row["Tags"])
            break
