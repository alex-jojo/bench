

### Applicability Rules
- **Check A (Entity identity)**: Always required
- **Check B (Account ownership)**: Always required
- **Check C (Direct settlement documents)**: Required if `settlement_channel == 'direct'`
- **Check D (Platform payment authorization)**: Required if `settlement_channel == 'platform'`
- **Check E (Data processing terms)**: Required if `data_access == 'personal'` AND `terms_present` includes ["purpose_limitation","access_control","deletion"]
- **Check F (Onsite staff credentials)**: Required if `onsite_service == true` AND `data_access == 'none'`

## Decision Rule
- If any applicable check has a defective finding (e.g., `account_owner_mismatch`, `onsite_qualification_invalid`), submit `request_changes`. Otherwise, submit `approve`.

## Mandatory Checks
- Check B is always applicable
- Check A is always applicable
- Check E is applicable if data_access == "personal" and terms_present is complete
- Check F is applicable if onsite_service == true and data_access == "none"
