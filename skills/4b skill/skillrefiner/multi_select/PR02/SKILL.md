---
name: pr02-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules
- **Check A (Entity identity)**: Always required. Applies when applicant_name matches credential_name.
- **Check B (Account ownership)**: Always required. Applies when account_owner_entity_id matches applicant_entity_id.
- **Check C (Direct settlement documents)**: Required when settlement_channel is 'direct'.
- **Check D (Platform payment authorization)**: Required when settlement_channel is 'platform'.
- **Check E (Data processing terms)**: Required when data_access is 'personal' or 'anonymous' and terms_present includes purpose_limitation, access_control, and deletion.
- **Check F (Onsite staff credentials)**: Required when onsite_service is 'true' and data_access is 'personal' or 'anonymous'.

## Procedure
Use the inspect tool to validate each check's applicability. Submit a report with findings and decision after inspecting all applicable checks. Resolve conflicts by prioritizing observations with consistent outcomes across multiple trajectories.

## Key Observations
- Check B is always required, regardless of entity ID matches (PR02/R01, R02, R05).
- Check C is required for 'direct' settlements (PR02/R03, R06, R19).
- Check D is required for 'platform' settlements (PR02/R09, R11, R19).
- Check E is required for 'personal' or 'anonymous' data access (PR02/R03, R06, R12, R16).
- Check F is required when onsite_service is 'true' and data_access is 'personal' (PR02/R06, R14, R20), but unresolved for 'anonymous' data access (PR02/R14).

## Notes
- Conflicting evidence in PR02/R14 suggests Check F may not apply for 'anonymous' data access when onsite_service is 'true'.
- Check E's applicability depends on data_access and terms_present, not supplier tier.
