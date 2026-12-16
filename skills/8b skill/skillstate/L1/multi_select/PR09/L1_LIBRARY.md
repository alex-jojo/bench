# L1 Skill Library

## PR09-001

The L1 skill identifies that check C (Direct settlement documents) applies when settlement_region is overseas and settlement_channel is direct, but fails when valid_on_application_date is false. Check D (Platform payment authorization) depends on settlement_channel being platform and data_access being anonymous. Check E (Data processing terms) requires data_access to be personal and supplier_tier to be standard. Check F (Onsite staff credentials) is triggered by onsite_service being true and data_access being none. Check A (Entity identity) matches when supplier_name and credential_name align. Check B (Account ownership) applies when applicant_entity_id matches employer_entity_id. These conditions are derived from historical rewards and findings across 7 cases, with applicability determined by at most two attributes per check.

## PR09-002

The L1 skill identifies that check D (Platform payment authorization) is applied when the settlement_channel is 'platform' and data_access is 'none', but it is inapplicable (reward 0) in cases where these attributes do not align, such as when data_access is 'anonymous' or 'personal'. Consistent findings (e.g., authorized_entity_id matching applicant_entity_id) lead to approval, while mismatches (e.g., subject_identity_mismatch) trigger request_changes. The check is always inspected regardless of applicability, with reward 0 indicating inapplicability, and findings directly influence the decision without requiring additional checks.

## PR09-003

Check E (Data processing terms) is not applicable when data_access is 'none' or 'anonymous', and when settlement_region is 'overseas' or 'domestic', and when onsite_service is false or true. The inspection of check E consistently resulted in a reward of 0 across all cases, indicating it does not apply under these conditions. The presence of terms_present in findings does not affect applicability, as the check's conditions are tied to specific attribute combinations, which were not met in the observed scenarios.

## PR09-004

The L1 skill identifies that check F ('Onsite staff credentials') is applicable only when onsite_service is true and employer_entity_id matches applicant_entity_id. Across three cases, check F was inspected but rewarded 0, indicating inapplicability. All instances had onsite_service: false, suggesting the check is conditional on onsite_service being true. When applicable, it verifies employer alignment and credential validity, but its execution (with consistent findings) does not guarantee approval, as seen in case R19 where other checks failed.

## PR09-005

Check A (Entity identity) is always applicable and depends on the applicant's name matching the credential name. It is triggered when the applicant's name (from the application) matches the name on the credential. If they match, the finding is 'consistent'; if not, it is 'subject_identity_mismatch'. This check is required in all cases, as evidenced by the consistent reward of 1 across all applicable inspections, regardless of other attributes like data_access, settlement_region, or supplier_tier. The check ensures the applicant's identity aligns with the credential, which is a fundamental requirement for all supplier applications.

## PR09-006

Check B (Account ownership) is always required and applies when the applicant's entity ID matches the account owner's entity ID. If they differ, the finding is defective (account_owner_mismatch), requiring changes. This check is independent of other attributes like settlement region or data access, and is performed in all applications where the applicant and account owner entities are provided.

## PR09-007

The L1 skill identifies that check C (Direct settlement documents) applies when settlement_channel is direct and data_access is anonymous or personal. Validity depends on the 'valid_on_application_date' field: if false, the material is invalid (reward 1 for defective finding); if true, it is consistent (reward 1). Check D (Platform payment authorization) requires settlement_channel as platform and data_access as anonymous. Check E (Data processing terms) mandates presence of purpose limitations, access controls, and deletion terms. Check F (Onsite staff credentials) depends on onsite_service being true and valid credentials. The decision to approve or request_changes hinges on whether any applicable check has a defective finding, with all checks inspected regardless of prior defects. The policy uses fixed conditions based on at most two attributes per check, with no single attribute determining applicability alone.

## PR09-008

Check D (Platform payment authorization) is always applicable when the settlement_channel is 'platform' and settlement_region is 'domestic', which are fixed across all observed applications. Check F (Onsite staff credentials) is required only when onsite_service is true, as evidenced by its inspection in cases with onsite_service = true. Other checks depend on combinations of attributes like data_access and supplier_tier, with applicability determined by the policy's fixed conditions across applications. All checks are inspected in sequence, with the final decision based on the presence of defective findings, such as onsite_qualification_invalid, which triggers a request_changes decision.

## PR09-009

Check E (Data processing terms) is always applicable when the supplier's data_access is set to 'personal', regardless of settlement_region or supplier_tier. Across 7 cases, inspecting check E consistently yielded a reward of 1 with 'consistent' findings, indicating the presence of required terms (purpose_limitation, access_control, deletion). This check is triggered specifically by data_access='personal' and does not depend on other attributes, as evidenced by uniform applicability across domestic/overseas regions and standard/premium tiers.

## PR09-010

The L1 skill for check F (Onsite staff credentials) determines applicability based on the validity of the staff's qualification. When the applicant's entity ID matches the employer's entity ID and the qualification is valid (qualification_valid: true), the finding is 'consistent'. If the qualification is invalid (qualification_valid: false), the finding is 'onsite_qualification_invalid'. This check is applied across all supplier tiers and settlement configurations, with the outcome directly tied to the staff's credential validity. The check is always required, and its result influences the decision to approve or request changes.
