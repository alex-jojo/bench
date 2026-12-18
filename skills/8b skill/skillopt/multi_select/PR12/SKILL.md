

## Check Applicability Rules

- **Check A**: Always applicable.
- **Check B**: Applicable if `applicant_entity_id == account_owner_entity_id` OR `data_access == 'personal'` OR `supplier_tier == 'premium'`.
- **Check C**: Applicable if `settlement_channel == 'direct'` AND `data_access == 'none'`.
- **Check D**: Applicable if `settlement_channel == 'platform'`.
- **Check E**: Applicable if `terms_present` includes `purpose_limitation`, `access_control`, and `deletion` OR `data_access == 'personal'` OR `data_access == 'anonymous'`.
- **Check F**: Applicable if `onsite_service == true`.

## Dependencies
- Check A requires no attributes.
- Check B requires up to two attributes (entity ID match, data_access, or tier).
- Check C requires `settlement_channel=direct` and `data_access=none`.
- Check D requires `settlement_channel=platform`.
- Check E requires either `terms_present` conditions or `data_access≠none`.
- Check F requires `onsite_service=true`.

## Decision Logic
- If any applicable check has a defective finding (e.g., `subject_identity_mismatch`), decision is `request_changes`. Otherwise, decision is `approve`.
