# L1 Skill Library

## PR07-001

The L1 skill determines the applicability of each check based on the supplier's profile attributes. Check A (Entity identity) is always required as it validates the applicant's name against credentials. Check B (Account ownership) is always required to confirm the account owner's entity ID matches the applicant's. Check C (Direct settlement documents) is always required to verify document details. Check D (Platform payment authorization) is always required to confirm platform payment authorization. Check E (Data processing terms) is required when data_access is not 'none' (i.e., 'anonymous' or 'personal'). Check F (Onsite staff credentials) is required only when onsite_service is true. Each check is evaluated independently, and all applicable checks must be inspected and submitted in a report, with findings and evidence IDs included. Defective findings require 'request_changes', while consistent findings lead to 'approve'.

## PR07-002

The L1 skill determines applicability of checks based on supplier attributes. Check D (Platform payment authorization) is applicable when the settlement_channel is 'platform' and data_access is 'personal'. However, in observed cases, check D was applied in scenarios where settlement_channel was 'direct' (e.g., R02, R03), resulting in a reward of 0, indicating it may not be required in all contexts. Check E (Data processing terms) is applicable when 'purpose_limitation', 'access_control', and 'deletion' are all present. Onsite_service (check F) is applicable when onsite_service is 'true'. Data_access (check A/B) and settlement_region (check C) influence other checks, but their applicability is context-dependent. The policy requires evaluating each check independently based on up to two attributes, with rewards reflecting first valid inspections.

## PR07-003

The L1 skill for this bucket involves determining which checks apply to a supplier application based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Each check is a Boolean function of at most two of these attributes, and applicability is determined by comparing pre-action values across all members. For example, check E (Data processing terms) was inspected in the case, revealing that purpose limitations, access controls, and deletion terms were present (terms_present: [purpose_limitation, access_control, deletion]). However, the reward was 0, indicating the check may not have been required or may have been defective. The skill emphasizes using condition_statistics to compare fields, noting missing values as unknown, and ensuring checks are applied based on the fixed policy, even if defects are found. Final decisions (approve/request_changes) depend on all applicable checks, with submissions requiring exactly one call to finish.

## PR07-004

The L1 skill determines check applicability based on five attributes. Check A (Entity identity) is always applicable. Check B (Account ownership) applies when the account owner's entity ID matches the applicant's. Check C (Direct settlement documents) is applicable when settlement_channel is 'direct'. Check D (Platform payment authorization) applies when settlement_channel is 'platform'. Check E (Data processing terms) applies when data_access is 'none', 'anonymous', or 'personal'. Check F (Onsite staff credentials) is always applicable regardless of onsite_service. Each check is evaluated independently, with findings based on evidence. The skill's conditions align with cross-feedback, though some cases (e.g., Check F) are uncertain due to lack of explicit attribute linkage in the application profile.

## PR07-005

The L1 skill for this bucket determines the applicability of each check based on the supplier's attributes. Check A (Entity identity) is always applicable, as it is consistently checked across all cases. Check B (Account ownership) is applicable when the account owner's entity ID matches the applicant's. Check C (Direct settlement documents) is applicable when the settlement channel is 'direct'. Check D (Platform payment authorization) is applicable when the settlement channel is 'platform'. Check E (Data processing terms) is applicable when data access is 'personal' or 'none' and the terms are present. Check F (Onsite staff credentials) is applicable when onsite service is 'true'. Each check is evaluated based on up to two attributes, following the fixed policy, and results are determined through the provided inspection and submission process.

## PR07-006

The L1 skill involves evaluating each check against the supplier's attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicability. Checks are applied based on combinations of up to two attributes, with findings derived from historical inspections. For example, check B (Account ownership) is always applicable, yielding 'consistent' or 'account_owner_mismatch' findings based on entity ID matches. Other checks (A, C, D, E, F) are evaluated similarly, with results influenced by attribute values like data_access type or onsite_service status. The skill ensures all applicable checks are included in the report, with decisions based on consistent findings across cases.

## PR07-007

The L1 skill determines check applicability based on application attributes. Check C (Direct settlement documents) is applicable only when settlement_channel is 'direct'. Check A (Entity identity) applies when supplier_name matches credential_name. Check B (Account ownership) applies when applicant's entity ID matches the account owner's. Check E (Data processing terms) applies when data_access is 'personal' or 'anonymous' and supplier_tier is 'premium'. Check F (Onsite staff credentials) applies when onsite_service is 'true'. Check D (Platform payment authorization) is not applicable when settlement_channel is 'direct' (as per counterexample T09). These conditions are derived from observed patterns, with Check C's applicability now explicitly tied to 'direct' settlement_channel, resolving the counterexample.

## PR07-008

The L1 skill for this bucket is that checks A and B are always required because the supplier's name matches the credential (A) and the account owner's entity ID matches the applicant's (B). Check D is required only when the settlement_channel is 'platform'. Check E is required when data_access is 'anonymous' or 'personal' (not 'none'). Check F is required when onsite_service is true. Check C is required when settlement_channel is 'direct', not 'platform'. The original claim that D is always required is incorrect, as evidenced by counterexamples where the settlement_channel was 'direct' and D was inapplicable. The revised conditions align with the observed rewards and feedback.

## PR07-009

The check 'E' (Data processing terms) applies when the supplier has data access to personal or anonymous data. The other attributes (settlement_region, settlement_channel, onsite_service, supplier_tier) do not influence the applicability of this check. However, in some cases where data_access is anonymous and onsite_service is true, the check may find a defect, but this is an exception and the check is generally applicable based on data_access.

## PR07-010

The L1 skill for this bucket establishes that check F (Onsite staff credentials) is always required when onsite_service is true, as evidenced by consistent findings across 9 members. Checks depend on at most two attributes: F requires onsite_service and data_access, while E (Data processing terms) is required when data_access is 'personal' or 'anonymous' and supplier_tier is 'premium'. Check D (Platform payment authorization) is always required, with consistent findings in 8/9 cases. Check A (Entity identity) is required in all 9 cases, while B (Account ownership) is required when data_access is 'personal' (4/9 cases). The policy is fixed, with checks applying based on attribute combinations, and rewards confirm successful inspections. Missing values are unknown, but all checks are consistently applied when attributes match the required conditions.
