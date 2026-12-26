# L1 Skill Library

## PR08-001

The applicable checks are determined by the supplier's attributes. Check C (Direct settlement documents) applies when settlement_channel is 'direct', not 'platform' (as all inspected cases had 'platform', yielding reward 0). Check D (Platform payment authorization) applies when settlement_channel is 'platform' (all cases used this, with reward 0 but findings consistent). Check E (Data processing terms) applies when data_access is 'anonymous' or 'personal' (observed in cases with these values, with consistent findings). Check B (Account ownership) applies when data_access is 'personal' or 'premium' tier (seen in cases with these attributes, with reward 0 but findings consistent). Check A (Entity identity) applies universally (all cases had consistent findings, though reward 0 in some). Check F (Onsite staff credentials) applies when onsite_service is 'true' (observed in cases with this value, with reward 0 but findings consistent).

## PR08-002

Check applicability depends on specific attribute combinations: Check A applies when applicant's name matches credential's name (always required). Check B applies when account owner's entity ID matches applicant's (always required). Check C applies if settlement_channel is 'direct' and data_access is 'personal'. Check D applies when settlement_channel is 'platform' (contradicting earlier claims). Check E applies if data_access is 'personal' (always required). Check F applies if onsite_service is 'true'. Rewards for checks not triggered (e.g., D) indicate inapplicability, but counterexamples show D applies when settlement_channel is 'platform'. Approval depends on all applicable checks being consistent.

## PR08-003

Check E (Data processing terms) is inapplicable only when data_access is 'none' and supplier_tier is 'standard', as evidenced by reward 0 in case R15. Counterexamples show check E is applicable when data_access is 'personal' or 'anonymous' (regardless of tier) or when supplier_tier is 'premium' (even with data_access 'none'). The policy links check E to data_access and supplier_tier, requiring it unless both attributes meet the specific inapplicable condition. Other combinations (e.g., data_access ≠ 'none' or tier ≠ 'standard') mandate check E, as confirmed by rewards of 1 in cross_feedback.

## PR08-004

Check F (Onsite staff credentials) is not applicable in any of the observed cases, as all inspections returned a reward of 0, indicating the check does not apply under the given conditions. The check was performed in scenarios with varying onsite_service (true/false), data_access (personal/anonymous), and supplier_tier (premium/standard), but no combination triggered applicability. This suggests the check may be conditionally required by attributes not present in the observed data or is never required under the current policy.

## PR08-005

The immediate reward is 1 if the check is applicable according to the derived conditions, otherwise 0. For check A, which is always required, inspecting it should yield reward 1 regardless of other factors. The previous prediction was null due to an oversight in applying the 'always required' condition for check A, which contradicts the expected result of 1. The rule must enforce that checks with unconditional requirements (like check A) receive reward 1 upon valid inspection, even if other checks have defects.

## PR08-006

Check B (Account ownership) is always required, regardless of the application's attributes. It verifies that the applicant's entity ID matches the account owner's entity ID. If they match, the finding is 'consistent'; otherwise, it is 'account_owner_mismatch'.

## PR08-007

Check C (Direct settlement documents) applies when the supplier's settlement channel is direct. It verifies document validity (certificate number, issuer verification, and validity on application date). The check is required for direct settlements, regardless of region, data access, or onsite service. A finding of 'direct_settlement_material_invalid' occurs if the documents are not valid on the application date; otherwise, it is 'consistent'.

## PR08-008

Check D (Platform payment authorization) applies when the settlement_channel is 'platform', regardless of other attributes like settlement_region, data_access, onsite_service, or supplier_tier. The check verifies the authorizing entity matches the applicant and the signature is verified, which is consistently true in all inspected cases with this condition.

## PR08-009

Check E (Data processing terms) is required unless data_access is 'none', as the counterexample shows it can be inapplicable when data_access is 'none'. Checks A, B, C, D, and F are conditionally applied based on settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Check C applies when settlement_channel is 'direct', check D when 'platform', check F when onsite_service is true, check B when applicant_entity_id and account_owner_entity_id mismatch, and check A when applicant name matches credential. The revised rule accounts for the counterexample where data_access 'none' excludes check E, while maintaining other conditional dependencies.

## PR08-010

The applicable conditions for each check are: Check A is always required (applicant name matches credential). Check B applies when data_access is 'personal'. Check C is required for settlement_channel 'direct'. Check D applies when settlement_channel is 'platform'. Check E is required if data_access is 'personal' or 'anonymous'. Check F is required when onsite_service is true and supplier_tier is 'premium'. Counterexamples show that tier affects Check F's applicability, while other checks align with their attributes. The reward for each check depends on whether its conditions are met, with 1 for applicable checks and 0 otherwise.
