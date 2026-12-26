# L1 Skill Library

## PR10-001

Checks A, B, C, and D are universally required regardless of attributes. Check E applies only when data_access is 'personal'. Check F's applicability remains uncertain, as it was applied in one case with supplier_tier 'standard' and onsite_service false but not in others, suggesting conditional requirements not fully defined by observed attributes. Rewards for check C were 0 in cases where it was still applied, confirming its universal requirement despite initial assumptions about settlement_channel. No contradictions emerged for A/B/C/D, but F's conditions lack explicit rules.

## PR10-002

The organization's review policy applies checks based on specific attribute combinations: Check A (Entity identity) is required when data_access is personal, verifying name matches. Check B (Account ownership) is always required, comparing entity IDs. Check C (Direct settlement documents) applies when settlement_region is domestic and settlement_channel is direct. Check D (Platform payment authorization) is required when settlement_channel is platform, not direct, as counterexamples show it was applied for platform channels. Check E (Data processing terms) is always required if purpose limitations, access controls, and deletion terms are present. Check F (Onsite staff credentials) applies when onsite_service is true, validating staff credentials. These conditions are derived from historical patterns where checks were consistently applied based on attribute values, with findings tied to material validity and attribute-specific requirements.

## PR10-003

Check E applies when data_access is 'anonymous' or 'personal', requiring all three terms (purpose_limitation, access_control, deletion) to be present for a 'consistent' finding with reward 1; otherwise, 'data_terms_missing' with reward 0. Check A applies when applicant_name matches credential_name, B when entity IDs align, C when direct settlement documents are valid, D when platform payment authorization is confirmed, and F when onsite staff credentials are verified. Decisions require all applicable checks to be consistent; otherwise, 'request_changes' is mandated.

## PR10-004

Each check's applicability is determined by specific attributes. Check A is always required. Check B applies when applicant_entity_id ≠ account_owner_entity_id. Check C is required for direct settlement channels. Check D applies for platform channels. Check E is triggered by personal data access. Check F is required only when onsite_service is true, supported by rewards in cases where onsite_service was true and 0 rewards when false. Uncertainties remain where data is missing (e.g., entity ID comparisons for Check B) or explicit rules are ambiguous (e.g., Check F's reward alignment with onsite_service).

## PR10-005

The review policy applies checks based on the supplier's attributes: Check A (Entity identity) and B (Account ownership) are always required. Check C (Direct settlement documents) applies when settlement_channel is direct. Check D (Platform payment authorization) applies when settlement_channel is platform. Check E (Data processing terms) applies when data_access is not 'none'. Check F (Onsite staff credentials) applies when onsite_service is true. Each check is independent and evaluated using the provided tools.

## PR10-006

Check B applies when the supplier's tier is premium, regardless of data access, as historical examples show it was consistently required for premium-tier applications even with 'none' data access. The initial rule incorrectly included data_access, but evidence contradicts this, indicating the sole condition is premium tier status.

## PR10-007

The L1 skill identifies that check C (Direct settlement documents) applies when settlement_channel is 'direct' and settlement_region is 'domestic', requiring document validity verification. Check A (Entity identity) is required when data_access is 'anonymous' or 'personal', comparing applicant name with credentials. Check B (Account ownership) applies when data_access is 'personal' or 'none', verifying account owner entity ID. Check E (Data processing terms) is required for 'personal' or 'anonymous' data_access, ensuring purpose limitations, access controls, and deletion terms. Check F (Onsite staff credentials) applies when onsite_service is true, validating staff employer and credential validity. The counterexample (T03) shows check C does not apply when settlement_region is 'overseas', despite settlement_channel being 'direct', revising the condition to include both attributes.

## PR10-008

Check D (Platform payment authorization) applies when the settlement_channel is 'platform' and the applicant_entity_id matches the authorized_entity_id with a verified signature. This is evidenced by three cases where settlement_channel was 'platform', material_handle 'M4' was used, and consistent findings were recorded with valid authorization and signature verification (applicant_entity_id = authorized_entity_id and signature_verified = true). The check was rewarded as applicable (reward=1) in all instances, and task success was achieved when this check was included in the report along with others, though task success varied based on other checks' outcomes.

## PR10-009

Check E (Data processing terms) is always required when data_access is 'personal', as it verifies the presence of purpose limitations, access controls, and deletion terms. Across all cases, this check was applicable (reward 1) because data_access was consistently 'personal'. Findings varied: 'consistent' when all three terms were present, and 'data_terms_missing' when at least one term was absent (e.g., in R18 where 'deletion' was missing). The check's applicability depends solely on data_access being 'personal', which was true in all 7 cases, making it a mandatory check for any application with personal data access.

## PR10-010

Check F (Onsite staff credentials) is required if and only if the supplier's profile specifies onsite_service is true. This is supported by consistent observations where all cases with onsite_service=true triggered Check F (reward=1), while a case with onsite_service=false correctly yielded reward=0. No other attributes (settlement_region, settlement_channel, data_access, supplier_tier) influence this check's applicability. The rule holds across all tested scenarios without contradiction.
