# L1 Skill Library

## PR06-001

Check C (Direct settlement documents) is required when the settlement_channel is 'direct'. This is supported by multiple counterexamples where inspections returned reward 1 for applications with settlement_channel:direct, contradicting the earlier claim of universal inapplicability. The condition depends solely on the settlement_channel attribute, regardless of other factors like settlement_region, data_access, onsite_service, or supplier_tier.

## PR06-002

Check D (Platform payment authorization) applies when settlement_channel is 'platform', not solely based on settlement_region. Check E applies when data_access is 'personal'. Check F is required if onsite_service is true. Check B applies when data_access is 'personal'. Check C is required for overseas settlements with direct channels. Check A is always required. Counterexamples show check D was applied for domestic settlements with platform channels, contradicting the original region-based rule, indicating the condition may instead depend on settlement_channel. Uncertainty remains about whether check D's requirement is universally tied to platform channels or other factors, as some cases lack explicit conditions.

## PR06-003

Check E (Data processing terms) applies exclusively when the supplier has personal data access. All observed cases confirm that when data_access is 'none' or 'anonymous', the check is inapplicable (reward 0), while applications with data_access='personal' received reward 1, validating the rule. Counterexamples with data_access='personal' and reward=1 align with this condition, and no contradictory cases exist.

## PR06-004

Check F (Onsite staff credentials) is applicable when the supplier provides onsite services (onsite_service is true). However, counterexamples show that even when onsite_service is true, Check F may not always be required, suggesting potential exceptions or additional factors. The reward pattern aligns with this condition in some cases but contradicts it in others, leaving uncertainty about whether other attributes (e.g., supplier_tier, data_access) might influence applicability. The rule remains tentatively valid but requires further validation.

## PR06-005

The L1 skill's rule for check A (Entity Identity) should apply regardless of onsite_service, as errors show it's expected to apply even when onsite_service is false. The correct condition must not depend on onsite_service, suggesting check A applies universally or under other attributes not captured by the current rule. The immediate reward is 1 when the check is applicable, even if onsite_service is false, aligning with the observed expected results in cases where the existing rule incorrectly predicted 0.

## PR06-006

Check B (Account ownership) is always required, as it consistently appears in all reviewed cases regardless of the application's public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). The finding depends on whether the applicant's entity ID matches the account owner's entity ID, though this relationship is not explicitly tied to any specific combination of the public attributes. All cases show that this check is applied, indicating it is universally mandatory under the organization's policy.

## PR06-007

Check C applies when settlement_channel is direct. Check F applies when onsite_service is true. Check E applies when data_access is personal or anonymous. Check A applies when data_access is personal or anonymous. Check B applies when data_access is personal or anonymous. Check D applies when settlement_channel is platform.

## PR06-008

Check D (Platform payment authorization) applies when the settlement_channel is 'platform', regardless of other attributes. This is consistently observed across all cases where the settlement_channel was set to 'platform', with no exceptions noted in the historical records.

## PR06-009

Check E (Data processing terms) applies when the supplier has personal data access, as all recorded cases where this check was applied had data_access set to 'personal'. The check verifies that purpose limitations, access controls, and deletion terms are present, and it was consistently marked as 'consistent' across different combinations of onsite_service, settlement_region, and supplier_tier, indicating that data_access being 'personal' is the sole determining factor for this check's applicability.

## PR06-010

Check F (Onsite staff credentials) applies whenever the supplier's profile indicates onsite_service is true, regardless of other attributes. This is supported by all 7 cases in the bucket where onsite_service is consistently true, and check F was inspected in every instance. The material_handle for check F is always 'M6', and findings depend on the qualification_valid field (e.g., 'onsite_qualification_invalid' when false, 'consistent' when true). The check is required by the policy whenever onsite_service is true, as seen in all cases with this configuration.
