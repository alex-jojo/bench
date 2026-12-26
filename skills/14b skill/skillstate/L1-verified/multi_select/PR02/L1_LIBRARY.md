# L1 Skill Library

## PR02-001

The L1 skill for this bucket indicates that check C (Direct settlement documents) is always required regardless of attributes, as it was applied in all cases. Check D (Platform payment authorization) is required when settlement_channel is platform, as seen in cases R11 and R19. Check B (Account ownership) is required when data_access is none, as observed in cases R05, R11, and R19. Check A (Entity identity) and F (Onsite staff credentials) show inconsistent patterns in the data, but based on the provided cases, check A may be required for standard supplier_tier applications, while check F might be required regardless of onsite_service status. The policy enforces that each check depends on at most two attributes, and the observed conditions align with these dependencies.

## PR02-002

Each check applies based on specific attribute combinations: Check A (Entity identity) is required when data_access is 'none' and onsite_service is true; Check B (Account ownership) applies when supplier_tier is 'premium'; Check C (Direct settlement documents) is always required as settlement_channel is 'direct'; Check D (Platform payment authorization) applies when settlement_channel is 'platform'; Check E (Data processing terms) applies when data_access is 'personal' or 'anonymous'; Check F (Onsite staff credentials) is required when onsite_service is true. These conditions are derived from observing that checks are triggered by attribute pairs, with Check D corrected to apply when settlement_channel is 'platform' based on counterexamples where it was applicable under that condition, contradicting the original claim that it was excluded due to 'direct' settlement channel.

## PR02-003

Check E (Data processing terms) applies only when the supplier has access to personal data (data_access: 'personal'), as it is not required for 'none' or 'anonymous' data access levels. In observed cases with 'none' and 'anonymous' access, the check was inspected but received a reward of 0, confirming inapplicability. Counterexamples with 'personal' data access consistently received a reward of 1, validating applicability. No other attributes (e.g., settlement_region, supplier_tier) or material content (e.g., purpose limitations) influence this condition.

## PR02-004

Check F (Onsite staff credentials) is required only when onsite_service is true, as all cases with onsite_service: true (e.g., T05, T04) received reward 1 for applicability, while cases with onsite_service: false (e.g., T09, T01, T02) had expected reward 0. The original claim of universal applicability is contradicted by these examples, indicating dependency solely on onsite_service.

## PR02-005

Check A (Entity identity) applies whenever the applicant's name is compared to the credential name, regardless of other attributes. It is always required when verifying entity identity, and its finding depends on whether the names match. A 'consistent' result occurs when names match (e.g., S1 vs S1), while 'subject_identity_mismatch' arises when they differ (e.g., S1 vs S2). The check is independent of settlement region, channel, data access, or supplier tier, and is applied in all cases where name verification is performed.

## PR02-006

Check B (Account ownership) is always required, regardless of the supplier's attributes. It compares entity IDs and applies universally, making it mandatory for all applications. The reward is 1 as the check is required in all cases, consistent with the policy and historical data showing no contradictions. The testable rule confirms this condition across all observed scenarios without exceptions.

## PR02-007

Check C (Direct settlement documents) is required when the supplier's settlement_channel is 'direct' and settlement_region is 'overseas'. Historical inspections showed Check C was applicable in all 6 in_bucket examples where settlement_channel was 'direct' and settlement_region was 'overseas'. However, three counterexamples in cross_feedback revealed that when settlement_region was 'domestic' (even with settlement_channel='direct'), Check C was not applicable (reward=0). This indicates the condition depends on both settlement_channel and settlement_region. The initial rule omitted settlement_region, leading to contradictions. The revised rule aligns with all observed cases: Check C applies only when settlement_channel='direct' AND settlement_region='overseas'.

## PR02-008

Check D (Platform payment authorization) applies when the settlement_channel is 'platform', regardless of other attributes. Historical data shows that in all cases where this check was inspected, the settlement_channel was 'platform', and the reward was 1, indicating applicability. The check verifies the authorizing entity and signature, which are relevant to platform-based payments. Other attributes like data_access or onsite_service do not influence this check's requirement.

## PR02-009

The organization's review policy applies checks based on specific supplier attributes: Check E (Data processing terms) is required when data_access is 'personal'; Check C (Direct settlement documents) when settlement_channel is 'direct'; Check D (Platform payment authorization) when settlement_channel is 'platform'; Check F (Onsite staff credentials) when onsite_service is 'true'; Check B (Account ownership) is always required. Check E is not required when data_access is 'none' (reward 0 in such cases), though this remains uncertain due to lack of explicit claims. Data_access values like 'anonymous' also yield reward 0 for Check E, but no definitive rule exists for these cases. Other checks depend on their respective attributes as described, with no contradictions observed.

## PR02-010

Check F (Onsite staff credentials) applies when the supplier's profile indicates onsite_service is true. In all observed cases, onsite_service is consistently set to true, making this check always required. The check verifies the staff member's employer and credential validity, returning 'consistent' if the applicant_entity_id matches the employer_entity_id and qualification_valid is true, or 'onsite_qualification_invalid' otherwise. This check is independent of other attributes like settlement_region, settlement_channel, data_access, or supplier_tier, and is triggered solely by the presence of onsite_service.
