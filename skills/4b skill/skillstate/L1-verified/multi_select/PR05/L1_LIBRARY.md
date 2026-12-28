# L1 Skill Library

## PR05-001

Check C (Direct Settlement Documents) is applicable when both settlement_region and settlement_channel are explicitly present in the application, and the settlement_channel is 'direct'. Historical evidence shows that when both attributes are present and the channel is 'direct', the reward is 1 (e.g., T03, T02, T14, T08, T17). However, when the channel is 'platform' (e.g., T06, T07, T09), the reward is 0, indicating that 'direct' is a required condition. The skill's original description is incomplete, as it does not specify that the settlement_channel must be 'direct' for Check C to apply. Cross-feedback confirms that 'direct' is necessary for applicability, despite the skill's initial phrasing. This aligns with counterexamples where 'direct' is present (reward 1) and absent (reward 0). The condition is thus: both settlement_region and settlement_channel are present, and settlement_channel is 'direct'.

## PR05-002

The L1 skill for this bucket involves evaluating supplier applications based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Checks are applied according to their defined conditions, which depend on at most two attributes. For example, check D (Platform payment authorization) is always applicable because settlement_channel is 'direct' and data_access is 'personal' in all cases, leading to consistent findings. Check E (Data processing terms) is applicable when purpose limitations, access controls, and deletion terms are present, which is true across all cases. Check F (Onsite staff credentials) applies when onsite_service is true, as seen in one case. Other checks (A, B, C) are conditionally applicable based on specific attributes, but their findings vary. The policy requires inspecting all applicable checks regardless of prior outcomes, and decisions are made based on consistent findings across cases. Rewards for checks are determined by their applicability and correctness, with 0 rewards indicating non-applicability or defective material.

## PR05-003

The L1 skill for this bucket evaluates supplier applications based on five attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Check E (Data processing terms) applies when data_access is 'none' or 'anonymous', settlement_channel is 'platform', and supplier_tier is 'premium' or 'standard'. However, feedback contradicts this rule, as Check E was rewarded in cases violating these conditions (e.g., data_access='personal' or settlement_channel='direct'). This suggests the policy may allow exceptions not explicitly stated, but the skill's explicit rule remains valid. Applicability is determined strictly by the stated conditions, with no exceptions or hidden rules.

## PR05-004

The L1 skill for this bucket defines a fixed review policy where each check (A-F) is applicable based on up to two of the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Checks are independent and must be inspected regardless of prior outcomes. For example, check F (Onsite staff credentials) is always applicable when onsite_service is false, as seen in all three cases. The decision is 'approve' if all applicable checks find the application consistent; otherwise, 'request_changes' is required. Outcomes are determined by the first valid inspection of a check, with rewards indicating applicability. Defective findings (e.g., 'direct_settlement_material_invalid') trigger request_changes, while consistent findings (e.g., 'consistent') do not. All applicable checks must be included in the report, even if defects are found, to ensure full compliance with the fixed policy.

## PR05-005

A is always applicable and rewards 1 for valid inspections, regardless of finding consistency. The check compares applicant and credential names, independent of the five public attributes. Reward is 1 if the check is validly inspected (even if finding is 'contradicted'), as per historical patterns where 'consistent' and 'contradicted' cases both received 1 for applicable checks. The error in R18/step/5 was due to incorrect prediction of 0 instead of 1 for a valid inspection of A, which is always applicable. The rule is: if check A is inspected and valid, reward is 1; otherwise 0. The condition is 'A is always applicable' with predicted result 1.

## PR05-006

The L1 skill for this bucket involves consistently applying Check B (Account ownership) across all supplier applications, where the applicant's entity ID matches the account owner's entity ID, resulting in 'consistent' findings. This check is always applicable due to its dependency on the account owner's entity ID, which is present in all cases. While other checks (e.g., data access, onsite service) vary across applications, Check B remains universally valid. Most applications pass this check, but a few cases show mismatches (e.g., 'account_owner_mismatch'), leading to 'request_changes' decisions. The policy ensures that all checks are applied based on up to two attributes, and findings are determined through inspections, with 'consistent' results dominating due to aligned entity IDs across most cases.

## PR05-007

The Direct settlement documents check (C) applies when the settlement_channel is direct and data_access is personal. This is determined by the observed cases where the check was validated with these attributes, ensuring documents are verified for direct payments and personal data access. The check is independent of settlement_region and onsite_service, as its validity is confirmed through document number, issuer verification, and application date validity.

## PR05-008

The L1 skill determines check applicability based on five attributes. Check D (Platform payment authorization) is required only when settlement_channel is 'platform', not always as previously stated. Check B (Account ownership) is always required due to consistent entity IDs. Check F (Onsite staff credentials) is required when onsite_service is true. Check C (Direct settlement documents) applies when settlement_region is 'domestic' and data_access is 'personal'. Check E (Data processing terms) applies when data_access is 'personal' or 'anonymous'. Check A (Entity identity) is always required, but its finding depends on supplier_name and credential_name consistency. The initial assertion that Check D is always required is invalid, as evidenced by cross-feedback cases where settlement_channel was 'direct'.

## PR05-009

The 'E' check (Data processing terms) is applicable if and only if data_access is 'personal'. This is confirmed by 9 consistent cases where data_access was 'personal' and the check was rewarded 1. Two counterexamples (data_access = 'none' and 'anonymous') show the check is inapplicable, contradicting the previous universal claim. The correct condition is that 'E' applies exclusively when data_access is 'personal', as other values (e.g., 'none', 'anonymous') make it inapplicable. The original skill's assertion that 'E' is 'always applicable' is invalid due to these counterexamples.

## PR05-010

The 'F' check (Onsite staff credentials) is required if and only if 'onsite_service' is true. This is supported by 9 in-bucket cases where 'onsite_service' was true and the check was applied with reward 1. A cross-feedback case with 'onsite_service': false and reward 0 confirms the check is not required when onsite_service is false. The policy links 'onsite_service' to the check's applicability, with no exceptions. The check verifies employer matching and credential validity, and its applicability depends solely on the 'onsite_service' attribute, not other factors. The reward of 1 for valid inspections and 0 for invalid ones aligns with the policy's fixed constraints.
