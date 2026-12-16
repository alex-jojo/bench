# L1 Skill Library

## PR12-001

The L1 skill identifies applicable checks based on the supplier application's attributes. Check C (Direct settlement documents) is applicable when settlement_channel is direct. Check D (Platform payment authorization) applies when settlement_channel is platform. Check E (Data processing terms) is required if data_access is personal or anonymous. Check F (Onsite staff credentials) is needed when onsite_service is true. Checks A (Entity identity) and B (Account ownership) are always applicable. These conditions are derived from historical patterns where checks were consistently applied to specific attribute combinations across 6 cases, with rewards indicating applicability (1 for applicable, 0 for inapplicable). The cross_feedback example (T15) confirms Check C's applicability when settlement_channel is direct, aligning with the skill's conditions. The T04 case (expected 0 for direct settlement_channel) is an isolated contradiction, but the majority of evidence supports the skill's rules. Uncertainty remains for edge cases not covered in the data.

## PR12-002

Check D (Platform payment authorization) is required only when the settlement_channel is 'platform', as evidenced by reward 1 in cross-feedback examples with this attribute. However, this condition remains uncertain due to lack of confirmed cases where 'platform' consistently triggers reward 1, despite some instances showing reward 1 without explicit confirmation. Historical records show reward 0 for 'direct' settlement_channel, supporting its dependency on this attribute. The policy allows checks to depend on up to two attributes, but no other factors (e.g., settlement_region, data_access) are definitively linked to Check D's applicability. Thus, while the condition appears to hinge on settlement_channel being 'platform', the absence of confirmed 'platform' cases leaves applicability uncertain, creating a contradiction between observed rewards and explicit confirmation.

## PR12-003

Check E is inapplicable only when data_access is 'none' and settlement_region is 'domestic'. In all other scenarios, check E is applicable. This is confirmed by the in_bucket example (reward 0 for data_access='none' and settlement_region='domestic') and cross_feedback cases where data_access is not 'none' or settlement_region is not domestic (reward 1). No contradictions exist in the provided data, and the pattern holds consistently.

## PR12-004

The L1 skill identifies that check F (Onsite staff credentials) is not applicable in the observed scenarios, as all inspections yielded a reward of 0. This suggests that the conditions for check F—likely dependent on onsite_service and data_access attributes—are not met in these cases. Specifically, when onsite_service is true, check F is still not applicable, indicating potential policy exceptions or additional criteria not captured in the data. The skill emphasizes that check F's applicability is tied to specific attribute combinations, but the observed data does not support its application, leading to consistent non-applicability across all cases.

## PR12-005

Check A (Entity identity) is always applicable as it compares the applicant's name with the credential name, which is present in all applications. The finding is 'consistent' when the names match (e.g., S1 vs S1) and 'subject_identity_mismatch' when they differ (e.g., S1 vs S2). Rewards are assigned for applicable checks regardless of the finding, indicating the check is required in all cases. This aligns with the policy that checks are Boolean functions of up to two attributes (supplier_name and credential_name).

## PR12-006

The L1 skill for check B (Account ownership) determines applicability based on the presence of both entity IDs, not their equality. The check is always applicable when both IDs are provided, regardless of other attributes. Historical predictions of 0 were incorrect because the check was applicable (IDs present), but the system failed to recognize this. The reward is 1 when both entity IDs exist in material_handles, as the policy requires this check to be performed regardless of settlement region, channel, or tier.

## PR12-007

Check C (Direct settlement documents) applies only when settlement_channel is 'direct', as evidenced by counterexamples where 'platform' channel resulted in reward 0. Check E (Data processing terms) applies when data_access is 'anonymous' or 'personal' and supplier_tier is 'premium' or 'standard'. Check B (Account ownership) is required when account_owner_entity_id mismatches applicant_entity_id. Check F (Onsite staff credentials) applies only when onsite_service is true. The policy ensures checks are triggered by at most two attributes, with Check C now conditionally applicable based on settlement_channel. Uncertainty remains for cases where 'direct' channel but reward 0, possibly due to other unobserved attributes.

## PR12-008

Check D (Platform payment authorization) is applicable when the settlement_channel is 'platform', as observed in all 5 cases where it was inspected. The finding is 'consistent' if the authorized_entity_id matches the applicant_entity_id (always true in the data) and signature_verified is true (also always true). This check is always required for applications with platform settlement, regardless of data_access type (anonymous or personal), and does not depend on onsite_service or supplier_tier. The reward of 1 in all instances confirms its applicability under these conditions.

## PR12-009

Check E (Data processing terms) is applicable when data_access is not 'none', requiring verification of purpose limitations, access controls, and deletion terms. This condition is supported by 15 historical cases with reward 1, where data_access was 'anonymous' or 'personal', and contradicted by 1 counterexample (reward 0) where data_access was 'none'. The applicability depends solely on data_access, as other attributes (settlement_region, settlement_channel, etc.) did not influence the reward in observed cases. The policy ensures Check E is always required unless data_access is explicitly 'none', aligning with the observed patterns.

## PR12-010

The L1 skill for check F (Onsite staff credentials) is applicable when the supplier provides onsite services (onsite_service: true) and the supplier tier is premium. This check is always required for premium-tier applications with onsite_service set to true, with the outcome determined by whether the staff's qualification is valid. Across all cases, check F was consistently applied for premium-tier applications with onsite_service: true, and the reward (1) confirmed its applicability, while findings varied based on qualification_valid status (true/false). The cross-feedback examples with standard-tier applications contradicted this, showing check F was not applicable (reward 0) despite onsite_service: true, indicating tier is a critical condition.
