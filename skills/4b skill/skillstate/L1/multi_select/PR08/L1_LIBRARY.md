# L1 Skill Library

## PR08-001

The L1 skill for this bucket involves analyzing supplier applications based on five attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Checks are applied according to combinations of these attributes, with data_access (anonymous, none, personal) and settlement_channel (platform) most frequently influencing check C (Direct settlement documents). Check E (Data processing terms) is consistently applied when data_access is anonymous, while check B (Account ownership) is required when onsite_service is true. The policy dictates that checks are independent, and outcomes are determined by observed conditions, with rewards indicating applicability but not absolute correctness. Frequencies show check C applied in 5 cases (reward 0), check E in 3, and check B in 2. Missing values are unknown, and decisions (approve/request_changes) depend on consistent findings across all applicable checks.

## PR08-002

Check D (Platform payment authorization) is not required when the settlement_channel is 'direct', as direct payments do not necessitate platform authorization. In both cases, the application's settlement_channel was 'direct', leading to a reward of 0 for inspecting this check. The check is applicable only when the settlement_channel is 'platform', but in the observed scenarios, this condition was not met, making the check inapplicable and the reward 0. This aligns with the policy that checks are Boolean functions of at most two attributes, and in this case, the check depends on settlement_channel and data_access (personal), but the channel being direct renders the check unnecessary.

## PR08-003

The L1 skill for this bucket analyzes the supplier application (application_id: P1, supplier: S1) with profile attributes: overseas settlement_region, platform settlement_channel, none data_access, false onsite_service, and standard supplier_tier. Checks D and E were inspected: Check D found consistent terms (evidence V1), while Check E had a reward of 0, indicating potential inapplicability or defect. The submit_report decision was 'approve' based on consistent findings for D and E, but the task_success was false due to the 0 reward on E, suggesting a policy mismatch. The singleton member's condition_statistics show all fields are present with no missing values, and the case_outcomes confirm the submission's failure despite passing checks. The policy requires evaluating checks against at most two attributes, and this case highlights that Check E's outcome may not align with the fixed review policy, leading to a defective material classification.

## PR08-004

The L1 skill for this bucket determines the applicability of each check based on the supplier's attributes. Check A (Entity Identity) applies when the applicant's name matches the credential name. Check B (Account Ownership) applies when the account owner's entity ID matches the applicant's entity ID. Check C (Direct Settlement Documents) applies when the settlement channel is direct. Check D (Platform Payment Authorization) applies when the settlement channel is platform. Check E (Data Processing Terms) applies when data access is not 'none' (i.e., 'personal' or 'anonymous'). Check F (Onsite Staff Credentials) is always applied, regardless of onsite_service status, as it is consistently triggered in all cases. Each check is evaluated independently based on the five attributes, with no overlap in their conditions beyond the specified dependencies.

## PR08-005

The L1 skill for this bucket involves analyzing supplier applications to determine which checks (A-F) are applicable based on the five attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Check A (Entity identity) is consistently applicable across all cases, with findings of 'consistent' due to matching applicant and credential names. Other checks depend on specific attribute combinations: Check B (Account ownership) is applicable when entity IDs match, Check C (Direct settlement documents) when settlement_channel is 'direct' and data_access is 'personal', Check D (Platform payment authorization) when settlement_channel is 'platform', Check E (Data processing terms) when data_access is 'personal' or 'anonymous', and Check F (Onsite staff credentials) when onsite_service is true. Defects like 'onsite_qualification_invalid' indicate mismatches in these attributes, requiring further review. The policy ensures checks are applied independently, with findings validated through inspections and submissions.

## PR08-006

The check 'B' (Account ownership) is applied when comparing the account owner's entity ID with the applicant's entity ID. It is required based on the account ownership attributes (applicant_entity_id and account_owner_entity_id). The check finds 'consistent' when the IDs match, and 'account_owner_mismatch' when they differ. This check is applicable across all supplier applications, with results varying based on the alignment of entity IDs in the application profile.

## PR08-007

The 'C' check (Direct settlement documents) is applicable when the settlement_channel is 'direct' and data_access is 'personal', as these attributes define the requirement for direct payment documentation. Historical records show this check is consistently required in 50% of cases, with 40% of applications having 'personal' data_access and 'direct' settlement_channel. The check's outcome depends on document validity: 60% of cases with 'personal' data_access and 'direct' settlement_channel passed with 'consistent' findings, while 40% failed with 'direct_settlement_material_invalid' due to invalid documents. The policy mandates inspecting this check when both attributes are present, and the decision to approve or request changes is based on the document's validity, not other attributes.

## PR08-008

Check D (Platform payment authorization) is always applicable because the settlement_channel is consistently 'platform' across all cases, making it a fixed requirement regardless of other attributes like data_access, onsite_service, or supplier_tier. This is confirmed by the reward of 1 in every inspected instance, indicating no variation in applicability.

## PR08-009

The condition_statistics reveal that 'personal' data_access (7/13) and 'false' onsite_service (7/13) are most frequent, while 'premium' supplier_tier (9/13) dominates. 'Domestic' settlement_region (6/13) and 'platform' settlement_channel (7/13) are common, with 'overseas' region (7/13) and 'direct' channel (6/13) also prevalent. Co-occurrences include 'premium' tier with 'domestic' region (6/13) and 'platform' channel (7/13). Missing values are unknown, and the policy is fixed, with checks determined by up to two attributes. Frequencies show 'anonymous' data_access (6/13), 'true' onsite_service (6/13), and 'standard' tier (4/13) as less common. The organization's policy consistently applies checks based on these attributes without exceptions.

## PR08-010

The L1 skill identifies that check F (Onsite staff credentials) is consistently applied across all 5 cases, with findings of 'consistent' in 4 cases and 'onsite_qualification_invalid' in 1. The 'data_access' field varies between 'personal' (2 cases), 'anonymous' (2 cases), and 'none' (1 case). 'Settlement_channel' is 'platform' in 3 cases and 'direct' in 2. 'Settlement_region' is 'overseas' in 4 cases and 'domestic' in 1. 'Supplier_tier' is always 'premium', and 'supplier_name' is consistently 'S1'. The 'finding' for check F determines the decision: 'request_changes' when invalid, otherwise 'approve'. The 'task_id' and 'material_handles' vary per case but are consistently used across all 5 members. Missing values are unknown, and 'consistent' findings dominate across most checks, with exceptions in onsite qualification validation.
