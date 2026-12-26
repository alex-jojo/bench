# L1 Skill Library

## PR12-001

Check C applies when settlement_channel is 'direct', regardless of settlement_region. Counterexamples show that even with domestic settlement_region, a reward of 1 indicates applicability when settlement_channel is direct, contradicting the original condition requiring overseas region. The consistent pattern across examples is that the check applies solely based on the direct settlement_channel, making region irrelevant.

## PR12-002

Each check applies based on specific attributes: Check A applies when onsite_service is true. Check B applies when data_access is personal. Check C applies when settlement_channel is direct. Check D applies when settlement_channel is platform. Check E applies when data_access is personal or anonymous. Check F applies when onsite_service is true. These conditions are supported by historical evidence, including counterexamples confirming Check D's applicability when settlement_channel is platform, and consistent rewards aligning with the rules.

## PR12-003

When data_access is "none", check E (Data processing terms) is not required, as the supplier has no data access. This is inferred from the reward of 0 for check E in this case, despite the terms being present, because the data_access being "none" makes the check inapplicable.

## PR12-004

Check F (Onsite staff credentials) is not applicable in the observed scenarios, as all inspections yielded a reward of 0, indicating inapplicability. This occurs despite varying attributes like onsite_service (true/false), data_access (personal/anonymous/none), and supplier_tier (standard/premium), suggesting the check is never required under these conditions. The consistent findings of 'consistent' with no material defects further support that the check does not apply when the supplier does not require onsite services or when data access does not necessitate credential verification.

## PR12-005

Check A (Entity identity) is always applicable, regardless of the supplier's attributes, as it consistently requires verification of the applicant's name against the credential in all reviewed cases.

## PR12-006

Check B (Account ownership) is always required, as it consistently applies across all supplier applications regardless of settlement region, channel, data access, onsite service, or tier. The check verifies entity ID alignment between the applicant and account owner, and its applicability does not depend on any specific attribute combination.

## PR12-007

The organization's review policy applies checks A-F based on specific attribute combinations: Check C (Direct settlement documents) is always required when settlement_channel is direct, which occurs in all cases. Check E (Data processing terms) applies when data_access is personal or anonymous, as seen in cases with terms_present checks. Check B (Account ownership) is required when data_access is personal (R04) or when account_owner_entity_id mismatches (R02). Check F (Onsite staff credentials) applies when onsite_service is true (R02, R13). Check A (Entity identity) is always required, while Check D (Platform payment authorization) applies when settlement_channel is platform. Each check's applicability is determined by its attributes, and successful inspections earn a reward of 1. Defective findings trigger request_changes, while all applicable checks must be completed before submission.

## PR12-008

The L1 skill for this bucket is to determine which checks apply based on the supplier's profile attributes. Check D (Platform payment authorization) is required when the settlement_channel is 'platform', which occurs in all cases. Check B (Account ownership) applies when the applicant's entity ID matches the account owner's, as seen in cases with consistent findings. Check A (Entity identity) is needed when the supplier_name matches the credential_name. Check E (Data processing terms) is required for any data_access level ('anonymous' or 'personal'), as evidenced by its inclusion in reports. Check F (Onsite staff credentials) applies when onsite_service is 'true', though no cases in this bucket triggered it. Checks are independent and tied to specific attributes, with no overlap beyond the defined conditions.

## PR12-009

Check E (Data processing terms) is required when data_access is anonymous or personal, but not when data_access is none. This is supported by consistent application in examples with non-none data_access (reward 1) and the counterexample where data_access was none (reward 0). Other checks (A-F) are conditionally required based on combinations of attributes like data_access, onsite_service, and supplier_tier, but check E's applicability depends solely on data_access. The initial claim of universal applicability for check E is revised to exclude cases where data_access is none.

## PR12-010

Check F (Onsite staff credentials) is required when onsite_service is true and supplier_tier is premium. In observed cases where supplier_tier was premium and onsite_service true, the check applied (reward 1). Counterexamples with supplier_tier standard and onsite_service true showed reward 0, indicating the check may not apply in those cases. The condition remains uncertain without further evidence linking supplier_tier to applicability.
