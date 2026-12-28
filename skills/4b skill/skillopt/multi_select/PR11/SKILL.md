

### Check Applicability Rules

- **Check A (Entity identity)**: Applicable only when `applicant_name` matches `credential_name`.
- **Check B (Account ownership)**: Applicable only when `applicant_entity_id` matches `account_owner_entity_id`.
- **Check C (Direct settlement documents)**: Applicable only when `settlement_channel` is `direct`.
- **Check D (Platform payment authorization)**: Applicable only when `settlement_channel` is `platform` and `data_access` is `anonymous`.
- **Check E (Data processing terms)**: Applicable only when `data_access` is not `none` (i.e., `personal` or `anonymous`).
- **Check F (Onsite staff credentials)**: Applicable only when `onsite_service` is `true`.

Ordered decisions: If `onsite_service` is `true`, inspect F. If `data_access` is not `none`, inspect E. If `settlement_channel` is `platform`, inspect D. If `applicant_name` matches `credential_name`, inspect A. If `applicant_entity_id` matches `account_owner_entity_id`, inspect B. All checks must be inspected regardless of initial results. Decision is request_changes if any check shows defect, else approve.

Dependencies: `inspect` requires `application_id` and `check_id`. `submit_report` requires `application_id` and a report with all applicable checks. All checks must be inspected before submission. Decision is based on complete check findings.

If `settlement_channel` is 'direct', then check C is applicable.

If `applicant_name` != `credential_name`, then check A is applicable.

If `account_owner_entity_id` == `applicant_entity_id`, then check B is applicable.

If `authorizing_entity` matches and `signature_verified` is true, then check D is applicable.

If `data_access` is 'none' and `terms_present` includes 'purpose_limitation', 'access_control', and 'deletion', then check E is applicable.

If `onsite_service` is true, then check F is applicable.
