# L1 Skill Library

## PR11-001

Check C (Direct settlement documents) is required when the settlement_channel is 'direct', as evidenced by cases where reward 0 was assigned when settlement_channel was 'platform' (e.g., R07, R12). The reward 0 indicates inapplicability for non-direct channels, aligning with the check's focus on direct payment verification. Other checks like B, E, and F depend on attributes like data_access, onsite_service, and supplier_tier, but Check C's applicability is strictly tied to the 'direct' settlement_channel value.

## PR11-002

The L1 skill identifies that check D (Platform payment authorization) is not applicable in most cases, as evidenced by a reward of 0 across multiple historical episodes. This occurs when the settlement_channel is direct or data_access is none, despite the check being inspected. When applicable (e.g., settlement_channel platform and data_access personal/anonymous), the finding is consistent, but the reward is still 0, indicating the check's applicability depends on specific attribute combinations not fully captured in the data. The skill emphasizes inspecting check D only when settlement_channel is platform and data_access is personal or anonymous, while excluding it otherwise to avoid defective findings.

## PR11-003

The L1 skill identifies that check E (Data processing terms) is inapplicable when data_access is 'none', as observed in both cases (R01 and R07) where the reward was 0 despite terms_present being met. This indicates the check depends on data_access being 'anonymous' or 'personal'. The policy applies check E only when data_access is not 'none', regardless of other attributes like supplier_tier or settlement_channel. Other checks (e.g., B) are applied based on distinct attribute combinations, with rewards reflecting applicability. The skill generalizes that data_access 'none' consistently leads to check E being inapplicable across different settlement_channel and supplier_tier configurations.

## PR11-004

Check F (Onsite staff credentials) is inapplicable when onsite_service is false, as evidenced by reward 0 in both cases (R16 and R19) where onsite_service was false. The finding 'consistent' was recorded, but the reward indicates inapplicability, aligning with the policy that check F depends on onsite_service. Settlement_region (domestic/overseas) and other attributes did not affect this check's applicability, which only depends on onsite_service being true. Both cases used the same material_handle 'M6' for check F, but the reward remained 0 due to the false onsite_service value.

## PR11-005

The L1 skill identifies that check A (Entity identity) is applicable when the applicant's name matches the credential, with consistent findings in 14 out of 19 cases. Mismatches occur when names differ (e.g., 'S1' vs 'S2'). Applicability correlates with data_access (anonymous: 9 cases, none: 4, personal: 6), settlement_region (domestic: 7, overseas: 12), and supplier_tier (premium: 10, standard: 9). Consistent findings dominate, but mismatches trigger request_changes. The check is always required, independent of other attributes, with a 14/19 success rate.

## PR11-006

Check B (Account ownership) is applicable when the applicant's entity ID matches the account owner's entity ID. The finding is 'consistent' if they match, and the check is always applicable across all applications. The reward of 1 indicates applicability, and evidence shows that in all inspected cases, the applicant_entity_id and account_owner_entity_id were both 'U1', leading to a consistent finding. This check is required regardless of other attributes, as it consistently applies to all applications with the same entity IDs.

## PR11-007

The L1 skill for this bucket dictates that check C (Direct settlement documents) is applicable when the settlement_channel is 'direct', as evidenced by consistent findings across multiple cases with varying data_access and onsite_service values. Check E (Data processing terms) applies when data_access is not 'none', ensuring purpose limitations, access controls, and deletion terms are present. Check B (Account ownership) is required when the applicant's entity ID matches the account owner's ID, validated by consistent findings in cases with matching IDs. Check F (Onsite staff credentials) is applicable only when onsite_service is 'true', as seen in cases where onsite qualifications were verified. Check A (Entity identity) applies when the applicant's name matches the credential, with findings varying based on identity alignment. These conditions are derived from historical rewards and findings, ensuring checks are triggered by at most two attributes as per the fixed policy.

## PR11-008

Check D ('Platform payment authorization') is applicable when the authorized entity ID matches the applicant's entity ID and the signature is verified. In both cases, the authorized_entity_id was 'U1' (consistent with applicant_entity_id 'U1') and signature_verified was true, leading to a 'consistent' finding (reward 1). This check is required when settlement_channel is 'platform' and data_access is 'anonymous', as observed in all instances. The check's applicability depends on these two attributes, with no variation in outcomes across different supplier tiers (standard/premium).

## PR11-009

The L1 skill for check E (Data processing terms) is always applicable across all supplier applications. The check requires the presence of 'purpose_limitation', 'access_control', and 'deletion' terms in the data processing terms, which are consistently present in all inspected materials (evidence IDs V1-V5). This results in a 'consistent' finding in every case, regardless of other attributes like settlement_region, settlement_channel, or supplier_tier. The check is universally required, earning a reward of 1 in all 13 historical episodes, indicating no variation in applicability based on the five public attributes.

## PR11-010

The L1 skill identifies that check F (Onsite staff credentials) is applicable when onsite_service is true, with findings dependent on qualification_valid status. Checks A (Entity identity) and B (Account ownership) are consistently applicable across all cases, requiring matching entity IDs. Check E (Data processing terms) is required when terms_present includes purpose_limitation, access_control, and deletion. For check D (Platform payment authorization), it applies when settlement_channel is platform and authorization is verified. The policy requires checks based on at most two attributes, with onsite_service and data_access influencing check F's applicability. Rewards for check F vary, indicating conditional applicability, while checks A and B are always required. The skill emphasizes that findings like 'onsite_qualification_invalid' occur when qualification_valid is false, necessitating request_changes in such cases.
