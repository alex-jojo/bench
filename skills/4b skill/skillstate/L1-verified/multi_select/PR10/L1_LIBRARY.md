# L1 Skill Library

## PR10-001

The L1 skill identifies that check C (Direct settlement documents) applies when settlement_channel and settlement_region are present, regardless of their values. Check E (Data processing terms) applies when data_access is personal or anonymous. Check F (Onsite staff credentials) applies when data_access and supplier_tier are present. The initial claim that check C has zero reward is contradicted by observations where reward 1 was given for valid inspections. The policy requires checks to be Boolean functions of at most two attributes, with C tied to settlement_channel and region, E to data_access, and F to data_access and supplier_tier. Uncertainty remains for checks D and F in cases where attributes are present but no explicit rules confirm applicability.

## PR10-002

The L1 skill for this bucket involves evaluating supplier applications by inspecting checks (A-F) based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Each check applies to at most two attributes, with applicability determined by specific combinations. For example, check D (Platform payment authorization) requires platform settlement_channel and personal data_access, but rewards of 0 indicate it may not apply in cases where settlement_channel is 'direct' (as in 6/6 cases) or data_access is 'none' (as in 2/6 cases). Similarly, check E (Data processing terms) depends on purpose_limitation, access_control, and deletion terms being present, which is verified in 1/6 cases. The skill emphasizes that checks are independent, and all applicable checks must be inspected even if defects are found, with decisions based on consistent findings (approve) or defective findings (request_changes).

## PR10-003

Check E (Data processing terms) is required when data_access is 'personal' or 'premium', ensuring all terms (purpose limitation, access control, deletion) are present. However, the applicability of Check E is not solely determined by data_access; other attributes like supplier_tier or settlement_channel may influence its requirement. The original skill's condition holds in some cases (e.g., T03, T05), but counterexamples (e.g., T06) suggest inconsistencies where data_access is 'personal' but Check E is not applied. This uncertainty arises from incomplete conditions in the skill, as other factors may override the data_access rule. Therefore, Check E is required when data_access is 'personal' or 'premium', but its applicability remains uncertain when other attributes interact with these conditions.

## PR10-004

The L1 skill determines check applicability based on supplier attributes. Check A (Entity identity) is always required as the supplier name and credential name are consistently 'S1'. Check F (Onsite staff credentials) is always required, regardless of attributes, as evidenced by its consistent application across all cases. Check C (Direct settlement documents) applies when the settlement channel is 'direct'. Check D (Platform payment authorization) applies when the settlement channel is 'platform'. Check E (Data processing terms) requires all three terms (purpose limitation, access control, deletion) to be present. However, Check B (Account ownership) is only required when entity IDs differ, but this condition is uncertain due to missing data in some cases. The skill's claims are validated in most scenarios, but exceptions arise when data is incomplete, leading to tentative conclusions for certain checks.

## PR10-005

A: Entity identity is always required regardless of attributes. The check's applicability is fixed, so its reward depends on correct application. The previous observation for check B (consistent) indicates correct execution. Since check A is universally applicable, the reward for its correct inspection is 1. The one unknown case does not invalidate the universal requirement. The prediction was null due to uncertainty about the unknown case, but the skill's policy ensures check A is always applied, leading to a reward of 1.

## PR10-006

The L1 skill for this bucket involves evaluating supplier applications by inspecting checks based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Check B (Account ownership) is always applicable, comparing the account owner's entity ID with the applicant's. If they match, the finding is 'consistent'; if not, it's 'account_owner_mismatch'. Other checks (A, C, D, E, F) are conditionally applicable based on specific attribute combinations. For example, Check A (Entity identity) requires matching applicant and credential names, while Check C (Direct settlement documents) depends on data_access and settlement_channel. The policy mandates inspecting all applicable checks, with findings determined by attribute values. Defects in checks (e.g., mismatches) trigger 'request_changes', while consistent results lead to 'approve'. The review process ensures all checks are completed, even if defects are found, and submissions are validated against the application's attributes.

## PR10-007

Check C (Direct settlement documents) is applicable only when settlement_channel is 'direct' and settlement_region is 'domestic'. Other checks (A, B, D, E, F) are conditionally applicable based on their respective attributes. Check A depends on data_access, Check B on onsite_service, Check D on supplier_tier, Check E on data_access and supplier_tier, and Check F on onsite_service and data_access. The cross_feedback contradicts the initial claim that Check C is always applicable, revealing that both settlement_channel and settlement_region must be 'direct' and 'domestic', respectively, for Check C to apply. This aligns with the policy that each check is a Boolean function of at most two attributes, ensuring consistency across all cases.

## PR10-008

The L1 skill determines applicable checks based on the supplier's attributes. Check A (Entity identity) is always required as it compares applicant and credential names. Check B (Account ownership) is always required as it verifies entity IDs. Check D (Platform payment authorization) is required only when the settlement_channel is 'platform'. Check F (Onsite staff credentials) is required only when onsite_service is true. Checks C and E are not required based on observed cases. The decision is 'approve' if all applicable checks are consistent, otherwise 'request_changes'.

## PR10-009

Check E (Data processing terms) is applicable when the supplier's data_access is 'personal' and their supplier_tier is 'premium'. This is supported by 5 consistent cases where these attributes were present, and 2 contradicted cases where they were not. The cross_feedback confirms that when data_access is 'none' and supplier_tier is 'standard', Check E is not applicable, aligning with the condition. While one cross_feedback case shows a potential inconsistency (expected 1 vs actual 0), the majority of evidence and historical cases consistently validate the rule. The policy requires evaluating checks based on at most two attributes, and this rule aligns with observed conditions across multiple applications.

## PR10-010

The L1 skill determines check applicability based on supplier attributes. Check F (Onsite staff credentials) is required only when onsite_service is true, not always. Check E (Data processing terms) is required when data_access is not 'none'. Check C (Direct settlement documents) is required when settlement_channel is 'direct', and Check D (Platform payment authorization) is required when settlement_channel is 'platform'. Checks A (Entity identity) and B (Account ownership) are always required, as they depend on entity IDs, which are consistently compared across all cases. The policy ensures checks are applied based on up to two attributes, with outcomes determined by the application's profile. The original claim that Check F is always required is invalid, as evidenced by counterexamples where onsite_service is false and reward for Check F was 0.
