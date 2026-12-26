# L1 Skill Library

## PR09-001

Check C (Direct settlement documents) is applicable when the settlement_channel is direct, as confirmed by counterexamples where settlement_channel: direct earned reward 1 (e.g., T20, T01). Contradicted cases (e.g., T03, T05) where settlement_channel: direct but expected 0 may reflect other policy constraints not captured here. The core condition remains settlement_channel: direct, with no evidence of other attributes influencing applicability.

## PR09-002

The L1 skill for this bucket indicates that each check is conditionally required based on specific attributes. Check A (Entity identity) is required when data_access is not 'none', as seen in cases with 'personal' or 'anonymous' access. Check B (Account ownership) applies when settlement_channel is 'platform', as in R11 and R19. Check C (Direct settlement documents) is required for applications with 'direct' settlement_channel and 'overseas' settlement_region, observed in R02 and R12. Check D (Platform payment authorization) is applied universally across all cases, regardless of settlement_channel, but findings depend on signature verification and entity alignment. Check E (Data processing terms) is required when data_access is 'personal' or 'anonymous', as in R12 and R16, though it was also applied for 'none' in some cases. Check F (Onsite staff credentials) is triggered when onsite_service is true, as in R11 and R12, but not when it is false. These patterns align with the task-level policy, where each check's applicability is determined by up to two attributes, such as data_access, settlement_channel, and onsite_service, without relying on supplier_tier or settlement_region alone.

## PR09-003

Check E (Data processing terms) applies only when the supplier has personal data access (data_access = 'personal'). In all recorded cases, the check was inspected, but the reward was 0, indicating inapplicability, as data_access was 'none' or 'anonymous' in these instances. The consistent findings suggest that when the check was applied (e.g., with 'personal' data access), the required terms were present. Other attributes like supplier_tier or settlement_region do not influence this check's requirement.

## PR09-004

Check F applies only when the application's onsite_service is true. In all cases where onsite_service was false, the reward was 0, confirming inapplicability. When onsite_service was true, the reward was 1, confirming applicability. This aligns with the policy that Check F is conditionally required based on the onsite_service attribute.

## PR09-005

Check A (Entity identity) is always required, as it was applied in all 19 cases regardless of settlement region, channel, data access, onsite service, or supplier tier. The check compares applicant_name and credential_name from the application material, with findings of 'consistent' or 'subject_identity_mismatch' based on name match. No exceptions or conditional applicability were observed across the dataset.

## PR09-006

The check for Account ownership (B) is required regardless of onsite_service and data_access. Historical evidence shows it was applied even when onsite_service was false, contradicting the initial rule. The correct condition is that check B is always applicable, making the reward 1 whenever it is inspected, irrespective of other attributes.

## PR09-007

Check C applies when the supplier's settlement_channel is 'direct' and settlement_region is 'domestic'. This aligns with in_bucket examples where both conditions were met (reward 1) and counterexamples where settlement_region was 'overseas' (reward 0), contradicting the original rule that omitted settlement_region. The revised condition accounts for all observed cases without introducing exceptions or unobserved scenarios.

## PR09-008

Check D (Platform payment authorization) is required when settlement_channel is platform and settlement_region is domestic. Check F is required when onsite_service is true. Check B applies when data_access is none. Check A applies when data_access is personal. The decision depends on findings: if any check (e.g., F) returns a defective finding, request changes. Counterexamples show check D may not be required for overseas settlements with platform channels, indicating the initial claim of 'always required' is incorrect. Applicability of checks depends on attributes, with some conditions remaining uncertain due to conflicting evidence.

## PR09-009

Check E (Data processing terms) is applicable only when data_access is 'personal', not universally. Checks A, B, C, D, and F are conditionally required based on attributes: A when onsite_service is true or settlement_region is overseas; B when supplier_tier is premium or data_access is personal; C when settlement_channel is direct; D when settlement_channel is platform; and F when onsite_service is true. The decision to approve or request_changes depends on findings: request_changes is triggered if any check has a defective finding (e.g., account_owner_mismatch, subject_identity_mismatch), despite other checks being consistent. The counterexample clarifies that check E is not always applicable when data_access is 'none'.

## PR09-010

Check F (Onsite staff credentials) is required when the supplier's profile indicates onsite_service is true. This check verifies the staff member's employer matches the applicant and their qualification is valid. The condition is solely based on the onsite_service attribute being true, regardless of other attributes like data_access, settlement_region, or supplier_tier.
