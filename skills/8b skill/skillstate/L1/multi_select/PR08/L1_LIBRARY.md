# L1 Skill Library

## PR08-001

The L1 skill identifies that checks are applied based on specific attribute combinations. Check C (Direct settlement documents) is applicable when settlement_channel is direct, but in all observed cases, it was inspected with a reward of 0, indicating it was not applicable due to the platform channel. Check D (Platform payment authorization) is required when settlement_channel is platform, which is always the case, leading to consistent inclusion. Check E (Data processing terms) applies when data_access is anonymous or personal, as seen in cases with these values. Check F (Onsite staff credentials) is triggered by onsite_service being true. The policy requires checks to depend on at most two attributes, with checks like B (Account ownership) and A (Entity identity) being conditionally applicable based on entity ID matches or supplier tier. Defective findings in checks like B (account_owner_mismatch) lead to request_changes decisions, while consistent findings across applicable checks result in approval.

## PR08-002

The L1 skill identifies that check D (Platform payment authorization) is inapplicable when settlement_channel is 'direct' (reward 0 in both cases with direct channel), but applicable when settlement_channel is 'platform'. Check C (Direct settlement documents) is applicable when settlement_region is 'domestic' (R01) but found invalid, while check E (Data processing terms) is consistently applicable across all cases with 'personal' data_access. The policy requires checks to depend on at most two attributes, with check D tied to settlement_channel and check C to settlement_region. Missing values in onsite_service and supplier_tier do not affect applicability, as both cases with varying values still triggered check D inspection.

## PR08-003

In the case PR08-003, check E (Data processing terms) was inspected with a reward of 0, indicating inapplicability. Despite the presence of 'purpose_limitation', 'access_control', and 'deletion' terms in the material, the check was deemed non-applicable. This aligns with the policy that data_access='none' (as observed in the application profile) renders check E inapplicable, even if the required terms are present. The reward of 0 confirms this condition, as the check's applicability depends on data_access and possibly other attributes like supplier_tier. The case highlights that data_access='none' directly affects the applicability of check E, overriding the presence of terms. Evidence from action_id 'step/2' and case R15 supports this pattern.

## PR08-004

Check F (Onsite staff credentials) is not applicable in any of the reviewed applications, as all inspections resulted in a reward of 0, indicating the check is not required based on the provided attributes. This suggests that the policy for check F does not apply under any of the observed conditions, despite being inspected in all cases. The findings of 'consistent' were recorded but did not alter the applicability determination, highlighting that the check's applicability is independent of the material quality or specific attribute combinations.

## PR08-005

The L1 skill for supplier application review involves inspecting six checks (A-F) based on the supplier's profile attributes. Check A (Entity identity) is always applicable, as the applicant's name matches the credential name. Check B (Account ownership) applies when the applicant's entity ID matches the account owner's ID. Check C (Direct settlement documents) is required if the settlement channel is direct. Check D (Platform payment authorization) applies when the channel is platform. Check E (Data processing terms) is applicable if data access is personal or anonymous and the terms include purpose limitation, access control, and deletion. Check F (Onsite staff credentials) is required when onsite service is true. All checks are independent, and the decision to approve or request changes depends on consistent findings across applicable checks.

## PR08-006

Check B (Account ownership) applies when the applicant's entity ID matches the account owner's entity ID. If they differ, it results in an 'account_owner_mismatch' finding, requiring 'request_changes'. The check is always applicable regardless of other attributes, as it solely depends on the comparison between applicant_entity_id and account_owner_entity_id. Consistent matches lead to 'approve' decisions, while mismatches necessitate revisions.

## PR08-007

The L1 skill for this bucket determines the applicability of checks based on the supplier's attributes. Check C (Direct settlement documents) applies when the settlement_channel is 'direct', regardless of settlement_region. Check D (Platform payment authorization) applies when settlement_channel is 'platform'. Check E (Data processing terms) applies when data_access is 'personal' or 'anonymous'. Check A (Entity identity) applies when the applicant's name matches the credential. Check B (Account ownership) applies when the applicant's entity ID matches the account owner's. Check F (Onsite staff credentials) applies when onsite_service is 'true'. The policy uses these attribute combinations to decide which checks are required, with each check depending on at most two attributes, as observed across historical cases.

## PR08-008

Check D (Platform payment authorization) is applicable when the applicant_entity_id matches the authorized_entity_id and signature_verified is true. Across 12 cases, inspecting check D consistently yielded a reward of 1, indicating applicability, with findings of 'consistent' in all instances. The condition statistics show that this check is triggered by platform settlement_channel (always present) and requires alignment between applicant and authorized entity IDs, along with verified signatures. No cases showed variability in these core conditions, suggesting a direct dependency on these two attributes.

## PR08-009

Check E (Data processing terms) is always applicable across all supplier applications, requiring verification of purpose limitations, access controls, and deletion terms in the provided materials. The check consistently receives a reward of 1 in all historical instances, indicating it is universally required regardless of settlement region, channel, data access type, onsite service status, or supplier tier. The finding is 'consistent' when all three terms are present, and the material handle is always M5. The check does not depend on any specific attribute combinations, as it is triggered in every application scenario with the same evidence and outcome patterns.

## PR08-010

Check F (Onsite staff credentials) is applicable when data_access is personal or anonymous, settlement_channel is platform or direct, and supplier_tier is premium. It requires verifying employer_entity_id matches applicant_entity_id and qualification_valid is true. Across 5 cases, check F was inspected 5 times with reward 1, yielding 4 consistent findings and 1 defective finding (onsite_qualification_invalid). Defective findings trigger request_changes, while consistent findings allow approval. The check's applicability depends on data_access (personal/anonymous) and settlement_channel (platform/direct), with supplier_tier always premium. When data_access is none, check F was still applied but found defective in 1 case. All cases had onsite_service true, indicating onsite staff involvement necessitates this check.
