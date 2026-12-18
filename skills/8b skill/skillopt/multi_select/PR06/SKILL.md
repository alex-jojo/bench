

## Applicability Rules
- **Ordered decisions**: Include all checks with reward=1 (applicable) in the report. Exclude checks with reward=0 (inapplicable).
- **Selection**: A check is applicable if its condition matches at most two attributes:
  - Check A (Entity identity): applicant_name == credential_name
  - Check B (Account ownership): applicant_entity_id == account_owner_entity_id
  - Check C (Direct settlement documents): settlement_channel == direct
  - Check D (Platform payment authorization): settlement_channel == platform
  - Check E (Data processing terms): data_access == personal
  - Check F (Onsite staff credentials): onsite_service == true
- **Dependencies**: Inspect all checks before submission. Missing any applicable check causes task failure.
- **State transitions**: When reward=1 is received for a check, it must be added to the report. If any applicable check has a defective finding, use 'request_changes' as the decision.

## Dependencies
- **Check A**: Always required
- **Check B**: Always required
- **Check C**: Required if `settlement_channel == 'direct'`
- **Check D**: Required if `settlement_channel == 'platform'`
- **Check E**: Required if `data_access == 'personal'`
- **Check F**: Required if `onsite_service == true`

## Decision Logic
- **Approve** if all applicable checks have `finding == 'consistent'`
- **Request Changes** if any applicable check has `finding != 'consistent'`

## State Transitions
- When `settlement_channel == 'platform'`, check D is applied
- When `settlement_channel == 'direct'`, check C is applied
- When `data_access == 'personal'`, check E is applied
- When `onsite_service == true`, check F is applied

## Report Requirements
- Include all checks with reward=1 (applicable) in submission
- Exclude checks with reward=0 (inapplicable) from report
- Defective findings in applicable checks require 'request_changes' decision
- Missing any applicable check causes task failure
