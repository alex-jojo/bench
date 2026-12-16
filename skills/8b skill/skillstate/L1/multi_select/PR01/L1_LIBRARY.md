# L1 Skill Library

## PR01-001

The L1 skill for this bucket indicates that check C (Direct settlement documents) is applicable when the settlement_channel is 'direct'. However, in the observed cases, check C was inspected across applications with varying settlement_channel values (both 'direct' and 'platform'), and the reward for check C was consistently 0, suggesting it was not applicable in these instances. This discrepancy implies that the applicability of check C may depend on additional attributes not captured in the provided data, or that the check's conditions are more nuanced, possibly involving interactions between settlement_channel and other attributes like data_access or onsite_service. Despite this, the inspection of check C was performed in multiple cases, with findings of 'consistent' in some instances, but the reward remained 0, indicating the check was not deemed applicable according to the policy's fixed criteria.

## PR01-002

Check D (Platform payment authorization) is applicable only when the settlement_channel is 'platform'; it is inapplicable when the settlement_channel is 'direct'. In the observed cases, all inspections of check D occurred with settlement_channel set to 'direct', resulting in a reward of 0, indicating non-applicability. This aligns with the policy that check D depends on the settlement_channel attribute, specifically requiring it to be 'platform' for applicability. The reward values and inspection outcomes consistently support this condition across the three cases (R01, R10, R14), where no instance of 'platform' was present, leading to check D being marked as non-applicable.

## PR01-003

The L1 skill identifies that check E (Data processing terms) is not applicable in cases where data_access is 'none' or 'anonymous' and settlement_region is 'overseas' or 'domestic'. In both observed cases (R02 and R10), check E was inspected but rewarded 0, indicating inapplicability. The policy links check E to at most two attributes: data_access and settlement_region. In R02 (data_access: 'none', settlement_region: 'overseas'), check E was skipped despite being inspected, while in R10 (data_access: 'anonymous', settlement_region: 'domestic'), it also yielded 0 reward. Other checks (A, B, C, D, F) were applied based on attributes like onsite_service (true) and supplier_tier (premium), with varying outcomes: R02 approved, R10 requested changes due to a defect in check F. The skill emphasizes that check applicability is strictly determined by attribute combinations, not material quality or inspection order, with no single attribute dictating requirements.

## PR01-004

The L1 skill identifies that check F (Onsite staff credentials) is applied when supplier_tier is 'premium' and onsite_service is false, with a reward of 0 for 'standard' tiers or 'none' data_access. Consistent findings (e.g., matching entity IDs and valid qualifications) lead to 'approve', while mismatches (e.g., account_owner_mismatch) trigger 'request_changes'. Across 3 cases, check F was inspected 3 times, with 2 consistent results and 1 defective finding, reflecting its dependency on supplier_tier and data_access attributes.

## PR01-005

Check A (Entity identity) is always applicable and typically consistent, as the applicant's name matches the credential in all cases. Other checks depend on specific attribute combinations: Check B (Account ownership) requires the applicant's entity ID to match the account owner's ID; Check C (Direct settlement documents) requires valid certificates; Check D (Platform payment authorization) needs authorized entity verification; Check E (Data processing terms) mandates presence of purpose limitations, access controls, and deletion terms; and Check F (Onsite staff credentials) requires valid qualifications. The review policy consistently applies these checks based on the supplier's profile attributes, with findings determined by matching criteria or document validity.

## PR01-006

The L1 skill for this bucket determines the applicability of each check based on the supplier's profile attributes. Check B (Account ownership) is always applicable as it compares applicant_entity_id and account_owner_entity_id, with a consistent finding when they match (reward 1) and a mismatch otherwise. Check A (Entity identity) is applicable when applicant_name and credential_name match, yielding a consistent finding. Other checks (C, D, E, F) depend on combinations of attributes like settlement_region, settlement_channel, data_access, and onsite_service. For example, Check C (Direct settlement documents) applies when settlement_channel is 'direct' and data_access is 'personal', while Check D (Platform payment authorization) applies when settlement_channel is 'platform'. The skill identifies that checks are triggered by specific attribute pairs, and findings are determined by their values, with rewards indicating applicability. Defective findings (e.g., account_owner_mismatch) do not invalidate the check's applicability but require corrective action.

## PR01-007

Check C (Direct settlement documents) applies when the supplier's settlement_channel is 'direct' and settlement_region is 'overseas'. This is evidenced by multiple cases (R01, R04, R06, R08, R12) where these attributes were present, and the reward was 1 for each inspection. The condition_statistics confirm that all applicable instances of check C occurred with 'direct' channel and 'overseas' region, with no variation in these attributes across the five cases. Data_access and onsite_service did not influence the applicability of check C in these scenarios.

## PR01-008

Check D (Platform payment authorization) is applicable when the settlement_channel is 'platform' and the authorized_entity_id matches the applicant_entity_id, with a valid signature_verified status. Historical data shows consistent rewards (reward=1) for cases where these conditions are met, regardless of data_access type (none, personal, anonymous) or onsite_service status. The check verifies alignment between applicant and authorized entities, ensuring platform payment authorization validity.

## PR01-009

Check E (Data processing terms) is applicable when the supplier's data_access is set to 'personal'. This check requires the presence of purpose limitations, access controls, and deletion terms in the application materials. Across all observed cases, check E was consistently applied whenever data_access was 'personal', regardless of settlement_region, settlement_channel, onsite_service, or supplier_tier. The reward for this check was always 1 when these terms were present, indicating it is a required check for suppliers with personal data access. No other attributes influenced its applicability, making data_access the sole determining factor.

## PR01-010

The L1 skill for check F (Onsite staff credentials) is always applicable when onsite_service is true, as evidenced by 11/11 cases where it was inspected and rewarded. The finding depends on the validity of the staff's qualification: 'consistent' if the applicant's entity ID matches the employer's and the qualification is valid, leading to approval; 'onsite_qualification_invalid' if the qualification is invalid, prompting request_changes. This check is required by the policy when onsite_service is true, regardless of other attributes like settlement_region, settlement_channel, data_access, or supplier_tier. The outcome varies based on the qualification's validity, not other fields, as all cases with onsite_service true triggered the check.
