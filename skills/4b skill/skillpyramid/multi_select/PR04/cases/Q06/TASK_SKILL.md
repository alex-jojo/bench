# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the profile attributes: data_access=none, settlement_channel=platform, settlement_region=domestic, onsite_service=false, supplier_tier=standard.

## Possible Strategies
1. Inspect checks A (Entity Identity) and D (Platform Payment Authorization) based on the profile attributes.
2. Use the retrieved skills to determine applicability and findings.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required regardless of attributes. The applicant's name matches the credential name.
- **Check D (Platform Payment Authorization)**: Required when settlement_channel is "platform". The application's channel is "platform".
- **Check B (Account Ownership)**: Not required in this case as supplier_tier is "standard" (not "premium").
- **Check E (Data Processing Terms)**: Not required as data_access is "none" (not "anonymous" or "personal").
- **Checks C and F**: Not required as settlement_channel is "platform" (not "direct") and onsite_service is "false".

## Execution Checklist
1. **Inspect Check A**: Verify entity identity consistency.
2. **Inspect Check D**: Confirm platform payment authorization validity.
3. **Submit Report**: Include findings from applicable checks and decide on approval or request changes.

## Cautions
- Ensure checks are only performed if they depend on the given attributes.
- Avoid assuming checks are required based on names alone.
- Complete all applicable checks even if a defect is found.

Current observations and environment feedback always override this skill.