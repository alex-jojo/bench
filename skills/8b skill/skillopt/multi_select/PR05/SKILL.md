

### Applicability Rules
- **Check A (Entity identity)**: Always required
- **Check B (Account ownership)**: `applicant_entity_id == account_owner_entity_id` AND `settlement_region == 'overseas'`
- **Check C (Direct settlement documents)**: `settlement_channel == 'direct'` AND `valid_on_application_date == true`
- **Check D (Platform payment authorization)**: `settlement_channel == 'platform'`
- **Check E (Data processing terms)**: `data_access == 'personal'`
- **Check F (Onsite staff credentials)**: `onsite_service == true` AND `employer_entity_id == applicant_entity_id`

## Material Validity
- `valid_on_application_date == false` causes `direct_settlement_material_invalid` finding for check C

## Decision Logic
- **Decision**: `request_changes` if any applicable check has defective finding (e.g., `account_owner_mismatch`). Otherwise, `approve`.
