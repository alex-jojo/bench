# L1 Skill Library

## PR03-001

The L1 skill for this bucket is that check C (Direct settlement documents) is applicable when the settlement_channel is direct, and the check is performed to verify the document number, issuer verification, and validity on the application date. However, in the observed cases, the reward for check C was consistently 0, indicating it may not apply under the given conditions, possibly due to additional constraints not captured in the data. This suggests that the applicability of check C depends on a combination of attributes, but the exact conditions remain unclear based on the provided records.

## PR03-002

Check D (Platform payment authorization) is not applicable when the settlement_channel is direct, regardless of settlement_region. This condition is derived from observed cases where inspections of check D resulted in a reward of 0, indicating inapplicability, across all instances where settlement_channel was direct (both domestic and overseas). The policy links check D's applicability to the settlement_channel attribute, with direct settlements rendering it irrelevant. Other cases with settlement_channel indirect (platform) may require further inspection, but based on the given data, the primary condition is settlement_channel being direct. No counterexamples contradict this pattern, and all consistent cases align with this rule. The reward of 0 consistently appears for direct settlements, while other combinations remain uncertain due to limited evidence. The condition is based on a single attribute (settlement_channel) and does not depend on settlement_region, despite initial observations suggesting domestic settlements. This conclusion accounts for all observed cases where direct settlements led to inapplicability, including overseas examples previously overlooked in the initial analysis.

## PR03-003

Check E (Data processing terms) is applicable when data_access is 'personal' or 'anonymous', and inapplicable when data_access is 'none'. This is supported by historical cases where data_access was 'none' (R13, R17) resulting in reward 0, and cases with 'personal'/'anonymous' (T03, T08, T17) resulting in reward 1. Cross-feedback examples with 'anonymous' and 'personal' data_access values receiving reward 1 confirm applicability, while 'none' consistently yields 0. The policy requires checking purpose limitations, access controls, and deletion terms only when data_access is not 'none'.

## PR03-004

Check F (Onsite staff credentials) is applicable only when onsite_service is true. Historical evidence shows a reward of 1 when onsite_service is true and 0 when false. The policy requires evaluating checks based on up to two attributes, with Check F dependent solely on onsite_service. Cross-feedback examples with onsite_service: true and reward: 1 confirm consistency with this rule, while in-bucket examples with onsite_service: false and reward: 0 further validate it. No exceptions or hidden conditions are observed.

## PR03-005

Check A (Entity identity) is always applicable when the applicant's name matches the credential name, as evidenced by consistent findings across all 20 cases. The applicant_name and credential_name are always 'S1', ensuring a 'consistent' result, leading to a reward of 1 in every inspection. This pattern holds regardless of other attributes like settlement_region or supplier_tier, indicating that check A depends solely on the alignment between the applicant's name and the credential name.

## PR03-006

The L1 skill identifies that check B (Account ownership) is consistently applied across all 20 applications, with 15 cases showing 'consistent' findings (applicant_entity_id matches account_owner_entity_id) and 5 cases reporting 'account_owner_mismatch' (U1 vs U2). This check is always required, as evidenced by the 1 reward in all cases. The policy links check B's outcome to the decision: 'approve' if consistent, 'request_changes' if mismatched. Other checks (A, C, D, E, F) vary in applicability based on attributes like data_access (anonymous/none/personal), onsite_service (true/false), settlement_channel (direct/platform), and supplier_tier (premium/standard). For example, data_access 'none' appears 6 times, while 'personal' occurs 7 times. Missing values are treated as unknown, and all checks are inspected independently within the 12-call budget.

## PR03-007

Check C (Direct settlement documents) is applicable when the settlement_channel is 'direct', as evidenced by five in_bucket cases where it was rewarded. However, two cross_counterexamples contradict this, showing that other attributes (e.g., settlement_region or data_access) may influence applicability. The consistent requirement for 'direct' settlement_channel remains the primary condition, but uncertainty persists due to conflicting evidence. The reward for Check C depends on settlement_channel being 'direct' and possibly other attributes not fully captured in the data.

## PR03-008

Check D (Platform payment authorization) is consistently applicable when the settlement_channel is 'platform' (always true in the dataset) and the authorized_entity_id matches the applicant_entity_id, with signature_verified as true. This combination of conditions (settlement_channel: platform, authorized_entity_id match, and signature verification) ensures a 'consistent' finding and reward of 1 across all cases. The check is always required for applications with platform settlements, regardless of data_access or supplier_tier, as evidenced by its universal applicability in the dataset.

## PR03-009

The L1 skill for check E (Data processing terms) is applicable when the supplier's data_access is either 'anonymous' or 'personal'. The check evaluates the presence of 'purpose limitation', 'access control', and 'deletion' terms in the application. When all three terms are present, the finding is 'consistent'; if any term is missing, the finding is 'data_terms_missing'. This check is consistently applied across all supplier tiers (standard or premium) and settlement regions (domestic or overseas), regardless of onsite service requirements. The applicability of check E depends solely on the data_access type, ensuring compliance with data processing policies regardless of other attributes. The one unobserved case (data_access='none') remains uncertain, but all recorded examples align with this rule.

## PR03-010

Check F (Onsite staff credentials) is applicable if and only if onsite_service is true. The finding is 'consistent' when the staff's employer matches the applicant's entity ID and their qualification is valid; otherwise, it is 'onsite_qualification_invalid'. This check depends on 'employer_entity_id' and 'qualification_valid' facts. The reward of 1 for all 10 cases where onsite_service is true confirms its applicability regardless of other attributes. The cross-feedback example with onsite_service false and reward 0 validates inapplicability in that case. No other attributes (settlement_region, data_access, supplier_tier) influence this check's applicability.
