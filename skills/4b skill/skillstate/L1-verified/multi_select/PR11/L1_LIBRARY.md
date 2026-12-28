# L1 Skill Library

## PR11-001

The L1 skill for this bucket indicates that the 'C' check (Direct settlement documents) is consistently applied across all cases, but its reward is 0, suggesting it may not be required in certain contexts. Other checks like 'A' (Entity identity) and 'B' (Account ownership) are also applied, but their applicability depends on attributes such as 'data_access' and 'onsite_service'. The 'C' check's findings are always 'consistent', but the reward of 0 implies it may not align with the policy's required conditions. The 'F' check (Onsite staff credentials) is applied in some cases but flagged as invalid in one, leading to 'request_changes'. Overall, checks are conditionally required based on attributes, but the 'C' check is universally applied despite inconsistent rewards, highlighting potential policy discrepancies.

## PR11-002

The L1 skill determines the applicability of each check based on the supplier's attributes. Check A (Entity identity) is always required as it compares the applicant's name with the credential. Check B (Account ownership) is always required as it verifies the account owner's entity ID. Check C (Direct settlement documents) is required when the settlement_channel is 'direct'. Check D (Platform payment authorization) is required when the settlement_channel is 'platform' and data_access is not 'none'. Check E (Data processing terms) is required when data_access is 'personal' or 'anonymous'. Check F (Onsite staff credentials) is required when onsite_service is 'true'. These checks are independent and evaluated based on the specified attributes, ensuring all relevant conditions are reviewed.

## PR11-003

The 'E' check (Data processing terms) is applied when data_access is 'none' and the terms_present include purpose_limitation, access_control, and deletion. In both cases, the check was found consistent, but the reward was 0, indicating the check was not required per policy. Despite this, the decision was 'approve' as the findings were deemed valid. The check's applicability depends on data_access and the presence of specific terms, but the policy allows approval even with zero reward for non-required checks. The decision to approve is based on consistent findings across both cases, even when the check was not required.

## PR11-004

The 'Onsite staff credentials' check (F) is applicable when the supplier's onsite_service is false and the employer_entity_id matches the applicant's. In cases where these conditions are met, the check confirms consistency, but a reward of 0 indicates that the check may not be required based on the application's attributes. The 'Account ownership' check (B) is applicable when the account owner's entity ID does not match the applicant's, leading to 'request_changes' decisions. The 'Data processing terms' check (E) is consistently applied across cases, confirming 'consistent' findings when purpose limitations, access controls, and deletion terms are present. The 'Platform payment authorization' check (D) is applied when the authorizing entity and signature verification are valid, but in some cases, discrepancies may trigger 'request_changes'.

## PR11-005

The L1 skill for this bucket involves evaluating supplier applications by inspecting checks based on five attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Check A (Entity identity) is always applicable, as it compares applicant and credential names across all cases. Check B (Account ownership) is applied when the supplier tier is premium, as seen in cases where the account owner and applicant entity IDs match. Check C (Direct settlement documents) is triggered when settlement_channel is direct and data_access is anonymous. Check D (Platform payment authorization) applies when settlement_channel is platform and data_access is anonymous. Check E (Data processing terms) is relevant when data_access is personal and supplier_tier is premium. Check F (Onsite staff credentials) is required when onsite_service is true and supplier_tier is standard. Each check is determined by up to two attributes, with findings validated through material evidence and feedback, ensuring compliance with the organization's fixed review policy.

## PR11-006

The 'Account ownership' check (B) was applied to all 20 cases in the bucket, consistently verifying that the applicant's entity ID matched the account owner's entity ID. In 18 cases, the check returned 'consistent' findings, indicating alignment between the applicant and account owner entities. Two cases (R14 and R19) showed 'account_owner_mismatch' due to discrepancies in entity IDs. The check was always applicable, with no missing values, and each inspection consumed one call, reducing remaining calls by 1 per case. The outcome relied on comparing entity IDs, with rewards of 1 for correct matches and 0 for mismatches, though only the first valid inspection of a check determined applicability.

## PR11-007

The L1 skill for this bucket involves evaluating supplier applications based on fixed and variable attributes. Check C (Direct settlement documents) is applicable only when the settlement_channel is 'direct'. Previous claims that it was always applicable were incorrect, as evidenced by counterexamples where settlement_channel was 'platform'. Checks B (Account ownership) and E (Data processing terms) depend on entity ID matches and term presence, respectively. When entity IDs mismatch or terms are missing, decisions require changes. Other checks (A, D, F) are conditionally applicable based on data_access, onsite_service, and supplier_tier. The decision is 'approve' if all checks find 'consistent' results, otherwise 'request_changes' due to defects in B, E, or other checks.

## PR11-008

Check D (Platform payment authorization) is required when settlement_channel is 'platform' and data_access is 'anonymous', as seen in R05 and R10. However, T12 contradicts this, indicating uncertainty. Check A (Entity identity) is universally required but may result in a mismatch if names do not align. Check E (Data processing terms) is required when data_access is 'anonymous' and supplier_tier is 'standard' or 'premium', as in R05 and R10. Supplier_tier alone does not determine Check E's applicability; combinations of data_access and settlement_channel (platform) consistently trigger D. Outcomes depend on material data, not tier, with Check A being the only variable in some cases. The skill's claim for D is partially validated but contradicted by T12, leaving its applicability uncertain.

## PR11-009

The L1 skill correctly identifies Check E as required when data_access is not 'none'. Other checks are conditionally required based on specific attribute combinations: Check A applies when supplier_name and credential_name match; Check B applies when account_owner_entity_id matches applicant_entity_id; Check C applies when settlement_channel is 'direct' and settlement_region is 'domestic'; Check D applies when settlement_channel is 'platform'; Check F applies when onsite_service is true. All checks are evaluated independently, and their applicability is determined solely by these conditions. The cross_feedback case with data_access 'none' confirms E is inapplicable, aligning with the rule. No contradictions exist in the in_bucket examples, and the skill's conditions are consistent with all observed outcomes.

## PR11-010

The L1 skill correctly identifies that check F (Onsite staff credentials) is required only when onsite_service is true, not always as previously claimed. Checks A and B are required when data_access is 'anonymous' or 'personal' (entity verification needed). Check C is required when settlement_channel is 'direct', and check D when it is 'platform'. Check E is required when data_access is 'personal' or 'anonymous' (purpose limitations and access controls). The counterexample where onsite_service was false invalidates the prior claim that F is always required. These conditions align with at most two attributes per check, as per the fixed policy.
