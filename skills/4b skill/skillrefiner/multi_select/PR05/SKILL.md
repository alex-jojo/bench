---
name: pr05-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules
- **Check A (Entity identity)** is always required regardless of attributes.
- **Check B (Account ownership)** applies when supplier_tier is 'standard' or (settlement_region is 'overseas' and settlement_channel is 'platform')
- **Check C (Direct settlement documents)** applies when settlement_channel is 'direct'
- **Check D (Platform payment authorization)** applies when settlement_channel is 'platform' and data_access is not 'none'
- **Check E (Data processing terms)** applies when data_access is 'personal'
- **Check F (Onsite staff credentials)** applies when onsite_service is 'true'

## Procedure
Use the instance's recorded evidence. Inspect all applicable checks based on the above rules. Submit a report with findings and decision after completing all checks.
