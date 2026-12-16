# L1 Skill Library

## PR12-001

The L1 skill identifies applicable checks based on the supplier application's attributes. Check C (Direct settlement documents) is applicable when settlement_channel is direct. Check D (Platform payment authorization) applies when settlement_channel is platform. Check E (Data processing terms) is required if data_access is personal or anonymous. Check F (Onsite staff credentials) is needed when onsite_service is true. Checks A (Entity identity) and B (Account ownership) are always applicable. These conditions are derived from historical patterns where checks were consistently applied to specific attribute combinations across 6 cases, with rewards indicating applicability (1 for applicable, 0 for inapplicable).

## PR12-002

Check D (Platform payment authorization) is required only when the settlement_channel is 'platform'. In the observed cases, all inspections of check D were conducted on applications with 'direct' settlement_channel, leading to a reward of 0 (inapplicable). This indicates that check D is conditionally applicable based on the settlement_channel attribute, specifically requiring it to be 'platform' for the check to apply. The reward values confirm that when settlement_channel is 'direct', the check is not applicable, aligning with the policy that checks depend on at most two attributes, here being settlement_channel and possibly others like settlement_region or data_access. The consistent reward of 0 across all cases where settlement_channel was 'direct' validates this conditional requirement.

## PR12-003

In the PR12-003 event, check E (Data processing terms) was inspected but marked inapplicable (reward 0) despite containing required terms (purpose_limitation, access_control, deletion). This occurs when data_access is 'none' and settlement_region is 'domestic', as seen in case R19 (application P1, supplier tier premium). The policy excludes check E in such scenarios, even with complete terms, indicating a conditional dependency on data_access and settlement_region. The singleton case confirms this pattern without conflicting evidence.

## PR12-004

The L1 skill identifies that check F (Onsite staff credentials) is not applicable in the observed scenarios, as all inspections yielded a reward of 0. This suggests that the conditions for check F—likely dependent on onsite_service and data_access attributes—are not met in these cases. Specifically, when onsite_service is true, check F is still not applicable, indicating potential policy exceptions or additional criteria not captured in the data. The skill emphasizes that check F's applicability is tied to specific attribute combinations, but the observed data does not support its application, leading to consistent non-applicability across all cases.

## PR12-005

Check A (Entity identity) is always applicable as it compares the applicant's name with the credential name, which is present in all applications. The finding is 'consistent' when the names match (e.g., S1 vs S1) and 'subject_identity_mismatch' when they differ (e.g., S1 vs S2). Rewards are assigned for applicable checks regardless of the finding, indicating the check is required in all cases. This aligns with the policy that checks are Boolean functions of up to two attributes (supplier_name and credential_name).

## PR12-006

The L1 skill for check B (Account ownership) determines applicability based on the applicant's entity ID matching the account owner's entity ID. It is required when both IDs are present and identical, yielding a 'consistent' finding with reward 1. In 18/19 cases, this condition holds, but one instance (R04) shows a mismatch (U1 vs U2) with a 'account_owner_mismatch' finding, still earning reward 1. The check is always applicable when both entity IDs are provided, regardless of settlement region, channel, or tier, and depends solely on the equality of these two attributes.

## PR12-007

The L1 skill identifies that check C (Direct settlement documents) is always applicable across all supplier applications, as evidenced by consistent rewards (reward:1) in every case. Check E (Data processing terms) applies when data_access is 'anonymous' or 'personal' and supplier_tier is 'premium' or 'standard', requiring verification of purpose limitations, access controls, and deletion terms. Check B (Account ownership) is required when account_owner_entity_id mismatches applicant_entity_id, flagged in cases with 'personal' data_access. Check F (Onsite staff credentials) applies only when onsite_service is true, while check D (Platform payment authorization) is relevant for 'platform' settlement_channel (though all cases used 'direct' here). The policy ensures checks are triggered by at most two attributes, with check C universally mandatory.

## PR12-008

Check D (Platform payment authorization) is applicable when the settlement_channel is 'platform', as observed in all 5 cases where it was inspected. The finding is 'consistent' if the authorized_entity_id matches the applicant_entity_id (always true in the data) and signature_verified is true (also always true). This check is always required for applications with platform settlement, regardless of data_access type (anonymous or personal), and does not depend on onsite_service or supplier_tier. The reward of 1 in all instances confirms its applicability under these conditions.

## PR12-009

Check E (Data processing terms) is always applicable for all supplier applications, requiring verification that purpose limitations, access controls, and deletion terms are explicitly present in the provided materials. This check is consistently triggered across all scenarios, regardless of the supplier's tier, settlement region, or data access type, as evidenced by 15 historical cases where the reward was 1, indicating applicability. The inspection confirms the presence of these terms through material handles (M5) and yields a 'consistent' finding, ensuring compliance with data processing requirements.

## PR12-010

The L1 skill for check F (Onsite staff credentials) is applicable when the supplier provides onsite services (onsite_service: true), and the finding depends on the validity of the staff's qualification. This check is always required for applications with onsite_service set to true, with the outcome determined by whether the qualification is valid. Across all cases, check F was consistently applied when onsite_service was true, and the reward (1) confirmed its applicability, while findings varied based on the qualification_valid status (true/false).
