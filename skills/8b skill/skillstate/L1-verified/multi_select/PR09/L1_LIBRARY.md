# L1 Skill Library

## PR09-001

The L1 skill identifies that Check C applies when settlement_channel is direct and valid_on_application_date is true, regardless of settlement_region, but fails if valid_on_application_date is false. Check D depends on settlement_channel being platform and data_access being anonymous. Check E requires data_access to be personal and supplier_tier to be standard. Check F is triggered by onsite_service being true and data_access being none. Check A matches when supplier_name and credential_name align. Check B applies when applicant_entity_id matches employer_entity_id. These conditions are derived from historical rewards and findings across 7 cases, with applicability determined by at most two attributes per check. However, counterexamples show inconsistencies, particularly for Check C, where domestic settlement_region led to unexpected applicability, suggesting potential gaps in the derived conditions. The skill's conditions are validated against 3 counterexamples and 4 consistent cases, with uncertain applicability for scenarios involving settlement_region and valid_on_application_date interactions.

## PR09-002

The L1 skill identifies that check D (Platform payment authorization) is applied when the settlement_channel is 'platform' and data_access is 'none', but it is inapplicable (reward 0) in cases where these attributes do not align, such as when data_access is 'anonymous' or 'personal'. Consistent findings (e.g., authorized_entity_id matching applicant_entity_id) lead to approval, while mismatches (e.g., subject_identity_mismatch) trigger request_changes. The check is always inspected regardless of applicability, with reward 0 indicating inapplicability, and findings directly influence the decision without requiring additional checks.

## PR09-003

Check E (Data processing terms) is applicable only when data_access is 'personal', and the combination of settlement_region and onsite_service meets specific criteria. The original claim that Check E is inapplicable under certain conditions was contradicted by counterexamples where data_access was 'personal' and the check was rewarded 1. The correct condition appears to hinge on data_access being 'personal', with settlement_region and onsite_service playing a secondary role. However, the exact interplay between these attributes remains uncertain due to conflicting evidence, leaving some scenarios unobserved.

## PR09-004

The L1 skill identifies that check F ('Onsite staff credentials') is applicable only when onsite_service is true. Across historical records, check F was rewarded 0 when onsite_service was false, confirming inapplicability. When onsite_service was true, check F was sometimes rewarded 1 (applicable) and sometimes 0 (inapplicable), indicating uncertainty. This suggests the check's applicability depends solely on onsite_service being true, not on employer_entity_id alignment. While employer_entity_id matching may be part of the verification process, it is not a condition for applicability. The skill's original claim that employer_entity_id matching was required for applicability is contradicted by counterexamples where check F was applied without this data. Thus, the correct condition is that check F is applicable if and only if onsite_service is true, with employer_entity_id verification occurring within the check's execution but not affecting applicability.

## PR09-005

Check A (Entity identity) is always applicable and depends on the applicant's name matching the credential name. It is triggered when the applicant's name (from the application) matches the name on the credential. If they match, the finding is 'consistent'; if not, it is 'subject_identity_mismatch'. This check is required in all cases, as evidenced by the consistent reward of 1 across all applicable inspections, regardless of other attributes like data_access, settlement_region, or supplier_tier. The check ensures the applicant's identity aligns with the credential, which is a fundamental requirement for all supplier applications.

## PR09-006

Check B (Account ownership) is always required and applies when the applicant's entity ID matches the account owner's entity ID. If they differ, the finding is defective (account_owner_mismatch), requiring changes. This check is independent of other attributes like settlement region or data access, and is performed in all applications where the applicant and account owner entities are provided.

## PR09-007

Check C (Direct settlement documents) applies when settlement_channel is direct and data_access is personal. Validity depends on 'valid_on_application_date': false indicates defective (reward 1), true is consistent (reward 1). Check D (Platform payment authorization) requires settlement_channel as platform and data_access as personal. Check E (Data processing terms) mandates presence of purpose limitations, access controls, and deletion terms. Check F (Onsite staff credentials) depends on onsite_service being true and valid credentials. The decision hinges on defective findings in applicable checks. Policy uses fixed conditions based on at most two attributes per check, with no single attribute determining applicability alone. The initial skill's claim for check C (data_access anonymous/personal) is contradicted by counterexamples where reward=0 despite meeting those conditions, necessitating revision to data_access personal only. For check D, the initial claim (data_access anonymous) is also contradicted by T18, suggesting data_access personal might be required. Uncertainty remains for other checks due to limited examples. The revised skill aligns with observed rewards while avoiding unsupported claims.

## PR09-008

Check D (Platform payment authorization) is always applicable when the settlement_channel is 'platform' and settlement_region is 'domestic', which are fixed across all observed applications. Check F (Onsite staff credentials) is required only when onsite_service is true, as evidenced by its inspection in cases with onsite_service = true. Other checks depend on combinations of attributes like data_access and supplier_tier, with applicability determined by the policy's fixed conditions across applications. All checks are inspected in sequence, with the final decision based on the presence of defective findings, such as onsite_qualification_invalid, which triggers a request_changes decision.

## PR09-009

Check E (Data processing terms) is always applicable when the supplier's data_access is set to 'personal', regardless of settlement_region, settlement_channel, onsite_service, or supplier_tier. Across 7 cases, inspecting check E consistently yielded a reward of 1 with 'consistent' findings, indicating the presence of required terms (purpose_limitation, access_control, deletion). This check is triggered specifically by data_access='personal' and does not depend on other attributes, as evidenced by uniform applicability across domestic/overseas regions and standard/premium tiers. The reward remains 1 for data_access='personal' and 0 for data_access='none', with no explicit rule defined for data_access='anonymous' due to lack of testing.

## PR09-010

Check F (Onsite staff credentials) is applicable only when onsite_service is true. When applicable, it verifies the staff's qualification validity (qualification_valid: true yields 'consistent', false yields 'onsite_qualification_invalid'). This check is required solely based on onsite_service being true, not tied to supplier tier or settlement configuration. The original skill's claim of universal applicability was incorrect, as counterexamples with onsite_service=false showed reward 0, indicating inapplicability. The condition remains uncertain for cases where onsite_service is true but qualification validity data is missing, leading to 'unknown' status in some instances.
