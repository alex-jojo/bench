# Supplier Check Application Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply supplier review checks conditionally based on public attributes (settlement_channel, data_access, onsite_service) with attribute-specific triggers for checks (C/D for settlement_channel, E for data_access, F for onsite_service) and unresolved cases for checks A/B requiring further validation

## Possible Strategies
1. Evaluate settlement_channel:
   - If "direct", apply check C (direct settlement documents)
   - If "platform", apply check D (platform payment authorization)
2. Evaluate data_access:
   - If "personal" or "anonymous", apply check E (data processing terms)
3. Evaluate onsite_service:
   - If true, apply check F (onsite staff credentials)
4. Always apply checks A (entity identity) and B (account ownership) pending validation

## Retrieved Lessons
- **conditional-supplier-check-application**: Attribute-based check triggering logic
- **multi-select-pr08-r19**: Domestic/platform settlement handling patterns
- **multi-select-pr08-r20**: Onsite_service validation patterns

## Execution Checklist
1. Identify attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
2. Apply checks based on attribute conditions:
   - Check D (platform payment authorization) when settlement_channel is platform
   - Check F (onsite staff credentials) when onsite_service is true
   - Check B (account ownership) when onsite_service is true
   - Check A (entity identity) always pending validation
3. Execute `inspect(application_id, check_id)` for each applicable check
4. Compile findings and evidence IDs from inspections
5. Submit report with:
   - All applicable checks (A, B, D, F)
   - Decision: `approve` if all findings are consistent, `request_changes` if any finding is defective

## Cautions
- Check A (entity identity) requires further validation for attribute dependencies
- Check B (account ownership) requires further validation for attribute dependencies
- No check should be applied without proper attribute verification
- Always maintain separate records for unresolved checks A/B

Current observations and environment feedback always override this skill.