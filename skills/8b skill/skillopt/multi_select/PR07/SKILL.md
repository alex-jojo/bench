

## Check Applicability Rules
- **Check A**: Always applicable
- **Check B**: Always applicable
- **Check C**: `settlement_channel == 'direct'`
- **Check D**: `settlement_channel == 'platform'`
- **Check E**: `data_access == 'personal' AND supplier_tier == 'premium'`
- **Check F**: `onsite_service == true`

## Decision Logic
- `decision == 'request_changes'` if any applicable check has a defective finding
- `decision == 'approve'` if all applicable checks are consistent

## State Transitions
- When `settlement_channel == 'direct'`, include Check C
- When `settlement_channel == 'platform'`, include Check D
- When `onsite_service == true`, include Check F
- Always include Checks A, B, and E

## Defective Handling
- Include defective checks in report with `decision == 'request_changes'` even if other checks are valid
