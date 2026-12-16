# L1 Skill Library

## PR03-001

The L1 skill for this bucket is that check C (Direct settlement documents) is applicable when the settlement_channel is direct, and the check is performed to verify the document number, issuer verification, and validity on the application date. However, in the observed cases, the reward for check C was consistently 0, indicating it may not apply under the given conditions, possibly due to additional constraints not captured in the data. This suggests that the applicability of check C depends on a combination of attributes, but the exact conditions remain unclear based on the provided records.

## PR03-002

Check D (Platform payment authorization) is not applicable when the settlement_channel is direct and settlement_region is domestic, and when data_access is personal. These conditions are derived from observed cases where inspections of check D resulted in a reward of 0, indicating inapplicability, despite consistent findings. The policy links check D's applicability to at most two attributes, specifically settlement_channel and settlement_region, with direct domestic settlements and personal data access rendering it irrelevant.

## PR03-003

Check E (Data processing terms) is not applicable when data_access is 'none', as observed in both cases (R13 and R17) where data_access was set to 'none' despite varying settlement_region and onsite_service values. The reward for check E was 0 in both instances, indicating it was inspected but not applicable. This suggests the check's applicability depends on data_access being 'personal' or 'anonymous', not 'none', and is independent of other attributes like settlement_region or onsite_service. The policy requires checking purpose limitations, access controls, and deletion terms only when data_access is not restricted to 'none'.

## PR03-004

Check F (Onsite staff credentials) is applicable only when onsite_service is true. In all observed cases, onsite_service was false, leading to a reward of 0 for check F. The check involves verifying the staff member's employer and credential validity, but it is not required for applications with offsite services. Other checks like E (Data processing terms) depend on data_access attributes, with rewards varying based on the presence of required terms. The policy requires evaluating each check independently based on up to two attributes, with applicability determined by the combination of these attributes across historical records.

## PR03-005

Check A (Entity identity) is always applicable when the applicant's name matches the credential name, as evidenced by consistent findings across all 20 cases. The applicant_name and credential_name are always 'S1', ensuring a 'consistent' result, leading to a reward of 1 in every inspection. This pattern holds regardless of other attributes like settlement_region or supplier_tier, indicating that check A depends solely on the alignment between the applicant's name and the credential name.

## PR03-006

The L1 skill identifies that check B (Account ownership) is consistently applied across all 20 applications, with 15 cases showing 'consistent' findings (applicant_entity_id matches account_owner_entity_id) and 5 cases reporting 'account_owner_mismatch' (U1 vs U2). This check is always required, as evidenced by the 1 reward in all cases. The policy links check B's outcome to the decision: 'approve' if consistent, 'request_changes' if mismatched. Other checks (A, C, D, E, F) vary in applicability based on attributes like data_access (anonymous/none/personal), onsite_service (true/false), settlement_channel (direct/platform), and supplier_tier (premium/standard). For example, data_access 'none' appears 6 times, while 'personal' occurs 7 times. Missing values are treated as unknown, and all checks are inspected independently within the 12-call budget.

## PR03-007

Check C (Direct settlement documents) is applicable when the settlement_channel is 'direct', as evidenced by all five cases where it was inspected and rewarded. This applies regardless of data_access, onsite_service, or supplier_tier, as these attributes varied across cases but did not affect applicability. The consistent requirement for 'direct' settlement_channel aligns with the check's purpose of verifying direct payment documentation.

## PR03-008

Check D (Platform payment authorization) is consistently applicable when the settlement_channel is 'platform' (always true in the dataset) and the authorized_entity_id matches the applicant_entity_id, with signature_verified as true. This combination of conditions (settlement_channel: platform, authorized_entity_id match, and signature verification) ensures a 'consistent' finding and reward of 1 across all cases. The check is always required for applications with platform settlements, regardless of data_access or supplier_tier, as evidenced by its universal applicability in the dataset.

## PR03-009

The L1 skill for check E (Data processing terms) is applicable when the supplier's data access is either 'anonymous' or 'personal'. The check evaluates the presence of 'purpose limitation', 'access control', and 'deletion' terms in the application. When all three terms are present, the finding is 'consistent'; if any term is missing, the finding is 'data_terms_missing'. This check is consistently applied across all supplier tiers (standard or premium) and settlement regions (domestic or overseas), regardless of onsite service requirements. The applicability of check E depends solely on the data access type, ensuring compliance with data processing policies regardless of other attributes.

## PR03-010

Check F (Onsite staff credentials) is always applicable when onsite_service is true, as observed across all 10 cases. The finding is 'consistent' if the staff's employer matches the applicant's entity ID and their qualification is valid; otherwise, it is 'onsite_qualification_invalid'. This check depends on the 'employer_entity_id' and 'qualification_valid' facts from the material, which are verified against the applicant's entity ID. The reward of 1 for all inspections confirms its applicability when onsite_service is true, regardless of data_access or settlement_region values.
