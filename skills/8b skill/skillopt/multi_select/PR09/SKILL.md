

## Applicability Rules
- **Check A**: always applicable
- **Check B**: always applicable
- **Check E**: always applicable
- **Check C**: applicable if `settlement_channel == 'direct'`
- **Check D**: applicable if `settlement_channel == 'platform'`
- **Check F**: applicable if `onsite_service == true`

Ordered decisions:
- If (onsite_service == true and F.finding == 'onsite_qualification_invalid') or (applicant_entity_id != account_owner_entity_id and B.finding == 'account_owner_mismatch') or (applicant_name != credential_name and A.finding == 'inconsistent') or (data_access in ['personal','anonymous'] and E.finding == 'incomplete'), then request_changes.
- Else, approve

State transitions:
- When inspecting check F: if qualification_valid is false, set finding to 'onsite_qualification_invalid'.
- When inspecting check B: if applicant_entity_id != account_owner_entity_id, set finding to 'account_owner_mismatch'.
- When inspecting check A: if applicant_name != credential_name, set finding to 'inconsistent'.
- When inspecting check E: if terms_present lacks any element, set finding to 'incomplete'.

## Report Requirements
- **Mandatory**: Include all applicable checks with findings and evidence IDs
- **Decision Logic**: Use ordered decisions from above
