

## Applicability Rules
- **Check A**: If applicant_name == credential_name, then applicable
- **Check B**: If applicant_entity_id == account_owner_entity_id, then applicable
- **Check C**: If settlement_channel == 'direct', then applicable
- **Check D**: If settlement_channel == 'platform', authorized_entity_id == applicant_entity_id, and signature_verified == true, then applicable
- **Check E**: If data_access == 'personal', then applicable
- **Check F**: If onsite_service == true, then applicable

## Dependencies
- **Check C**: Requires certificate_number, issuer_verified, and valid_on_application_date
- **Check D**: Requires authorized_entity_id, signature_verified, and applicant_entity_id
- **Check E**: Requires purpose_limitation, access_control, and deletion terms
- **Check F**: Requires employer_entity_id, qualification_valid, and applicant_entity_id

## Decision Logic
- If any applicable check has finding 'defective', decision is 'request_changes'
- Otherwise, decision is 'approve'

## Report Completeness
If any check has reward 1, include it in the report. Exclude checks with reward 0.

Ordered decisions:
- Submit report only after inspecting all applicable checks.
- If any applicable check has finding 'defective', decision must be 'request_changes'.
