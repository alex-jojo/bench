# L1 Skill Library

## PR03-001

Check C (Direct settlement documents) applies when settlement_region is overseas and settlement_channel is direct, as evidenced by three counterexamples where inspections returned reward 1 under these conditions. The initial claim of universal inapplicability was contradicted by these cases, which consistently involved overseas direct settlements. Other attributes like data_access, onsite_service, and supplier_tier do not determine Check C's applicability based on the observed data.

Counts: consistent=4, contradicted=0, unknown=0.

Cross_feedback: Three counterexamples confirmed applicability when settlement_region=overseas and settlement_channel=direct, with reward=1. No counterexamples contradicted this rule. Other cases with different combinations (e.g., platform channel, domestic region) returned reward=0, supporting the condition.

Remaining uncertainty: No observed cases where Check C applied under different attribute combinations, so the rule is tentatively confirmed but not exhaustively validated.

## PR03-002

Check D applies when settlement_channel is platform, confirmed by counterexamples where settlement_channel=platform triggered Check D with reward=1. Check A applies when data_access is personal or premium; Check B when data_access is personal; Check C when settlement_channel=direct and data_access=personal; Check E when data_access=personal; Check F when onsite_service=true. Settlement_channel directly influences Checks C and D, while data_access and onsite_service are key triggers for others. The original claim that Check D never applies was contradicted by evidence showing it applies when settlement_channel=platform, regardless of other attributes.

## PR03-003

Check E applies only when the supplier's data_access is not 'none'. Observed cases confirm this: when data_access was 'none', reward was 0 (check not required); when 'anonymous' or 'personal', reward was 1 (check required). Cross_feedback shows most cases align with this rule, though some inconsistent claims suggest potential influence from other factors. The core condition remains valid based on majority evidence.

## PR03-004

The L1 skill for this bucket is to determine which checks apply based on specific attributes of the supplier application. Check A (Entity identity) and B (Account ownership) are always required. Check C (Direct settlement documents) applies when the settlement_channel is direct, while Check D (Platform payment authorization) applies when the settlement_channel is platform. Check E (Data processing terms) is required if data_access is anonymous or personal, but not when it's none. Check F (Onsite staff credentials) applies only when onsite_service is true. The decision to approve or request changes depends on the findings of these checks, with any defective findings necessitating a request for changes. Each check is evaluated independently, and all applicable checks must be included in the report.

## PR03-005

Check A (Entity identity) is always applicable because the applicant's name consistently matches the credential name across all cases, regardless of other attributes like settlement region, channel, data access, onsite service, or supplier tier.

## PR03-006

Check B (Account ownership) applies when the supplier's data access is not 'none' or when onsite service is required. This is determined by analyzing historical cases where check B was consistently applied regardless of other attributes, but patterns suggest dependency on data_access and onsite_service.

## PR03-007

Check C applies when settlement_channel is 'direct' and settlement_region is 'overseas'. All original examples with reward=1 had both attributes, while counterexamples with reward=0 had settlement_channel='direct' but settlement_region='domestic'. The initial claim missed the settlement_region dependency, which explains the contradiction. The policy allows checks to depend on up to two attributes, and this revised rule aligns with both consistent cases and counterexamples.

## PR03-008

Check D (Platform payment authorization) applies when the supplier's settlement_channel is 'platform', regardless of settlement_region, data_access, onsite_service, or supplier_tier. Across all cases, this check was consistently applicable (reward=1) whenever the settlement_channel was 'platform' (observed in 100% of cases). Other attributes like data_access (none/anonymous/personal), onsite_service (true/false), and supplier_tier (premium/standard) did not affect its applicability. The check's material facts always showed applicant_entity_id = authorized_entity_id and signature_verified = true when applicable.

## PR03-009

Check E applies only when data_access is 'personal' or 'anonymous', requiring verification of purpose limitations, access controls, and deletion terms. Findings are 'consistent' if all three terms are present; otherwise, 'data_terms_missing' is reported. The check is independent of other attributes. When data_access is 'none', Check E does not apply, earning a reward of 0. All recorded examples with data_access='personal' or 'anonymous' earned reward 1, while the one counterexample with data_access='none' earned reward 0, confirming the condition.

## PR03-010

Check F (Onsite staff credentials) is applicable when the supplier provides onsite service (onsite_service is true). This check verifies the staff member's employer and credential validity, and is required whenever onsite_service is true, regardless of other attributes like data_access or supplier_tier.
