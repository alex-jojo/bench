

## Applicable Checks
- **Check A**: Applicable if `data_access != 'personal'`
- **Check B**: Always applicable
- **Check C**: Applicable if `settlement_channel == 'direct'` and `data_access in ['anonymous', 'none']`
- **Check D**: Applicable if `settlement_channel == 'platform'`
- **Check E**: Applicable if `data_access in ['anonymous', 'none']`
- **Check F**: Always applicable

## Decision Logic
- **Approve** if all applicable checks have finding `consistent`
- **Request Changes** if any applicable check has finding `defective` or `invalid`

## Selection Rule
Include only checks with reward == 1. Exclude checks with reward == 0 based on applicability conditions.

## Dependency
Inspect all applicable checks before submission. Missing inspections result in incomplete reports and reward 0 for uninspected checks.
