# Supplier Application Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application checks based on public attributes and fixed review policy to determine applicability and submit findings.

## Possible Strategies
1. Map each check to relevant attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Validate check conditions against current profile.
3. Submit report with findings and decision.

## Retrieved Lessons
- **Check D (Platform Payment Authorization)**: Applicable if `settlement_channel = "platform"`. Current profile: `settlement_channel = "platform"`, so applicable.
- **Check E (Data Processing Terms)**: Applicable if `data_access ≠ "none"`. Current profile: `data_access = "anonymous"`, so applicable.
- **Check F (Onsite Staff Credentials)**: Applicable if `onsite_service = true`. Current profile: `onsite_service = true`, so applicable.

## Execution Checklist
1. **Inspect Check D**: Verify platform payment authorization.
2. **Inspect Check E**: Confirm data processing terms are present.
3. **Inspect Check F**: Validate onsite staff credentials.

## Cautions
- Ensure checks are evaluated against exactly two attributes per check.
- Avoid assuming check requirements beyond attribute definitions.
- Unresolved checks (e.g., Check C) require further evidence.

Current observations and environment feedback always override this skill.