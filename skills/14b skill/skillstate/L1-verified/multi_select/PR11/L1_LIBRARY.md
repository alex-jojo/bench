# L1 Skill Library

## PR11-001

Check A applies when applicant name matches credential. Check B applies when data_access is 'personal' or supplier_tier is 'premium'. Check C applies when settlement_channel is 'direct'. Check D applies when settlement_channel is 'platform'. Check E applies when data_access is 'personal'. Check F applies when onsite_service is true. Rewards confirm these conditions, with check C's applicability validated by counterexamples where settlement_channel was 'direct' and reward 1 was given. Other checks align with their defined attributes.

## PR11-002

The L1 skill identifies that checks are applied based on specific attribute combinations. Check A (Entity identity) is required when data_access is 'none' or 'anonymous' (observed in 2/8 cases). Check B (Account ownership) applies when data_access is 'none' (2/8 cases) or 'personal' (4/8 cases). Check C (Direct settlement documents) is required for settlement_channel 'direct' (5/8 cases). Check D (Platform payment authorization) applies when settlement_channel is 'platform' (3/8 cases). Check E (Data processing terms) is always required, as terms_present was consistently verified (7/8 cases). Check F (Onsite staff credentials) is triggered when onsite_service is true (3/8 cases). The policy links each check to at most two attributes, with data_access and settlement_channel being most frequently involved.

## PR11-003

Check E (Data processing terms) applies only when data_access is not 'none'. In the observed cases, data_access was 'none' in both instances, leading to a reward of 0 for check E, indicating it was inapplicable. Condition statistics confirm data_access was consistently 'none' across all members, while other attributes like settlement_region and supplier_tier varied. This suggests the check's applicability is determined solely by data_access, with no requirement when data_access is 'none'.

## PR11-004

The L1 skill determines applicable checks based on supplier attributes: Check A applies when applicant name mismatches credentials; Check B is required for personal data access; Check C applies with direct settlement channel; Check D applies with platform settlement channel; Check E is required for personal/anonymous data access; Check F applies only if onsite_service is true. Checks are independent, and their applicability is derived from the supplier's profile attributes, not material quality or action order. The cross_feedback counterexamples do not contradict this rule, as rewards align with onsite_service being true triggering Check F's applicability, even if observations were incomplete.

## PR11-005

Check A (Entity identity) is always required, as it compares the applicant's name with the credential's name, independent of attributes. Check B (Account ownership) applies when data_access is 'personal' or 'anonymous' and onsite_service is true. Check C (Direct settlement documents) applies when settlement_channel is 'direct'. Check D (Platform payment authorization) applies when settlement_channel is 'platform'. Check E (Data processing terms) applies when data_access is 'personal' or 'anonymous'. Check F (Onsite staff credentials) applies when onsite_service is true. The reward for Check A is always 1 because it is explicitly stated as 'always required' in the policy, regardless of other attributes or material quality. No conditions or exceptions are mentioned for Check A, so its applicability is unconditional. The prior observation for Check F (consistent) does not affect Check A's reward calculation, as they are independent checks. The reward for Check A is therefore determined solely by its fixed requirement in the policy, not by any dynamic attributes or prior results.

## PR11-006

Check B (Account ownership) is always required, regardless of the supplier's attributes, as it consistently appears in all reviewed applications. The check compares the applicant's entity ID with the account owner's, and its applicability does not depend on any specific combination of the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). Historical data shows it was applied in every case, with findings ranging from 'consistent' to 'account_owner_mismatch' depending on the alignment of entity IDs.

## PR11-007

Check C applies when settlement_channel is 'direct' and settlement_region is 'domestic'. Check B and E apply when data_access is 'anonymous' or 'personal'. Check A applies when data_access is 'personal' or 'none' and onsite_service is false. Check F applies when onsite_service is true. Check D is never required. The original rule for Check C is contradicted by a counterexample where settlement_region was 'overseas', indicating that settlement_region 'domestic' is now a necessary condition.

## PR11-008

Check D (Platform payment authorization) applies when settlement_channel is 'platform' and data_access is 'anonymous', as observed in consistent cases. However, T12 contradicts this, showing a reward of 0 despite matching attributes, suggesting potential exceptions. Check B applies when applicant_entity_id matches account_owner_entity_id. Check A applies regardless of supplier_tier but may yield findings based on data mismatches. Check E and F's applicability remains uncertain due to insufficient explicit rules. The decision depends on all applicable checks being consistent, with defective findings requiring changes. The T12 counterexample highlights ambiguity in check D's conditions beyond the stated attributes.

## PR11-009

Check E (Data processing terms) is required whenever the supplier's data_access is either 'personal' or 'anonymous', as these are the only possible values for data_access in the observed cases. The check ensures that purpose limitations, access controls, and deletion terms are all present, which are critical for compliance when handling personal or anonymous data.

## PR11-010

Check F (Onsite staff credentials) is applicable if and only if the application's onsite_service is true. This is consistently observed across all examples: when onsite_service is true, the check is applicable (reward 1), and when false, it is not (reward 0). The check's applicability depends solely on the onsite_service attribute, with no exceptions or interactions with other attributes like data_access, settlement_region, or supplier_tier. The finding depends on the qualification_valid field in the material facts, but applicability is determined purely by onsite_service being true.
