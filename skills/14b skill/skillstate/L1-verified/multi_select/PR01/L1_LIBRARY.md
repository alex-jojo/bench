# L1 Skill Library

## PR01-001

Check C (Direct settlement documents) applies only when settlement_channel is 'direct', as evidenced by inconsistent rewards in 'platform' scenarios. Check F applies when onsite_service is true. Check E applies when data_access is 'personal' or 'anonymous'. Check B applies when data_access is 'none', 'personal', or 'anonymous'. Check D applies when settlement_channel is 'platform'. Check A is universally applicable. The uncertainty for Check C remains due to conflicting evidence in cross_feedback.

## PR01-002

Check D (Platform payment authorization) applies solely when the settlement_channel is 'platform', regardless of other attributes. The reward of 1 in counterexamples confirms this condition, as all instances where settlement_channel is 'platform' triggered Check D, while cases with 'direct' settlement_channel correctly yielded 0. No contradictions or uncertainties exist in the observed data.

## PR01-003

Check E (Data processing terms) is no longer conditionally required based on data_access and supplier_tier, as counterexamples show it was rewarded 1 even with data_access='personal' and supplier_tier='standard' or 'premium'. Check F (Onsite staff credentials) applies when onsite_service is true but depends on material validity (e.g., qualification_valid). Checks C (Direct settlement documents) and D (Platform payment authorization) remain conditionally required based on settlement_channel and settlement_region, respectively. The original conditions for check E are contradicted, leaving its applicability uncertain beyond material validity and onsite_service.

## PR01-004

Check F applies only when the supplier's profile indicates onsite_service is true. Observed cases with onsite_service: false returned reward 0 for Check F, while cases with onsite_service: true returned reward 1, confirming the condition. Cross_feedback examples initially labeled as counterexamples align with the rule when onsite_service is true, suggesting no contradictions. The condition remains solely tied to the onsite_service attribute.

## PR01-005

The L1 skill for this bucket indicates that check A (Entity identity) is always required, as it was consistently applied across all cases with a reward of 1. Check B (Account ownership) is required when data_access is personal or anonymous and supplier_tier is premium, as seen in cases with account_owner_mismatch findings. Check C (Direct settlement documents) applies when settlement_channel is direct, verified by certificate_number, issuer_verified, and valid_on_application_date. Check D (Platform payment authorization) is triggered for platform settlement_channels, requiring authorized_entity_id and signature_verified. Check E (Data processing terms) is mandatory for data_access levels other than 'none', ensuring purpose_limitation, access_control, and deletion terms are present. Check F (Onsite staff credentials) is applied when onsite_service is true, verifying employer_entity_id and qualification_valid. These patterns align with the organization's policy, where checks are conditionally required based on specific attribute combinations, with check A being universally applicable.

## PR01-006

Check B (Account ownership) is always applicable, regardless of the supplier's profile attributes. It compares the applicant's entity ID with the account owner's entity ID and is required for every application, independent of settlement region, channel, data access, onsite service, or supplier tier.

## PR01-007

Check A applies when settlement_region is overseas and settlement_channel is direct. Check B applies when data_access is personal or none and onsite_service is true. Check C applies when settlement_channel is direct and settlement_region is overseas. Check F applies when onsite_service is true. Checks D and E are not consistently applicable here. Conditions are based on combinations of settlement_region/settlement_channel, data_access/onsite_service, or onsite_service alone, independent of material quality or action order. The reward for Check C is 1 when conditions are met, 0 otherwise. Counterexamples confirm Check C's inapplicability when settlement_channel is platform.

## PR01-008

The L1 skill for this bucket indicates that check D (Platform payment authorization) is always required when the settlement_channel is 'platform', as observed across all cases with this attribute. Check B (Account ownership) is required when data_access is 'personal' or 'anonymous' and may be linked to supplier_tier, as mismatches occurred in cases with 'premium' or 'standard' tiers. Check E (Data processing terms) applies when data_access is not 'none' and terms_present includes purpose_limitation, access_control, and deletion. Check A (Entity identity) is required when supplier_tier is 'standard' and onsite_service is false, as seen in case R19. Check F (Onsite staff credentials) is required for onsite_service when data_access is 'none' or 'personal', but not when 'anonymous'. These patterns are derived from consistent findings across cases with varying attributes.

## PR01-009

Check E (Data processing terms) is required only when data_access is 'personal', as evidenced by counterexamples where data_access was 'none' or 'anonymous' earning a reward of 0. The check verifies presence of purpose limitations, access controls, and deletion terms, which are relevant only when personal data is accessed. All in_bucket examples with data_access='personal' earned reward 1, while counterexamples with non-personal data_access showed inapplicability.

## PR01-010

Check F (Onsite staff credentials) is required when the supplier's profile indicates onsite_service is true. This check verifies the staff member's employer and credential validity, applicable regardless of other attributes like settlement_region, settlement_channel, data_access, or supplier_tier. All historical cases where check F was applied had onsite_service set to true, confirming its dependency on this single attribute.
