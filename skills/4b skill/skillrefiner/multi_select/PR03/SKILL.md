---
name: pr03-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules
- **Check A (Entity identity)**: Always applicable. The applicant's name must match the credential name, regardless of attributes.
- **Check B (Account ownership)**: Always applicable. The applicant's entity ID must match the account owner's entity ID, regardless of attributes.
- **Check C (Direct settlement documents)**: Applicable when `settlement_channel` is 'direct' and `settlement_region` is 'domestic'.
- **Check D (Platform payment authorization)**: Applicable when `settlement_channel` is 'platform'.
- **Check E (Data processing terms)**: Applicable when `data_access` is not 'none' (i.e., 'anonymous' or 'personal').
- **Check F (Onsite staff credentials)**: Applicable when `onsite_service` is 'true'.

## Procedure
Use the `inspect` tool to verify each applicable check. Submit a report with findings and a decision (`approve` or `request_changes`) after inspecting all applicable checks. Ensure each check is inspected exactly once, with its finding and evidence ID.

## Key Observations
- Check A is always required (confirmed in PR03/R01, R04, R14).
- Check B is always required (confirmed in PR03/R02, R04, R14).
- Check C applies when `settlement_channel` is 'direct' and `settlement_region` is 'domestic' (PR03/R05, R15).
- Check D applies when `settlement_channel` is 'platform' (PR03/R02, R04).
- Check E applies when `data_access` is not 'none' (PR03/R05, R15, R16).
- Check F applies when `onsite_service` is 'true' (PR03/R05, R15, R17).

## Conflicts Resolved
- Check B's applicability is not tied to attributes (PR03/R14) but was applied in PR03/R17 with supplier_tier and settlement_region, which is an exception.
- Check C's applicability in PR03/R03 was not tested, but the condition remains valid based on PR03/R05 and R15.
