# L1 Skill Library

## PR06-001

The L1 skill identifies applicable checks based on supplier attributes. Check C (Direct settlement documents) applies when settlement_channel is 'platform' and settlement_region is 'overseas', as seen in R02 and R03, but was marked inapplicable (reward 0) in R02, indicating potential inconsistency. Check E (Data processing terms) requires 'purpose_limitation', 'access_control', and 'deletion' terms, present in all cases, and is applicable when data_access is 'anonymous' or 'none'. Check F (Onsite staff credentials) applies only when onsite_service is true. Check D (Platform payment authorization) is always applicable due to the platform settlement_channel. Checks A and B (Entity and Account ownership) are always applicable. The policy uses at most two attributes per check, with rewards reflecting applicability, though some inspections occurred despite inapplicability (e.g., check C in R02).

## PR06-002

Check D (Platform payment authorization) is applicable when the settlement_channel is 'platform' and inapplicable when it is 'direct', as evidenced by four consistent cases with reward 0 for 'direct' and one counterexample with reward 1 for 'platform'. This aligns with the policy that checks depend on at most two attributes, here solely the 'settlement_channel' value. Other values of settlement_channel remain uncertain as the rule does not address them. Rewards are 0 for 'direct' and 1 for 'platform' based on observed patterns, with no other attributes influencing applicability.

## PR06-003

Check E (Data processing terms) is applicable when data_access is 'personal', regardless of the supplier_tier. The original claim that 'premium' tier was a condition was incorrect, as counterexamples show applicability when data_access is 'personal' even with 'standard' tier. The reward of 1 in cases with 'personal' data_access confirms applicability, while 'none' or 'anonymous' data_access consistently resulted in reward 0, aligning with the policy's exclusion of these cases. The 'premium' tier condition was an unsupported hypothesis and should be discarded.

## PR06-004

The L1 skill for check F (Onsite staff credentials) is applicable when the supplier's onsite_service is true or when settlement_region is overseas and settlement_channel is direct. The check is always performed, but findings are marked defective if the qualification_valid flag is false. The reward is 1 for applicable cases (meeting the condition) and 0 otherwise. The decision to approve or request changes depends on the staff's employer and credential validity, with onsite_service and settlement_region/settlement_channel being the primary attributes influencing applicability. The original condition involving data_access was incorrect based on counterexamples where data_access was none or anonymous but the check was still applicable.

## PR06-005

The L1 skill's reward prediction for Check A (Entity identity) hinges on the applicant's name matching the credential. Historical data shows 19/19 consistent cases where this condition yields reward 1. However, errors like R02/step/1 (predicted 0, expected 1) and R10/step/2 (predicted 0, expected 1) indicate the model fails to recognize valid matches. The policy requires Check A to apply when names align, regardless of other attributes. Since the current action involves inspecting Check A without conflicting evidence, the immediate reward should be 1 if the name matches. The model's prior failures suggest it may incorrectly default to 0, but the correct rule dictates 1 for consistent matches. Thus, the immediate reward is 1.

## PR06-006

The 'Account ownership' check (B) is applicable in all cases and is determined by comparing the applicant's entity ID with the account owner's entity ID. When both IDs match (e.g., U1), the finding is 'consistent' and rewarded (reward=1). When they differ (e.g., U1 vs U2), the finding is 'account_owner_mismatch' and still rewarded, but this defect may trigger 'request_changes'. The check is always applicable, with no missing values, and its outcome depends solely on the entity ID match, independent of other attributes like data access or service type. The reward is consistently 1 for valid inspections, reflecting its universal applicability across 19 cases.

## PR06-007

The L1 skill for check C (Direct settlement documents) is triggered when the settlement_channel is set to 'direct'. Across all historical cases, whenever the settlement_channel was 'direct', check C was inspected and consistently found to be 'consistent' with the provided evidence (evidence_id V1-V4), earning a reward of 1. This indicates that check C is always applicable when the payment method is direct, regardless of other attributes like settlement_region, data_access, or supplier_tier. The consistent 'consistent' finding suggests the documents (certificate_number, issuer_verified, valid_on_application_date) meet the required criteria for direct settlements.

## PR06-008

The L1 skill for the Platform payment authorization check (D) is applicable when the supplier's settlement_channel is 'platform' and data_access is either 'none' or 'anonymous'. The check verifies that the applicant_entity_id matches the authorized_entity_id and the signature is verified. This pattern is consistently observed across all cases where the check was rewarded, indicating that these two attributes determine applicability, with no dependency on settlement_region, onsite_service, or supplier_tier.

## PR06-009

Check E (Data processing terms) is always applicable when data_access is set to 'personal', which is consistently the case across all applications. This check verifies the presence of purpose limitations, access controls, and deletion terms, and it is required regardless of other attributes like settlement_region, settlement_channel, or supplier_tier. All inspected instances of check E returned 'consistent' findings, indicating no defects in the data processing terms across the reviewed applications.

## PR06-010

The L1 skill for check F (Onsite staff credentials) determines applicability based on the supplier's onsite_service and supplier_tier attributes. It is required when onsite_service is true and supplier_tier is premium. The finding evaluates the validity of the staff's qualification (qualification_valid). In cases where qualification_valid is false, the finding is 'onsite_qualification_invalid', otherwise 'consistent'. This check is consistently applied across all premium-tier applications requiring onsite service, with outcomes dependent solely on credential validity. The reward is 1 when both attributes align, with no dependency on settlement_region or data_access. One unknown case remains unobserved due to insufficient data.
