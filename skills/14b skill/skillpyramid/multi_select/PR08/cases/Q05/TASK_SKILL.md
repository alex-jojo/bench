# Supplier Application Review Policy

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
5. Submit report with findings for all applicable checks

## Retrieved Lessons
- conditional-supplier-check-application: Attribute-based check applicability determination
- multi-select-pr08-r20: Supplier tier and settlement channel impact on check requirements
- multi-select-pr08-r18: Data access and onsite service influence on required checks
- multi-select-pr08-r05: Direct settlement documents (C) required when settlement_channel is direct
- multi-select-pr08-r19: Onsite staff credentials (F) required when onsite_service is true

## Execution Checklist
1. Identify applicable checks based on attributes:
   - Check C (settlement_channel: direct)
   - Check F (onsite_service: true)
   - Check B (supplier_tier: premium)
   - Check A (always required, but unresolved)
   - Check E (data_access: none - may be inapplicable)
2. Execute inspections for each applicable check using `inspect(application_id, check_id)`
3. Compile findings with evidence IDs from inspections
4. Submit report with:
   - All applicable checks (C, F, B, A)
   - Findings and evidence IDs
   - Decision: approve if all findings are consistent, request_changes if any defective finding

## Cautions
- Check A and B applicability may vary between supplier tiers
- Material defects may still require inspection even if check is inapplicable
- Budget constraints require efficient check prioritization
- Check E may be inapplicable when data_access is none
- Check D is not applicable for current settlement_channel (direct)

Current observations and environment feedback always override this skill.