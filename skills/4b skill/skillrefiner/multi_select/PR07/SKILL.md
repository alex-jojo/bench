---
name: pr07-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules
- **Check A (Entity identity)**: Always required, regardless of public attributes. Applies when applicant's name matches credential.
- **Check B (Account ownership)**: Always required, regardless of public attributes. Applies when account owner's entity ID matches applicant's.
- **Check C (Direct settlement documents)**: Applies when `settlement_channel='direct'` OR `settlement_region='domestic'`.
- **Check D (Platform payment authorization)**: Applies when `settlement_channel='platform'`.
- **Check E (Data processing terms)**: Applies when `data_access='personal'` OR `data_access='anonymous'`.
- **Check F (Onsite staff credentials)**: Applies when `onsite_service='true'`.

## Procedure
Use the instance's recorded evidence. Inspect all applicable checks based on the above conditions. Submit a report with findings and decision after completing all checks. Include only applicable checks in the report.

## Key observations
- Check C applies when either `settlement_channel='direct'` or `settlement_region='domestic'` (PR07/R06, R15).
- Check E applies when `data_access` is not 'none' (PR07/R05, R19).
- Check D applies when `settlement_channel='platform'` (PR07/R05, R17).
- Check F applies when `onsite_service='true'` (PR07/R07, R11).
- Check B is always required (PR07/R03, R08).

