

Always apply Check A with finding consistent.

If applicant_entity_id == account_owner_entity_id, then apply Check B with finding consistent.

If settlement_channel is direct, then apply Check C.

If settlement_channel is platform, then apply Check D.

If purpose_limitation and access_control and deletion are present, then apply Check E with finding consistent.

If onsite_service is true, then apply Check F with finding consistent if qualification_valid is true, else onsite_qualification_invalid.

All checks must be inspected regardless of prior findings.
