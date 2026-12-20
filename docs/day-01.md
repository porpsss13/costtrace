# Day 1 – Dataset Exploration

## Dataset Information

- Dataset: FOCUS Sample Data
- Version: FOCUS 1.0
- Source: FinOps Foundation
- File: focus_sample_10000.csv
- License: Creative Commons Attribution 4.0 International (CC BY 4.0)

[Dataset Repository](https://github.com/FinOps-Open-Cost-and-Usage-Spec/FOCUS-Sample-Data)

## Dataset Exploration

Used Python's built-in CSV module and DictReader to inspect column names
and retrieve individual billing records. Used Decimal to preserve monetary
precision when evaluating billing amounts.

## Findings

| Provider | Billed Cost (USD) | Category | Business Unit |
|---|---:|---|---|
| AWS | 0.00001330770 | Usage | PeoriaData |
| AWS | -0.00000038520 | Credit | Unknown |

- Positive amounts represent charges, while negative amounts may represent
  credits or adjustments.
- Negative amounts must be preserved to maintain accurate billing totals.
- The Tags column contains ownership metadata in JSON format or NULL values.
- Missing ownership information does not automatically invalidate a record.

## Agreed Workflow

1. The data pipeline identifies records with missing ownership.
2. These records are flagged for investigation.
3. An analyst proposes a department assignment.
4. An independent reviewer verifies the proposed assignment.
5. Approved assignments are reflected in the cost allocation report.

Both project members agreed on the proposed workflow.

## Outcome

Completed initial dataset exploration and established the business rules
that will guide the development of CostTrace.