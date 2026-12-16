# L1 Skill Library

## PR06-001

The L1 skill identifies applicable checks based on supplier attributes. Check C (Direct settlement documents) applies when settlement_channel is 'platform' and settlement_region is 'overseas', as seen in R02 and R03, but was marked inapplicable (reward 0) in R02, indicating potential inconsistency. Check E (Data processing terms) requires 'purpose_limitation', 'access_control', and 'deletion' terms, present in all cases, and is applicable when data_access is 'anonymous' or 'none'. Check F (Onsite staff credentials) applies only when onsite_service is true. Check D (Platform payment authorization) is always applicable due to the platform settlement_channel. Checks A and B (Entity and Account ownership) are always applicable. The policy uses at most two attributes per check, with rewards reflecting applicability, though some inspections occurred despite inapplicability (e.g., check C in R02).

## PR06-002

The L1 skill identifies that check D (Platform payment authorization) is inapplicable when the settlement_channel is 'direct', as observed in all four cases where it was inspected. Since the settlement_channel is consistently 'direct' across all applications, check D does not apply, resulting in a reward of 0 for each inspection. This aligns with the policy that checks depend on at most two attributes, and here, the 'direct' channel excludes platform-related authorization requirements. Other checks like E (Data processing terms) and A (Entity identity) are applicable based on varying attributes like data_access and onsite_service, but check D's inapplicability is determined solely by the settlement_channel attribute.

## PR06-003

Check E (Data processing terms) is applicable when data_access is 'personal' or supplier_tier is 'premium'. In the observed cases, it was inspected but marked as inapplicable (reward 0) when data_access was 'none' or 'anonymous', suggesting the check is not required under those conditions. The finding was consistently 'consistent' across inspections, indicating the check's criteria were met but not mandated by the policy in these instances.

## PR06-004

The L1 skill for check F (Onsite staff credentials) is applicable when the supplier's onsite_service is true and data_access is personal, or when settlement_region is overseas and settlement_channel is direct. The check is always performed, but findings are marked as defective if the qualification_valid flag is false, leading to a reward of 0 for inapplicable cases. The decision to approve or request changes depends on the consistency of the staff's employer and credential validity, with onsite_service and data_access being the primary attributes influencing applicability.

## PR06-005

The L1 skill identifies applicable checks for supplier applications based on predefined attribute combinations. Check A (Entity identity) consistently applies when the applicant's name matches the credential name, with 19/19 cases showing consistency. Check B (Account ownership) applies when the applicant's entity ID matches the account owner's, but mismatches occur in 1/19 cases. Check C (Direct settlement documents) is required for direct settlement channels (11/19 cases) and validates document validity. Check D (Platform payment authorization) applies to platform settlements (8/19 cases) and verifies signature authenticity. Check E (Data processing terms) is always applicable, requiring presence of purpose limitation, access control, and deletion terms across all data access types. Check F (Onsite staff credentials) applies when onsite_service is true (9/19 cases) and validates staff qualifications. The policy uses fixed rules where each check depends on up to two attributes, with 12/19 applications requiring premium-tier checks and 7/19 requiring standard-tier checks.

## PR06-006

The 'Account ownership' check (B) is applicable in all cases and is determined by comparing the applicant's entity ID with the account owner's entity ID. When both IDs match (e.g., U1), the finding is 'consistent' and rewarded (reward=1). When they differ (e.g., U1 vs U2), the finding is 'account_owner_mismatch' and still rewarded, but this defect may trigger 'request_changes'. The check is always applicable, with no missing values, and its outcome depends solely on the entity ID match, independent of other attributes like data access or service type. The reward is consistently 1 for valid inspections, reflecting its universal applicability across 19 cases.

## PR06-007

The L1 skill for check C (Direct settlement documents) is triggered when the settlement_channel is set to 'direct'. Across all historical cases, whenever the settlement_channel was 'direct', check C was inspected and consistently found to be 'consistent' with the provided evidence (evidence_id V1-V4), earning a reward of 1. This indicates that check C is always applicable when the payment method is direct, regardless of other attributes like settlement_region, data_access, or supplier_tier. The consistent 'consistent' finding suggests the documents (certificate_number, issuer_verified, valid_on_application_date) meet the required criteria for direct settlements.

## PR06-008

The L1 skill for the Platform payment authorization check (D) is applicable when the supplier's settlement_channel is 'platform' and data_access is either 'none' or 'anonymous'. The check verifies that the applicant_entity_id matches the authorized_entity_id and the signature is verified. This pattern is consistently observed across all cases where the check was rewarded, indicating that these two attributes determine applicability, with no dependency on settlement_region, onsite_service, or supplier_tier.

## PR06-009

Check E (Data processing terms) is always applicable when data_access is set to 'personal', which is consistently the case across all applications. This check verifies the presence of purpose limitations, access controls, and deletion terms, and it is required regardless of other attributes like settlement_region, settlement_channel, or supplier_tier. All inspected instances of check E returned 'consistent' findings, indicating no defects in the data processing terms across the reviewed applications.

## PR06-010

The L1 skill for check F (Onsite staff credentials) determines applicability based on the supplier's onsite_service and supplier_tier attributes. It is required when onsite_service is true and supplier_tier is premium. The finding evaluates the validity of the staff's qualification (qualification_valid). In cases where qualification_valid is false, the finding is 'onsite_qualification_invalid', otherwise 'consistent'. This check is consistently applied across all premium-tier applications requiring onsite service, with outcomes dependent on credential validity rather than other attributes like settlement_region or data_access.
