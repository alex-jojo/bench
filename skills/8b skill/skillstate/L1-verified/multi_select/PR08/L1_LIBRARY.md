# L1 Skill Library

## PR08-001

Check C (Direct settlement documents) is applicable when settlement_channel is direct, as evidenced by counterexamples where reward 1 was given for direct channels. Check D (Platform payment authorization) is required when settlement_channel is platform, aligning with historical patterns. Check E (Data processing terms) applies when data_access is anonymous or personal, as seen in cases with these values. Check F (Onsite staff credentials) is triggered by onsite_service being true. Checks A (Entity identity) and B (Account ownership) depend on entity ID matches or supplier tier. Defective findings in checks like B (account_owner_mismatch) lead to request_changes, while consistent findings across applicable checks result in approval. The policy requires checks to depend on at most two attributes, with checks like B and A being conditionally applicable based on entity ID matches or tier. The contradiction in Check C's applicability (direct vs. platform) is resolved by confirming its dependency on settlement_channel being direct, not platform as previously stated. The skill is consistent with 5 cases and contradicted by 0, leaving no uncertainty. The revised rule applies to all observed cases without exceptions.

## PR08-002

The L1 skill identifies that check D (Platform payment authorization) is inapplicable when settlement_channel is 'direct' (reward 0 in both cases with direct channel), but applicable when settlement_channel is 'platform'. Check C (Direct settlement documents) is applicable when settlement_region is 'domestic' (R01) but found invalid, while check E (Data processing terms) is consistently applicable across all cases with 'personal' data_access. The policy requires checks to depend on at most two attributes, with check D tied to settlement_channel and check C to settlement_region. Missing values in onsite_service and supplier_tier do not affect applicability, as both cases with varying values still triggered check D inspection.

## PR08-003

Check E (Data processing terms) is applicable if data_access is not 'none'. When data_access is 'none', check E is inapplicable (reward 0), as seen in PR08-003. Counterexamples show that data_access values like 'personal' or 'anonymous' (not 'none') result in reward 1, confirming applicability. The original claim that 'none' renders check E inapplicable holds, while other data_access values do not affect applicability. No other attributes (settlement_region, settlement_channel, etc.) influence check E's applicability. The reward depends solely on data_access being 'none' or not.

## PR08-004

Check F (Onsite staff credentials) is not applicable in any of the reviewed applications, as all inspections resulted in a reward of 0, indicating the check is not required based on the provided attributes. This suggests that the policy for check F does not apply under any of the observed conditions, despite being inspected in all cases. The findings of 'consistent' were recorded but did not alter the applicability determination, highlighting that the check's applicability is independent of the material quality or specific attribute combinations.

## PR08-005

The L1 skill for supplier application review involves inspecting six checks (A-F) based on the supplier's profile attributes. Check A (Entity identity) is always applicable, as the applicant's name matches the credential name. Check B (Account ownership) applies when the applicant's entity ID matches the account owner's ID. Check C (Direct settlement documents) is required if the settlement channel is direct. Check D (Platform payment authorization) applies when the channel is platform. Check E (Data processing terms) is applicable if data access is personal or anonymous and the terms include purpose limitation, access control, and deletion. Check F (Onsite staff credentials) is required when onsite service is true. All checks are independent, and the decision to approve or request changes depends on consistent findings across applicable checks.

## PR08-006

Check B applies unconditionally, ensuring reward 1 for all valid inspections. The error indicates a failed prediction where the check was applicable but not recognized, leading to an expected reward of 1. Since the check is always required, the immediate reward is 1 when inspected.

## PR08-007

The L1 skill for this bucket determines the applicability of checks based on the supplier's attributes. Check C (Direct settlement documents) applies when the settlement_channel is 'direct', regardless of settlement_region. Check D (Platform payment authorization) applies when settlement_channel is 'platform'. Check E (Data processing terms) applies when data_access is 'personal' or 'anonymous'. Check A (Entity identity) applies when the applicant's name matches the credential. Check B (Account ownership) applies when the applicant's entity ID matches the account owner's. Check F (Onsite staff credentials) applies when onsite_service is 'true'. The policy uses these attribute combinations to decide which checks are required, with each check depending on at most two attributes, as observed across historical cases.

## PR08-008

Check D (Platform payment authorization) is applicable when the applicant_entity_id matches the authorized_entity_id and signature_verified is true. Across 12 cases, inspecting check D consistently yielded a reward of 1, indicating applicability, with findings of 'consistent' in all instances. The condition statistics show that this check is triggered by platform settlement_channel (always present) and requires alignment between applicant and authorized entity IDs, along with verified signatures. No cases showed variability in these core conditions, suggesting a direct dependency on these two attributes.

## PR08-009

Check E (Data processing terms) is applicable when data_access is not 'none', requiring verification of purpose limitations, access controls, and deletion terms in the provided materials. The check consistently receives a reward of 1 when data_access is 'anonymous' or 'personal', and 0 when data_access is 'none'. The finding is 'consistent' when all three terms are present, with material handle M5. The applicability depends solely on data_access, as evidenced by historical rewards and counterexamples where data_access was 'none'.

## PR08-010

Check F (Onsite staff credentials) is applicable when supplier_tier is premium and onsite_service is true. It requires verifying employer_entity_id matches applicant_entity_id and qualification_valid is true. Across 5 cases, Check F was inspected 5 times with reward 1, yielding 4 consistent findings and 1 defective finding (onsite_qualification_invalid). Defective findings trigger request_changes, while consistent findings allow approval. Applicability depends on supplier_tier (premium) and onsite_service (true). When data_access is none, Check F was still applied but found defective in 1 case. All cases had onsite_service true, indicating onsite staff involvement necessitates this check.
