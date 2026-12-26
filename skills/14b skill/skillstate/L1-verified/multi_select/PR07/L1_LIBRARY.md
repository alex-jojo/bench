# L1 Skill Library

## PR07-001

The L1 skill identifies that check applicability depends on specific attribute combinations. Check C (Direct settlement documents) is inapplicable (reward 0) when settlement_channel is 'platform' or data_access is 'anonymous,' but applicable (reward 1) when settlement_channel is 'direct' regardless of data_access. Checks A and B are applicable when applicant_name/credential_name or entity IDs match. Check D (Platform payment authorization) is applicable only when settlement_channel is 'platform.' Check E requires all three data terms (purpose_limitation, access_control, deletion). Check F (Onsite staff credentials) is applicable when onsite_service is 'true.' The policy enforces checks based on at most two attributes per check, with findings tied to attribute matches (e.g., 'consistent' for matching IDs or valid documents). Counterexamples reveal that check C's applicability is not strictly tied to platform or anonymous data access, but to direct settlement channels.

## PR07-002

The organization's fixed review policy requires checks based on specific attributes: Check D (Platform payment authorization) applies when settlement_channel is platform, not direct, as evidenced by counterexamples where settlement_channel=platform and Check D was marked applicable (reward=1). Check C applies when settlement_region is domestic and settlement_channel is direct. Check E applies when data_access is personal. Checks A and B are always required, while F applies when onsite_service is true. The original rule for Check D was incorrect; it applies when settlement_channel is platform, not direct, based on counterexamples.

## PR07-003

Check E (Data processing terms) applies only when the supplier has data access other than 'none' (i.e., 'anonymous' or 'personal'), as evidenced by the case where data_access was 'none' and the check received a reward of 0 despite being inspected. This indicates the policy requires check E only when data_access is not 'none', aligning with the condition_statistics showing data_access was 'none' in this instance.

## PR07-004

Check F (Onsite staff credentials) is not applicable when the supplier's onsite_service is false, regardless of other attributes. In all recorded cases, onsite_service was false, leading to inapplicable checks with reward 0, and no requirement for onsite staff verification.

## PR07-005

The immediate reward for inspecting check A is consistently 1 based on historical data, as check A (Entity identity) is always applicable when the applicant's name matches the credential. No instance shows check A being inapplicable, regardless of other checks' findings or material validity. The reward is 0 only if the check is inapplicable based on attributes, which is not observed here.

## PR07-006

Check B (Account ownership) is always required, as it was consistently applied across all cases regardless of the supplier's attributes. The check compares the applicant's entity ID with the account owner's, and a mismatch results in a defective finding, necessitating a request for changes. Other checks like A, C, D, E, and F are conditionally applied based on specific attributes (e.g., data_access, onsite_service, settlement_channel), but Check B remains universally applicable.

## PR07-007

The applicable checks are determined by the supplier's attributes: Check A (Entity identity) is always required. Check B (Account ownership) applies when data_access is personal or onsite_service is true. Check C (Direct settlement documents) is required when settlement_channel is direct. Check D (Platform payment authorization) applies when settlement_channel is platform. Check E (Data processing terms) is required when data_access is personal or anonymous. Check F (Onsite staff credentials) applies when onsite_service is true.

## PR07-008

The applicable checks for the current supplier application are determined by the following conditions: Check D (Platform payment authorization) is required when the settlement_channel is 'platform', as observed in all examples where this condition was met. Check A (Entity identity) applies when the supplier_name matches the credential name (e.g., 'S1'). Check B (Account ownership) is required when data_access is 'anonymous' or 'personal'. Check C (Direct settlement documents) is triggered when settlement_region is 'domestic' and settlement_channel is 'platform'. Check E (Data processing terms) applies if data_access is 'personal' or supplier_tier is 'premium'. Check F (Onsite staff credentials) is required when onsite_service is true. These conditions align with the examples, where checks were applied based on combinations of the attributes. The cross_feedback example shows that Check D was incorrectly applied when settlement_channel was 'direct', resulting in a 0 reward, but the skill explicitly ties Check D to the 'platform' channel. No contradictions were found in the provided examples.

## PR07-009

Check E (Data processing terms) is required when either data_access is 'personal' or onsite_service is true. This is supported by cases where these conditions were met and the check was applied, including instances where terms were missing (e.g., R19). The check ensures purpose limitations, access controls, and deletion terms are present, regardless of settlement channel or supplier tier.

## PR07-010

Check F applies only when onsite_service is true, as confirmed by consistent rewards of 1 in all in_bucket examples with onsite_service: true and a counterexample with onsite_service: false earning reward 0. Other checks (A-E) may depend on attributes like settlement_channel (direct/platform), data_access (personal/anonymous), or supplier_tier (standard/premium), but insufficient examples prevent definitive conditions. The observed data shows no contradictions for Check F, while other checks remain uncertain due to limited cross-validated cases.
