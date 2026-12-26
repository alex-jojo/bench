# Supplier Application Review with Conditional Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply supplier review checks conditionally based on public attributes (settlement_channel, data_access, onsite_service) with attribute-specific triggers for checks (C/D for settlement_channel, E for data_access, F for onsite_service) and unresolved cases for checks A/B requiring further validation

## Possible Strategies
1. Evaluate settlement_channel: apply check D (platform payment authorization) for platform
2. Evaluate data_access: apply check E (data processing terms) for anonymous
3. Evaluate onsite_service: apply check F (onsite staff credentials) for true
4. Always apply checks A (entity identity) and B (account ownership) pending validation
5. Submit report with findings for all applicable checks

## Retrieved Lessons
- **conditional-supplier-check-application**: Attribute-based check triggers (settlement_channel, data_access, onsite_service)
- **multi-select-pr08-r19**: Report submission workflow with evidence IDs and decision logic
- **multi-select-pr08-r15**: Overseas/standard tier handling and always-required checks

## Execution Checklist
1. **Inspect Check A (Entity identity)**: Always required, regardless of attributes
2. **Inspect Check B (Account ownership)**: Required when onsite_service is true
3. **Inspect Check D (Platform payment authorization)**: Required when settlement_channel is platform
4. **Inspect Check E (Data processing terms)**: Required when data_access is anonymous
5. **Inspect Check F (Onsite staff credentials)**: Required when onsite_service is true
6. **Submit report** with findings and evidence IDs from inspections
   - Use `request_changes` if any finding is defective (e.g., onsite_qualification_invalid)
   - Use `approve` if all findings are consistent

## Cautions
- Ensure check applicability is determined solely by attributes, not material content
- Avoid duplicate checks (e.g., Check B and F both triggered by onsite_service)
- Respect 12-call budget limit by inspecting only applicable checks
- Verify Check A/B applicability may require additional validation beyond current attributes

Current observations and environment feedback always override this skill.