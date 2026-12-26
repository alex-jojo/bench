# L1 Skill Library

## PR04-001

The organization's review policy applies checks based on specific attribute combinations: Check A (Entity identity) when onsite_service is true; Check B (Account ownership) when data_access is none; Check C (Direct settlement documents) is always required regardless of settlement_channel; Check D (Platform payment authorization) when settlement_channel is platform; Check E (Data processing terms) when data_access is not none. Rewards confirm Check C is universally required, even with settlement_channel=direct, and Check E applies when data_access≠none. Uncertainty remains for Check F (Onsite staff credentials) due to lack of attribute linkage and potential exceptions in Check C applicability, though no counterexamples exist in the evidence.

## PR04-002

Check D (Platform payment authorization) applies when the settlement_channel is platform, requiring verification of the authorizing entity and signature. This is determined by the check's purpose and the presence of platform settlement channels in the application, regardless of other attributes.

## PR04-003

Check E applies only when data_access is **personal** or **anonymous**, regardless of supplier_tier. Evidence shows that when data_access=none, Check E is inapplicable (reward 0), while cases with data_access=personal/anonymous (reward 1) confirm applicability even with varying supplier_tier values (standard/premium). The original skill incorrectly included supplier_tier as a condition, but cross_feedback and in_bucket examples contradict this, confirming data_access alone determines Check E's applicability. Supplier_tier is not a factor.

## PR04-004

Check F (Onsite staff credentials) is applicable regardless of onsite_service, as it was inspected even when onsite_service was false. Check E (Data processing terms) is required when data_access is 'anonymous' or 'personal', requiring all three terms. Checks A and B are applied when entity identity and account ownership match. Checks C and D depend on settlement_channel: C for 'direct', D for 'platform'. A defective finding in any check leads to request_changes. Reward 1 for applicable checks, 0 otherwise. Uncertainty remains for Check F's universal applicability due to lack of counterexamples when onsite_service is false.

## PR04-005

The L1 skill for this bucket is that each check applies based on specific attributes: Check A (Entity identity) and Check B (Account ownership) are always required regardless of attributes. Check C (Direct settlement documents) applies when settlement_channel is 'direct', Check D (Platform payment authorization) applies when settlement_channel is 'platform', Check E (Data processing terms) applies when data_access is 'personal' or 'anonymous', and Check F (Onsite staff credentials) applies when onsite_service is true. These conditions are derived from consistent patterns across all cases, where checks were applied based on the presence of specific attributes in the application profile.

## PR04-006

Check B (Account ownership) compares the applicant's entity ID with the account owner's entity ID. It is applicable whenever both IDs are present in the application. A finding of 'consistent' occurs when they match, while 'account_owner_mismatch' is returned if they differ. The check is always required when both entity IDs are available, regardless of other attributes like data access, settlement region, or supplier tier.

## PR04-007

Check C (Direct settlement documents) applies when the settlement_channel is 'direct' and the settlement_region is 'overseas'. This is consistently observed across all cases where these two attributes are set, regardless of data_access, onsite_service, or supplier_tier values.

## PR04-008

Check D applies when the application's settlement_channel is 'platform' and settlement_region is 'overseas'. The original rule missed the settlement_region condition, but the counterexample (T09) showed that when settlement_region was 'domestic', even with 'platform' channel, the reward was 0. All in_bucket examples had 'overseas' region, aligning with the revised rule. The check's applicability depends on both attributes, not just settlement_channel alone.

## PR04-009

Check E applies when data_access is 'personal' or 'anonymous'. The reward is 1 when the check applies, regardless of the finding, as all examples with data_access ≠ 'none' had expected reward 1. The check verifies purpose limitations, access controls, and deletion terms are present, with findings 'consistent' or 'data_terms_missing', but the reward depends solely on applicability, not the finding's validity.

## PR04-010

Check F is required if and only if the supplier provides onsite services (onsite_service is true). The check applies exclusively based on this condition, regardless of other attributes like settlement region, channel, data access, or supplier tier. When onsite_service is true, the check is applicable (reward 1); when false, it is not (reward 0). No exceptions or additional conditions are observed.
