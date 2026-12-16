# L1 Skill Library

## PR10-001

The L1 skill identifies applicable checks based on the supplier's attributes. Check C (Direct settlement documents) is applicable when settlement_channel is direct and data_access is personal. Check E (Data processing terms) is applicable when data_access is personal and supplier_tier is premium. These conditions are derived from historical cases where inspections were performed and rewards indicated applicability. For example, in case R02, with settlement_channel 'direct', data_access 'personal', and supplier_tier 'premium', checks C and E were applicable. In case R16, with settlement_channel 'platform', data_access 'anonymous', and supplier_tier 'standard', checks C and E were inapplicable, resulting in reward 0. The skill ensures checks are evaluated based on these two-attribute combinations, as observed in the training data.

## PR10-002

Check D (Platform payment authorization) is applicable only when the settlement_channel is 'platform'. In the observed data, all applications have 'direct' settlement_channel, making Check D inapplicable across all cases, resulting in a reward of 0 for every inspection. This aligns with the policy that checks depend on at most two attributes, here 'settlement_channel' alone determining applicability. No cases where 'platform' was specified triggered Check D, confirming its conditional dependency on the channel type.

## PR10-003

Check E (Data processing terms) is applicable when data_access is 'anonymous' and settlement_region is 'domestic'. In cases where data_access is 'none' and settlement_region is 'domestic', check E is also required. The check evaluates the presence of 'purpose_limitation', 'access_control', and 'deletion' terms. If all three are present, the finding is 'consistent'; otherwise, 'data_terms_missing' is recorded. This applies to applications with 'premium' or 'standard' tiers, and when settlement_channel is 'direct' or 'platform'. The check is not applicable for overseas settlements or when data_access is 'none' with non-domestic regions.

## PR10-004

The L1 skill identifies that check F (Onsite staff credentials) is applicable only when onsite_service is true, as evidenced by cases where onsite_service was false resulting in reward 0. Check F is consistently inspected across applications with varying data_access and settlement_channel, but its applicability hinges on onsite_service. Other checks like E (Data processing terms) require presence of purpose limitations, access controls, and deletion terms, observed in cases with personal data_access. The policy dictates that each check depends on at most two attributes, with check F's applicability tied to onsite_service and supplier_tier (premium in some cases). Rewards for check F were 0 in non-applicable scenarios, highlighting conditional applicability based on the supplier's profile.

## PR10-005

Check A (Entity identity) is applicable when the applicant's name matches the credential name, as evidenced by consistent findings in 18 out of 20 cases. The check is always required when material handle A is present, and it depends solely on the comparison between the applicant's name and the credential name. Defective cases (1 out of 20) show a subject_identity_mismatch, but the check remains applicable due to the presence of material A. The policy ensures this check is mandatory for all applications with valid material A, regardless of other attributes like settlement region or data access.

## PR10-006

The L1 skill identifies that Check B (Account ownership) is always applicable across all supplier applications, as evidenced by 18 instances where it was inspected and rewarded. The finding depends on whether the applicant_entity_id matches the account_owner_entity_id: when they match (e.g., 15 cases with 'consistent' findings), the check passes, but when they mismatch (e.g., 3 cases with 'account_owner_mismatch'), it fails. Other attributes like settlement_region, data_access, or supplier_tier do not influence this check's applicability. The check is triggered by the presence of material_handle 'B' and is independent of other attributes, with 15 successful inspections and 3 defective cases where the mismatch was detected but not corrected before submission.

## PR10-007

Check C (Direct settlement documents) is applicable when the settlement_channel is direct and settlement_region is domestic. The finding is 'consistent' if the document's certificate_number is valid, issuer_verified, and valid_on_application_date; otherwise, it is marked as invalid. This check is always required for applications with direct domestic settlements, regardless of data_access or onsite_service, and is verified through document validity on the application date.

## PR10-008

Check D (Platform payment authorization) is always applicable when the authorized_entity_id matches the applicant_entity_id and signature_verified is true, as observed in cases R15, R16, and R17. This combination of attributes (authorized_entity_id and signature_verified) consistently triggers a reward of 1, indicating the check is required regardless of other factors like data_access or supplier_tier. The finding is marked as 'consistent' across all instances, leading to approval in two cases and a request for changes in one, but the applicability of check D remains unconditional based on these two attributes.

## PR10-009

Check E (Data processing terms) is applicable when data_access is personal, and it requires the presence of purpose limitations, access controls, and deletion terms. The check is always applicable due to the consistent data_access value across all cases, but defects arise if any required terms are missing, leading to a request for changes. The check depends on data_access (personal) and supplier_tier (premium/standard), with findings indicating consistency or missing terms based on the presence of required clauses.

## PR10-010

The L1 skill for supplier application checks focuses on verifying onsite staff credentials (check F) when onsite_service is true, ensuring the applicant's entity ID matches the employer's ID and the credential is valid. Data processing terms (check E) require presence of purpose limitation, access control, and deletion terms, applicable when data_access is not 'none'. Account ownership (check B) mandates matching applicant and account owner entity IDs. Entity identity (check A) compares the applicant's name with the credential. These checks are applied based on observed patterns across 8 cases, with consistent findings when conditions align, and defects triggering request_changes decisions. The skill prioritizes onsite service validation and data term completeness, using historical evidence to guide applicability.
