

## Rule: Check Applicability

- Check A: Always required
- Check B: Always required but validated against entity ID match
- Check C: Required if settlement_channel is direct
- Check D: Required if settlement_channel is platform
- Check E: Required if data_access is personal/anonymous and settlement_channel is direct
- Check F: Required if onsite_service is true

## Rule: Decision Logic

If any applicable check has a finding != 'consistent', then decision must be 'request_changes'. Otherwise, decision is 'approve'.

## Rule: Attribute Dependencies

- Check C: settlement_channel = direct
- Check D: settlement_channel = platform
- Check E: data_access = personal/anonymous AND settlement_channel = direct
- Check F: onsite_service = true

if applicant_name == credential_name → check_A_finding_consistent, else subject_identity_mismatch
