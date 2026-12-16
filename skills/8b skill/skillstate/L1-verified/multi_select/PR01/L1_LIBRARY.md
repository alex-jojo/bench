# L1 Skill Library

## PR01-001

The L1 skill for check C (Direct settlement documents) is applicable when settlement_channel is 'direct' and data_access is 'personal', but this condition is not consistently met in observed cases. Despite the initial hypothesis that 'direct' settlement_channel alone triggers check C, counterexamples show that reward 0 was assigned even when settlement_channel was 'direct' and data_access was 'personal' or 'anonymous'. This inconsistency suggests the applicability depends on additional attributes (e.g., onsite_service or supplier_tier), though the exact combination remains uncertain. The policy’s fixed criteria prioritize interactions between at most two attributes, but the observed data lacks sufficient clarity to determine the precise conditions, leaving some cases unobserved.

## PR01-002

Check D (Platform payment authorization) is applicable only when the settlement_channel is 'platform'; it is inapplicable when the settlement_channel is 'direct'. In the observed cases, all inspections of check D occurred with settlement_channel set to 'direct', resulting in a reward of 0, indicating non-applicability. This aligns with the policy that check D depends on the settlement_channel attribute, specifically requiring it to be 'platform' for applicability. The reward values and inspection outcomes consistently support this condition across the three cases (R01, R10, R14), where no instance of 'platform' was present, leading to check D being marked as non-applicable.

## PR01-003

Check E (Data processing terms) is applicable only when data_access is 'personal', irrespective of settlement_region, settlement_channel, onsite_service, or supplier_tier. Inapplicable if data_access is 'none' or 'anonymous'. Observed cases with 'personal' data_access (T02, T20, T14, T12) received reward 1, while 'none' (R02) and 'anonymous' (R10) cases received 0. The policy explicitly ties Check E's applicability to data_access alone, with no exceptions or interactions with other attributes. No uncertain cases remain.

## PR01-004

Check F (Onsite staff credentials) is applied when onsite_service is true, with a reward of 1 regardless of supplier_tier. The original claim linking supplier_tier to applicability is invalid, as counterexamples show check F is applied for both 'standard' and 'premium' tiers when onsite_service is true. Consistent findings (e.g., valid credentials) lead to 'approve', while defects (e.g., credential mismatches) trigger 'request_changes'. The condition depends solely on onsite_service being true, with no dependency on supplier_tier or data_access attributes.

## PR01-005

Check A (Entity identity) is always applicable and typically consistent, as the applicant's name matches the credential in all cases. Other checks depend on specific attribute combinations: Check B (Account ownership) requires the applicant's entity ID to match the account owner's ID; Check C (Direct settlement documents) requires valid certificates; Check D (Platform payment authorization) needs authorized entity verification; Check E (Data processing terms) mandates presence of purpose limitations, access controls, and deletion terms; and Check F (Onsite staff credentials) requires valid qualifications. The review policy consistently applies these checks based on the supplier's profile attributes, with findings determined by matching criteria or document validity.

## PR01-006

The immediate reward is 1 for Check B (Account ownership) as it is always applicable. The skill's rule states that Check B compares applicant_entity_id and account_owner_entity_id, with a consistent finding when they match. Since the historical records show expected rewards of 1 for all instances of Check B, the applicability is confirmed. The reward is determined by whether the check applies, not the finding's correctness. Thus, the reward remains 1 for valid inspections of Check B.

## PR01-007

Check C (Direct settlement documents) applies when the supplier's settlement_channel is 'direct' and settlement_region is 'overseas'. This is evidenced by multiple cases (R01, R04, R06, R08, R12) where these attributes were present, and the reward was 1 for each inspection. The condition_statistics confirm that all applicable instances of check C occurred with 'direct' channel and 'overseas' region, with no variation in these attributes across the five cases. Data_access and onsite_service did not influence the applicability of check C in these scenarios.

## PR01-008

Check D (Platform payment authorization) is applicable when the settlement_channel is 'platform', regardless of other attributes. Historical data shows consistent rewards (reward=1) for cases where this condition is met, irrespective of data_access type, onsite_service status, or supplier_tier. The check verifies platform payment authorization validity through alignment between applicant and authorized entities. Uncertainty remains for cases where authorized_entity_id is unspecified or signature_verified status is missing. The reward is 1 when the check applies (settlement_channel='platform'), and 0 otherwise, with no dependency on other attributes.

## PR01-009

Check E (Data processing terms) is applicable when the supplier's data_access is set to 'personal'. This check requires the presence of purpose limitations, access controls, and deletion terms in the application materials. Across all observed cases, check E was consistently applied whenever data_access was 'personal', regardless of settlement_region, settlement_channel, onsite_service, or supplier_tier. The reward for this check was always 1 when these terms were present, indicating it is a required check for suppliers with personal data access. No other attributes influenced its applicability, making data_access the sole determining factor.

## PR01-010

The L1 skill for check F (Onsite staff credentials) is always applicable when onsite_service is true, as evidenced by 11/11 cases where it was inspected and rewarded. The finding depends on the validity of the staff's qualification: 'consistent' if the applicant's entity ID matches the employer's and the qualification is valid, leading to approval; 'onsite_qualification_invalid' if the qualification is invalid, prompting request_changes. This check is required by the policy when onsite_service is true, regardless of other attributes like settlement_region, settlement_channel, data_access, or supplier_tier. The outcome varies based on the qualification's validity, not other fields, as all cases with onsite_service true triggered the check. The reward is 1 when applicable (onsite_service=true) and 0 when inapplicable (onsite_service=false), with no dependency on other attributes.
