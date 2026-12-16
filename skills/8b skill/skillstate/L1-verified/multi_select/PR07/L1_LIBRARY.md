# L1 Skill Library

## PR07-001

Check C (Direct settlement documents) is not applicable when the settlement_channel is 'platform' and data_access is 'anonymous', as observed in both cases (R09 and R18). Despite consistent findings (issuer_verified: true, valid_on_application_date: true), the reward for check C was 0 in both instances, indicating it does not apply. This suggests the policy conditions for check C require settlement_channel to be 'direct' or data_access to be 'personal' for applicability. The reward reflects the check's inapplicability, even with valid documentation, due to these attribute combinations.

## PR07-002

The L1 skill identifies applicable checks based on supplier attributes: Check D (Platform payment authorization) is required when settlement_channel is 'platform' or settlement_region is 'overseas', but reward 0 in T05 (overseas region, direct channel) contradicts this. Check E (Data processing terms) applies when data_access is 'personal' and supplier_tier is 'premium'. Onsite_service (true) triggers Check F (Onsite staff credentials). Check C (Direct settlement documents) is always required for 'direct' settlements. Rewards depend on attribute overlaps, and defective findings lead to 'request_changes'. The contradiction in T05 suggests uncertainty in Check D's conditions, but the policy prioritizes initial rules. The skill uses at most two attributes per check, with Check C always required for 'direct' settlements. Uncertainty remains in Check D's conditions due to conflicting rewards in T05 and other cases.

## PR07-003

Check E (Data processing terms) is applicable only when data_access is 'anonymous' or 'personal', as indicated by the presence of 'purpose_limitation', 'access_control', and 'deletion' terms in the material. In the observed case (PR07-003, action_id: step/6), the application's data_access was 'none', rendering Check E inapplicable (reward: 0). This aligns with the policy that Check E depends on data_access being non-'none'. The material_handles for Check E (M5) contained the required terms, but the check was not triggered due to the data_access value. The decision to approve (case_outcome: step/7) included other checks (C, D, A, B) that were applicable based on their attribute dependencies.

## PR07-004

Check F (Onsite staff credentials) is applicable only when onsite_service: true, triggering reward 1, and inapplicable (reward 0) when onsite_service: false. This aligns with all in_bucket examples (all onsite_service: false, reward 0) and cross_feedback counterexamples (onsite_service: true, reward 1). The policy requires inspecting F exclusively when onsite_service: true, as evidenced by the consistent reward 1 in cases where onsite_service: true and reward 0 otherwise. No other attributes (settlement_region, settlement_channel, data_access) influence applicability. The prior skill incorrectly generalized inapplicability across all cases, but cross_feedback demonstrates the conditional dependency on onsite_service.

## PR07-005

The L1 skill for supplier application checks determines applicability based on attribute pairs. Check A (Entity identity) is always applicable as the applicant's name matches credentials. Check B (Account ownership) applies when applicant_entity_id equals account_owner_entity_id. Check C (Direct settlement documents) is applicable when settlement_channel is direct and data_access is personal. Check D (Platform payment authorization) applies when settlement_channel is platform and authorized_entity_id matches the applicant. Check E (Data processing terms) is applicable if all terms (purpose limitation, access control, deletion) are present. Check F (Onsite staff credentials) applies when onsite_service is true and staff credentials are valid. Applicable checks are inspected in any order, with approval if all findings are consistent, otherwise requesting changes.

## PR07-006

The L1 skill involves verifying account ownership by comparing the applicant's entity ID with the account owner's entity ID (check B). This check is always applicable and required, as evidenced by consistent rewards across all cases. When the IDs match, the finding is 'consistent', leading to approval; mismatches result in 'account_owner_mismatch', requiring changes. The check depends solely on the applicant_entity_id and account_owner_entity_id, with no dependency on other attributes like data_access or settlement_region. All 20 cases inspected reward check B, confirming its universal applicability, and its outcome directly influences the final decision (approve/request_changes).

## PR07-007

Check C (Direct settlement documents) is always applicable when the settlement_channel is 'direct', regardless of settlement_region, data_access, onsite_service, or supplier_tier. The finding depends solely on the validity of the document on the application date: 'consistent' if valid, 'direct_settlement_material_invalid' if invalid. The reward is 1 for valid documents and 0 for invalid ones, with defective material still requiring inspection. This check is required for all direct payment applications, and its outcome directly impacts the approval decision. The condition is strictly based on settlement_channel being 'direct', with no dependency on other attributes. Uncertainty remains in cases where document validity is undetermined, but the applicability condition is consistently met when settlement_channel is 'direct'.

## PR07-008

Check D (Platform payment authorization) is applicable when the settlement_channel is 'platform'. Across 10 cases, this check consistently rewards 1 when the settlement_channel is platform, indicating it is a mandatory step for all supplier applications involving platform payments. The check is always performed regardless of other findings, and its consistent reward suggests it is required whenever the payment channel is platform, irrespective of entity IDs or signature verification status. The previous hypothesis about entity ID matching and signature verification was incorrect, as multiple examples with differing entity IDs still rewarded 1 when the channel was platform.

## PR07-009

Check E (Data processing terms) is applicable when data_access is either 'personal' or 'anonymous', and the finding is consistent if the terms_present include 'purpose_limitation', 'access_control', and 'deletion'. Otherwise, the finding is defective. This check is always applied across all applications, with findings determined by the presence of required terms in the data processing agreement.

## PR07-010

The L1 skill for supplier application review involves inspecting checks A-F based on the application's attributes: settlement_region (domestic/overseas), settlement_channel (direct/platform), data_access (none/anonymous/personal), onsite_service (true/false), and supplier_tier (standard/premium). Check F (Onsite staff credentials) is always applicable when onsite_service is true, requiring matching applicant/employer entity IDs and valid qualifications. Data processing terms (check E) are required when data_access is personal. Platform payment authorization (check D) and account ownership (check B) are consistently applied. Defective findings, like invalid onsite qualifications, trigger request_changes. The policy is fixed, with checks dependent on at most two attributes, and decisions based on all applicable checks' outcomes.
