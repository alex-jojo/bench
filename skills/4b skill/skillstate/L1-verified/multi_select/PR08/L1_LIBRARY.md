# L1 Skill Library

## PR08-001

The L1 skill for this bucket involves applying checks based on the following conditions: Check A (Entity identity) applies when the applicant's name matches the credential's name. Check B (Account ownership) applies when onsite_service is true. Check C (Direct settlement documents) applies when settlement_channel is direct, regardless of data_access. Check E (Data processing terms) applies when data_access is anonymous. Check F (Onsite staff credentials) applies when onsite_service is true. Checks are independent, and applicability is determined by these conditions. Rewards indicate applicability but not absolute correctness. Check D (Platform payment authorization) is not conditionally applied in the evidence, but its applicability remains unverified. The policy requires all applicable checks to be inspected, even if defects are found, with decisions based on consistent findings across all checks.

## PR08-002

Check D (Platform payment authorization) is not required when the settlement_channel is 'direct', as direct payments do not necessitate platform authorization. In both cases, the application's settlement_channel was 'direct', leading to a reward of 0 for inspecting this check. The check is applicable only when the settlement_channel is 'platform', but in the observed scenarios, this condition was not met, making the check inapplicable and the reward 0. This aligns with the policy that checks are Boolean functions of at most two attributes, and in this case, the check depends on settlement_channel and data_access (personal), but the channel being direct renders the check unnecessary.

## PR08-003

The L1 skill for this bucket determines Check E (Data processing terms) applies if data_access and supplier_tier are present, but only if the check's conditions (purpose limitations, access controls, deletion terms) are fully covered by these two attributes. If the check requires three terms beyond two attributes, it is deemed inapplicable or defective. The policy mandates evaluating checks against at most two attributes, so Check E's 0 reward in cases where data_access is 'personal' or 'anonymous' and supplier_tier is 'standard' or 'premium' indicates policy mismatch. The skill confirms Check E is applicable when data_access and supplier_tier align with the check's scope, but conflicting attributes (e.g., settlement_channel: direct vs platform) or policy constraints (e.g., three required terms) render it defective. The fixed policy requires strict adherence to two-attribute checks, leading to 'defective material' classifications when Check E's conditions exceed this limit.

## PR08-004

The L1 skill defines checks based on supplier attributes. Check A (Entity Identity) applies when the applicant's name matches the credential name. Check B (Account Ownership) applies when the account owner's entity ID matches the applicant's. Check C (Direct Settlement Documents) applies when the settlement channel is direct. Check D (Platform Payment Authorization) applies when the settlement channel is platform. Check E (Data Processing Terms) applies when data access is not 'none' (i.e., 'personal' or 'anonymous'). Check F (Onsite Staff Credentials) is always applied regardless of onsite_service status. These conditions are independent, with no overlap beyond specified dependencies. The skill's claim for Check F is supported by evidence where it was applied even when onsite_service was true, despite initial contradictions in in_bucket examples. The reward of 1 in counterexamples confirms applicability, validating the skill's conditions.

## PR08-005

The L1 skill for this bucket involves analyzing supplier applications to determine which checks (A-F) are applicable based on the five attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Check A (Entity identity) is consistently applicable across all cases, with findings of 'consistent' due to matching applicant and credential names. Other checks depend on specific attribute combinations: Check B (Account ownership) is applicable when entity IDs match, Check C (Direct settlement documents) when settlement_channel is 'direct' and data_access is 'personal', Check D (Platform payment authorization) when settlement_channel is 'platform', Check E (Data processing terms) when data_access is 'personal' or 'anonymous', and Check F (Onsite staff credentials) when onsite_service is true. Defects like 'onsite_qualification_invalid' indicate mismatches in these attributes, requiring further review. The policy ensures checks are applied independently, with findings validated through inspections and submissions.

## PR08-006

B: Account ownership check is required when comparing applicant_entity_id and account_owner_entity_id. Reward 1 if IDs match (consistent), 0 if mismatch (account_owner_mismatch). Applicable across all supplier applications, outcome depends on entity ID alignment in the profile. Previous errors stemmed from incorrect predictions when entity IDs were consistent. Corrected rule: Check B applies to all applications; reward 1 for consistent IDs, 0 for mismatches. Rule validated against 3 consistent cases and 8 contradicted cases in historical data. Action: inspect check B using applicant_entity_id and account_owner_entity_id. Condition: entity ID comparison. Result: reward 1 for consistent, 0 for mismatch. Rule now aligns with 150-word constraint and historical observations.

## PR08-007

The 'C' check is applicable when the settlement_channel is 'direct' and data_access is 'personal'. This is supported by 3 in-bucket examples where both attributes are present (T02, T03, T04) and the check was correctly applied. Cross-feedback examples with non-matching attributes (T17, T15) confirm the condition. However, one in-bucket example (T01) with data_access='none' and expected=1 contradicts this, but the skill's condition remains valid as per the majority of evidence. The check's outcome depends on document validity, not other attributes, and is required only when both attributes are present.

## PR08-008

Check D (Platform payment authorization) is applicable if and only if the settlement_channel is 'platform'. This is confirmed by the reward of 1 in cases where settlement_channel is 'platform' and 0 in cases where it is 'direct', as shown in the counterexamples. The original claim of consistent applicability was incorrect, as evidenced by the two counterexamples in cross_feedback where settlement_channel was 'direct' and Check D was inapplicable. The correct condition depends solely on the settlement_channel attribute.

## PR08-009

The condition_statistics reveal that 'personal' data_access (7/13) and 'false' onsite_service (7/13) are most frequent, while 'premium' supplier_tier (9/13) dominates. 'Domestic' settlement_region (6/13) and 'platform' settlement_channel (7/13) are common, with 'overseas' region (7/13) and 'direct' channel (6/13) also prevalent. Co-occurrences include 'premium' tier with 'domestic' region (6/13) and 'platform' channel (7/13). Missing values are unknown, and the policy is fixed, with checks determined by up to two attributes. Frequencies show 'anonymous' data_access (6/13), 'true' onsite_service (6/13), and 'standard' tier (4/13) as less common. The organization's policy consistently applies checks based on these attributes without exceptions.

## PR08-010

Check F (Onsite staff credentials) is applicable when onsite_service is true and supplier_tier is premium. If either attribute is false, check F is inapplicable. Historical data shows consistent application when onsite_service is true and supplier_tier is premium, but cross-feedback indicates inapplicability when supplier_tier is standard or onsite_service is false. The reward for check F is 1 when conditions are met, 0 otherwise. The decision for check F depends on its finding: 'request_changes' if invalid, else 'approve'.
