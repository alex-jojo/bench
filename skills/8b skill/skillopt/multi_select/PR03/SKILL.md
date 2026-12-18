

## Check Applicability Rules

- **Check A (Entity identity)** is always applicable.
- **Check B (Account ownership)** is always applicable.
- **Check E (Data processing terms)** is always applicable.
- **Check D (Platform payment authorization)** is applicable if `settlement_channel` is `platform`.
- **Check F (Onsite staff credentials)** is applicable if `onsite_service` is `true`.
- **Check C (Direct settlement documents)** is applicable if `settlement_channel` is `direct` and `data_access` is `anonymous`.

## Report Requirements
- Include all checks with reward 1 (applicable) in submitted report
- Use request_changes only if any applicable check has defective finding

## Decision Logic
- If all applicable checks have consistent findings: approve
- If any applicable check has defective finding: request_changes
