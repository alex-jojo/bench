# L1 Skill Library

## PR10-001

The L1 skill identifies applicable checks based on the supplier's attributes. Check C (Direct settlement documents) is applicable when settlement_channel is direct, regardless of data_access. Check E (Data processing terms) is applicable when data_access is personal and supplier_tier is premium. These conditions are derived from historical cases where inspections were performed and rewards indicated applicability. For example, in case T17, with settlement_channel 'direct' and data_access 'personal', check C was applicable (reward 1). In case T14, with settlement_channel 'direct' and data_access 'anonymous', check C was also applicable (reward 1), contradicting the initial condition but aligning with the revised rule. Check E was applicable in cases with data_access 'personal' and supplier_tier 'premium', such as T03, while being inapplicable when data_access was 'anonymous' or 'none'. The skill ensures checks are evaluated based on these conditions, with Check C dependent solely on settlement_channel and Check E on data_access and tier combination, as observed in the training data.

## PR10-002

Check D (Platform payment authorization) is applicable only when the settlement_channel is 'platform'. In the observed data, all applications have 'direct' settlement_channel, making Check D inapplicable across all cases, resulting in a reward of 0 for every inspection. This aligns with the policy that checks depend on at most two attributes, here 'settlement_channel' alone determining applicability. No cases where 'platform' was specified triggered Check D, confirming its conditional dependency on the channel type.

## PR10-003

Check E is applicable if the application includes 'purpose limitation', 'access control', and 'deletion' terms, regardless of settlement_region, data_access, tier, or settlement_channel. The original conditions incorrectly tied applicability to settlement_region and data_access, but counterexamples showed these were invalid. The check applies to all tiers and settlement_channels, with settlement_region being irrelevant. The revised rule prioritizes the presence of required terms in the application, making it always applicable. The original exclusion of 'overseas' settlements was contradicted by multiple rewards where Check E was inspected despite 'overseas' region. Thus, the check is always applicable, and its applicability depends solely on the presence of required terms, not on any of the five attributes.

## PR10-004

Check F (Onsite staff credentials) is applicable only when onsite_service is true, as evidenced by reward 0 in all cases where onsite_service was false. Applicability hinges solely on onsite_service, with no confirmed dependency on supplier_tier. While historical records include premium tiers, no counterexamples exist where onsite_service is true and supplier_tier is standard, leaving uncertainty about tier interaction. Rewards for check F were consistently 0 in non-applicable scenarios, confirming conditional applicability based on onsite_service alone. The cross_feedback reveals conflicting claims about tier dependency, but the core condition remains onsite_service being true.

## PR10-005

Check A (Entity identity) is applicable when the applicant's name matches the credential name, as evidenced by consistent findings in 18 out of 20 cases. The check is always required when material handle A is present, and it depends solely on the comparison between the applicant's name and the credential name. Defective cases (1 out of 20) show a subject_identity_mismatch, but the check remains applicable due to the presence of material A. The policy ensures this check is mandatory for all applications with valid material A, regardless of other attributes like settlement region or data access.

## PR10-006

The L1 skill identifies that Check B (Account ownership) is always applicable across all supplier applications, as evidenced by 18 instances where it was inspected and rewarded. The finding depends on whether the applicant_entity_id matches the account_owner_entity_id: when they match (e.g., 15 cases with 'consistent' findings), the check passes, but when they mismatch (e.g., 3 cases with 'account_owner_mismatch'), it fails. Other attributes like settlement_region, data_access, or supplier_tier do not influence this check's applicability. The check is triggered by the presence of material_handle 'B' and is independent of other attributes, with 15 successful inspections and 3 defective cases where the mismatch was detected but not corrected before submission.

## PR10-007

Check C (Direct settlement documents) is applicable when the settlement_channel is direct and settlement_region is domestic. The finding is 'consistent' if the document's certificate_number is valid, issuer_verified, and valid_on_application_date; otherwise, it is marked as invalid. This check is always required for applications with direct domestic settlements, regardless of data_access or onsite_service, and is verified through document validity on the application date.

## PR10-008

Check D (Platform payment authorization) is applicable when authorized_entity_id matches applicant_entity_id and signature_verified is true. This combination consistently triggers a reward of 1, as observed in cases where these conditions are met. The reward is 0 when either attribute is missing or inconsistent. Applicability is unconditional based on these two attributes, regardless of other factors like settlement_channel or supplier_tier.

## PR10-009

Check E is applicable when data_access is personal. It requires the presence of purpose limitations, access controls, and deletion terms. The check is always applicable when data_access is personal, regardless of supplier_tier, but defects arise if any required terms are missing. The condition is solely based on data_access being personal, as confirmed by consistent rewards (1) in all personal cases and a clear counterexample (reward 0) when data_access is anonymous. Supplier_tier does not affect applicability.

## PR10-010

The L1 skill for supplier application checks focuses on verifying onsite staff credentials (check F) when onsite_service is true, ensuring the applicant's entity ID matches the employer's ID and the credential is valid. Data processing terms (check E) require presence of purpose limitation, access control, and deletion terms, applicable when data_access is not 'none'. Account ownership (check B) mandates matching applicant and account owner entity IDs. Entity identity (check A) compares the applicant's name with the credential. These checks are applied based on observed patterns across 8 cases, with consistent findings when conditions align, and defects triggering request_changes decisions. The skill prioritizes onsite service validation and data term completeness, using historical evidence to guide applicability.
