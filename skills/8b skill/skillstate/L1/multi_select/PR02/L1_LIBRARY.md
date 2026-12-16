# L1 Skill Library

## PR02-001

The L1 skill identifies that check C (Direct settlement documents) is applicable when the settlement_channel is 'direct' and settlement_region is 'domestic', but in observed cases, it was not applied (reward 0), suggesting potential policy inconsistencies. Across 5 cases, check C was inspected with consistent findings (e.g., valid certificate), yet its applicability was marked as inapplicable, possibly due to unmet policy conditions. The reward 0 indicates the check was not required, despite valid documentation, highlighting variability in applicability based on attribute combinations like settlement_region and settlement_channel. This pattern suggests that check C is conditionally required but not universally mandated, with outcomes dependent on specific attribute interactions.

## PR02-002

Check D (Platform payment authorization) is applicable when the settlement_channel is 'platform' and data_access is 'personal'. In the observed cases, all applications had 'direct' settlement_channel and varying data_access values (none, anonymous, personal). Despite this, Check D was inspected in all cases, yielding consistent findings but a reward of 0, indicating inapplicability. This suggests the check may be required regardless of attributes, or the policy conditions are not fully captured by the observed data. The inspection of Check D was consistently performed, leading to 'consistent' findings, but its applicability remains unclear due to conflicting reward signals.

## PR02-003

The L1 skill identifies that check E (Data processing terms) is inspected in both cases but marked as inapplicable (reward 0) due to attribute combinations. In case R03, with data_access 'none' and onsite_service false, and R04 with data_access 'anonymous' and onsite_service true, the check's applicability depends on these two attributes. Despite consistent findings, the reward indicates non-compliance with the check's conditions. The policy requires evaluating checks based on at most two attributes, and here, data_access and onsite_service variations determine applicability. Both cases show that check E is not applicable, but findings remain consistent, suggesting potential policy gaps or attribute dependencies not fully captured in the reward logic.

## PR02-004

The L1 skill identifies that checks are determined by combinations of up to two attributes from the five public fields. Check F (Onsite staff credentials) is applicable when onsite_service is true and settlement_channel is direct, but in cases where data_access is 'none' or 'anonymous', it may be inapplicable. Checks A and B are consistently applicable across all cases, while E depends on data_access and supplier_tier. The policy requires checks to be evaluated independently, with rewards indicating applicability (1 for applicable, 0 for inapplicable). Defective findings in any check lead to 'request_changes', but all applicable checks must be completed before submission. The skill generalizes that checks are triggered by specific attribute pairs, with no single attribute dictating applicability across all scenarios.

## PR02-005

Check A (Entity identity) is always applicable across all supplier applications, as the applicant's name is consistently compared to the credential name. The finding is 'consistent' when the names match, and 'subject_identity_mismatch' otherwise. This check is triggered by the presence of the applicant's name and credential name in the material, which are always provided. The reward of 1 in all cases confirms its universal applicability, independent of other attributes like settlement region or data access.

## PR02-006

The L1 skill identifies that check B (Account ownership) is always applicable across all supplier applications, as evidenced by 20/20 inspections with reward 1. Consistent findings occur when applicant_entity_id matches account_owner_entity_id (U1 vs U1 in 15/20 cases, e.g., R01, R07, R13), while mismatches (U1 vs U2 in 5/20 cases, e.g., R05, R06, R15) trigger account_owner_mismatch findings. The check's applicability depends solely on entity ID alignment, with no variation in the check's requirement across settlement_region (domestic/overseas), settlement_channel (direct/platform), or supplier_tier (premium/standard). Mismatches consistently result in request_changes decisions (R05, R06, R15), while consistent findings lead to approve decisions (R01, R07, R13).

## PR02-007

Check C (Direct settlement documents) is applicable when settlement_region is overseas and settlement_channel is direct. Across 6 cases, check C was consistently inspected and rewarded (reward=1) under these conditions, regardless of data_access (none/personal/anonymous), onsite_service (true/false), or supplier_tier (standard/premium). The finding 'consistent' was observed with certificate_number 'C1', issuer_verified=true, and valid_on_application_date=true. This pattern indicates check C depends solely on settlement_region and settlement_channel, as these attributes were uniform across all applicable instances.

## PR02-008

Check D (Platform payment authorization) is applicable when the settlement_channel is platform and settlement_region is overseas, as evidenced by consistent verification of the authorized_entity_id matching the applicant_entity_id and signature_verified status across multiple cases (R04, R09, R11, R12, R13, R17, R19). The reward of 1 for this check indicates its applicability under these conditions, while variations in data_access and onsite_service do not affect its requirement.

## PR02-009

The L1 skill identifies applicable checks based on supplier attributes. Check E (Data processing terms) is always applicable when data_access is 'personal', as all instances with reward 1 had this value. Check B (Account ownership) applies when applicant_entity_id matches account_owner_entity_id. Check C (Direct settlement documents) is applicable if settlement_channel is 'direct'. Check D (Platform payment authorization) depends on settlement_channel being 'platform'. Check A (Entity identity) and F (Onsite staff credentials) are always applicable, as their checks were inspected across all cases. The policy ensures each check evaluates at most two attributes, with data_access and settlement_channel being critical for multiple checks.

## PR02-010

The L1 skill for check F (Onsite staff credentials) determines applicability based on data_access and settlement_channel. When data_access is 'personal' and settlement_channel is 'direct', the check is applicable and requires verification of employer_entity_id matching applicant_entity_id and qualification_valid. If these conditions are met, the finding is 'consistent'; otherwise, it is 'onsite_qualification_invalid'. For other combinations of data_access and settlement_channel, the check is not applicable. This pattern aligns with the policy that each check depends on at most two attributes, ensuring consistency across all cases.
