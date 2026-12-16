# L1 Skill Library

## PR04-001

The L1 skill for this bucket determines which checks apply based on the supplier's attributes. Check A (Entity identity) is always applicable. Check B (Account ownership) applies when the supplier tier is standard or premium. Check C (Direct settlement documents) is required if the settlement channel is direct. Check D (Platform payment authorization) applies when the settlement channel is platform. Check E (Data processing terms) is applicable if data access is not 'none'. Check F (Onsite staff credentials) is required when onsite service is true. These conditions ensure checks are triggered by at most two attributes, aligning with the fixed policy across all applications.

## PR04-002

The L1 skill identifies applicable checks based on supplier attributes. Check D (Platform payment authorization) applies when settlement_channel is platform and data_access is anonymous, but in all observed cases, it was marked as inapplicable (reward 0), suggesting a policy inconsistency. Check E (Data processing terms) requires data_access=anonymous and supplier_tier=premium, applying in R20 but failing due to missing terms. Check B (Account ownership) is always applicable when applicant_entity_id matches account_owner_entity_id. Check A (Entity identity) applies when applicant_name matches credential_name. Check C (Direct settlement documents) applies when settlement_channel=direct and documents are valid. Check F (Onsite staff credentials) applies when onsite_service=true and credentials are valid. The policy requires inspecting all checks regardless of applicability, with rewards indicating applicability status.

## PR04-003

The L1 skill identifies that check E (Data processing terms) is inapplicable when data_access is 'none', leading to a reward of 0. This is evidenced by the application's profile attribute 'data_access': 'none', which triggers the policy condition that excludes check E from applicability. Despite this, the report includes check B (Account ownership) with a consistent finding, and the decision to approve is made, indicating that other checks meet the required conditions. The reward for check E's inspection (0) reflects its inapplicability, while the final approval decision depends on the successful completion of applicable checks like B.

## PR04-004

The L1 skill identifies that check F (Onsite staff credentials) is always inspected but not applicable when onsite_service is false, as evidenced by consistent reward 0 across all cases. Check E (Data processing terms) applies when data_access is anonymous or personal, requiring presence of 'purpose_limitation' and 'access_control' in terms_present. Check A (Entity identity) is applicable when applicant_name matches credential_name, and check B (Account ownership) depends on entity_id alignment. Check C (Direct settlement documents) and D (Platform payment authorization) are conditionally applicable based on settlement_channel (direct/platform) and authorizing entity verification. The policy links applicability to at most two attributes, with reward 0 indicating inapplicability or defects, while reward 1 confirms applicability.

## PR04-005

Check A (Entity identity) is always applicable when the applicant's name matches the credential name, as observed in all 19 cases. The condition_statistics show that applicant_name and credential_name were consistently 'S1' across all applications, leading to a 'consistent' finding. This pattern indicates that Check A is triggered by the exact match between the applicant's name and the credential, regardless of other attributes like data_access or settlement_region. No variations in this condition were observed, ensuring consistent applicability.

## PR04-006

Check B (Account ownership) is always applicable for all supplier applications. The finding is 'consistent' when the applicant's entity ID matches the account owner's entity ID, and 'account_owner_mismatch' otherwise. This check is triggered regardless of the supplier tier, settlement region, or other attributes, as evidenced by consistent reward assignments across all cases where the applicant and account owner IDs align or differ.

## PR04-007

Check C (Direct settlement documents) applies when the supplier's settlement_region is overseas and settlement_channel is direct, regardless of data_access. Across all applicable cases, the check was consistently valid (finding: consistent) with evidence of valid certificate numbers, issuer verification, and application date validity. Data_access (personal, anonymous, or none) does not influence applicability, as the check was applied in scenarios with varying data_access levels but uniform overseas direct settlement settings.

## PR04-008

The L1 skill identifies that check D (Platform payment authorization) is always required, as it consistently receives a reward of 1 across all cases. Other checks depend on specific attributes: check B (Account ownership) is required when the account_owner_entity_id mismatches the applicant's entity ID, check E (Data processing terms) requires the presence of purpose limitations, access controls, and deletion terms, and check F (Onsite staff credentials) is needed when onsite_service is true. The decision to approve or request changes hinges on these checks' findings, with check D's consistent applicability ensuring it is always inspected first.

## PR04-009

The L1 skill identifies that check E (Data processing terms) is always applicable for all supplier applications, regardless of attributes. The finding is 'consistent' if all three terms (purpose limitation, access control, deletion) are present, otherwise 'data_terms_missing'. The check applies universally, with the outcome dependent on the completeness of the specified terms in the application materials.

## PR04-010

The L1 skill identifies that check F (Onsite staff credentials) is always required when the supplier's onsite_service is true. If the inspection finds 'onsite_qualification_invalid', the decision is 'request_changes'; otherwise, 'approve'. This applies across all cases where onsite_service is true, regardless of data_access or settlement_channel. The check's applicability is confirmed by a reward of 1 in 7/7 instances, with findings directly determining the final decision. Other checks (e.g., E, B) are conditionally applied based on distinct attributes but do not override this rule for check F.
