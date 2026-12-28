# L1 Skill Library

## PR06-001

Check C (Direct settlement documents) is applicable only when settlement_channel is 'platform', regardless of settlement_region. Check E (Data processing terms) is applicable when data_access is 'anonymous' or 'none'. Check A (Entity identity) is required when there is a mismatch between applicant and credential names. Other checks (B, D, F) are not consistently applicable across all attribute combinations. The policy mandates inspecting all checks independently, even if defects are found. The original skill's claim that Check C is 'always applicable' is invalid due to counterexamples where settlement_channel was 'direct', making Check C inapplicable. The correct conditions are strictly based on the five attributes, with no exceptions or hidden causes.

## PR06-002

The L1 skill determines applicable checks based on up to two attributes from the supplier application. Check D (Platform payment authorization) depends on settlement_channel and data_access. It is applicable when settlement_channel is 'platform' and data_access is 'none', 'anonymous', or 'personal'. This is confirmed by multiple counterexamples where these attribute combinations triggered a reward of 1. Other checks depend on different attribute pairs, but Check D's applicability is strictly determined by the presence of 'platform' in settlement_channel and any value in data_access. Missing attributes like entity_id or credential_name do not affect Check D's applicability, as it does not depend on them. The policy is fixed, and checks are applied based on attribute combinations, not IDs or material quality.

## PR06-003

The L1 skill for this bucket determines the applicability of checks based on the supplier's attributes. Check E (Data processing terms) is always applicable because the presence of purpose limitations, access controls, and deletion terms is consistently verified across all cases, regardless of data_access (none/anonymous) or supplier_tier (premium/standard). Other checks (A-F) are conditionally applicable based on specific attribute combinations, but E is universally required due to its dependency on mandatory data processing terms. The reward for E inspections is 0 in cases where the check is correctly applied, indicating no error in the verification process.

## PR06-004

The L1 skill for the bucket involves evaluating supplier applications by inspecting checks based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Check F (Onsite staff credentials) is always applicable, as evidenced by its consistent inspection across multiple cases, even when onsite_service is false. The findings for check F depend on the validity of credentials and employer verification, which are tied to data_access (personal) and onsite_service (true/false). However, the skill's claim that F is always applicable is contradicted in cases where data_access is not 'personal' (e.g., 'anonymous' or 'none'), leading to uncertain applicability. The policy requires that each check is a Boolean function of at most two attributes, but the data shows that check F is universally applied, with findings determined by credential validity and employer matches. The submission decision (approve/request_changes) is based on the consistency of findings across all applicable checks, with feedback from inspections guiding the final outcome.

## PR06-005

The L1 skill for this bucket involves evaluating supplier applications by inspecting checks based on five attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Check A (Entity identity) applies when the applicant's name matches the credential name, consistently finding 'consistent' in most cases but 'subject_identity_mismatch' in some. Check B (Account ownership) depends on entity IDs aligning, with 'consistent' results in many cases and 'account_owner_mismatch' in others. Check C (Direct settlement documents) is triggered by 'direct' settlement_channel, validating documents with 'consistent' findings. Check D (Platform payment authorization) applies to 'platform' channels, verifying authorization with 'consistent' results. Check E (Data processing terms) requires 'purpose_limitation', 'access_control', and 'deletion' terms, consistently present in most cases. Check F (Onsite staff credentials) depends on 'onsite_service' being true, with 'consistent' results in many but 'onsite_qualification_invalid' in some. Each check is evaluated based on up to two attributes, with findings determined by the application's profile and material evidence.

## PR06-006

reward prediction for Check B based on supplier_tier and data_access attributes, with exceptions for specific cases where data_access is 'none' and supplier_tier is 'standard'.

Action: inspect Check B.
Condition: if supplier_tier is 'premium' and data_access is not 'none', or if supplier_tier is 'standard' and data_access is 'none', then reward 1. Otherwise, reward 0.
Predicted result: 1 for R01/step/4, 1 for R12/step/1, 0 for R12/step/1 (corrected).",
"target": "reward",
"description": "The rule fails in cases where supplier_tier is 'premium' and data_access is 'none', as expected results are 1 but the rule predicts 0. The exception for 'standard' and 'none' is correct, but 'premium' and 'none' should also be exceptions. The rule must be revised to include 'premium' with 'none' as a valid case to align with historical errors."
}Berlin

## PR06-007

The L1 skill for this bucket involves evaluating supplier applications by inspecting checks based on five attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Check C (Direct settlement documents) is **only applicable when settlement_channel is 'direct'**, as evidenced by in_bucket examples where it was applied (reward 1) when settlement_channel was 'direct' and not applied (reward 0) when it was 'platform'. Other checks depend on specific attribute combinations: Check A (Entity identity) requires matching supplier_name with credential_name, Check B (Account ownership) depends on entity ID consistency, Check E (Data processing terms) applies when purpose_limitation, access_control, and deletion terms are all present, and Check F (Onsite staff credentials) is required only when onsite_service is true. The skill’s original claim that Check C is always applicable was incorrect; it is conditionally required based on settlement_channel.

## PR06-008

Check D (Platform payment authorization) is required if and only if the settlement_channel is 'platform'. This is supported by 8 consistent cases where the check was applied correctly when the channel was platform, with a reward of 1. In 3 cases, the check was applied without contradiction, and 1 case remained uncertain due to the absence of the required condition (settlement_channel was 'direct'). The check's applicability depends solely on the settlement_channel attribute, not other factors like data_access or supplier_tier. When the channel is 'platform', the check is always applicable; otherwise, it is not. The reward of 1 indicates correct application in all platform cases, while 0 rewards in non-platform cases confirm the condition is not met.

## PR06-009

The L1 skill for this bucket is to apply check E (Data processing terms) only when data_access is 'personal', as evidenced by the counterexample (T07) where data_access was 'none' and E was not consistently required. Checks B (Account ownership) and C (Direct settlement documents) are conditionally required: B is required when account_owner_entity_id ≠ applicant_entity_id, and C is required when settlement_channel is 'direct' and issuer_verified is true. The decision is 'approve' if all applicable checks are 'consistent'; otherwise, 'request_changes'. The policy is fixed, with E dependent on data_access, and B/C dependent on attribute combinations. Missing values (e.g., data_access='none') are treated as non-applicable, and all checks must be inspected even if defects are found.

## PR06-010

The 'F' check (Onsite staff credentials) is required only when 'onsite_service' is true. It verifies the staff member's employer match and credential validity. Outcomes depend on the 'qualification_valid' field: 'consistent' when valid, and 'onsite_qualification_invalid' when invalid. The check's applicability is conditional on the 'onsite_service' attribute. However, a counterexample exists where 'onsite_service' is true but the check was not applied, suggesting potential exceptions or missing data. The skill's condition holds in most cases, but uncertainty remains when 'qualification_valid' is unknown or not explicitly provided.
