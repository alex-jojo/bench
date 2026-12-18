

## Check Applicability Rules

- **Check A (Entity identity)**: Always applicable
- **Check B (Account ownership)**: Applicable if `settlement_region` is `overseas` and `supplier_tier` is `premium`
- **Check C (Direct settlement documents)**: Applicable if `settlement_channel` is `direct`
- **Check D (Platform payment authorization)**: Applicable if `settlement_channel` is `platform` and `supplier_tier` is `standard`
- **Check E (Data processing terms)**: Applicable if `data_access` is `personal` and `supplier_tier` is `premium`
- **Check F (Onsite staff credentials)**: Applicable if `onsite_service` is `true`

## Submission Requirements
- Include all applicable checks with findings and evidence IDs
- Exclude checks with reward 0 (inapplicable)
- Decision: approve if all applicable checks are valid, else request_changes
- Missing checks invalidate submission regardless of other factors
