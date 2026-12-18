---
name: multi-select-pr04-r19
description: |
  Supplier Application Check Applicability Rules with Reuse
---

# Supplier Application Check Applicability Rules with Reuse

## Purpose
Determine applicable checks for supplier applications by delegating to attribute-based rules.

## When to Use
- When evaluating check applicability using attribute-based rules from the shared skill
- When determining which checks to inspect based on application attributes

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
1. **Delegate to shared skill**: Use [reuse skill: check-applicability-attribute-rules | when: `data_access == "personal"` or `applicant_name == credential_name` or `applicant_entity_id != account_owner_entity_id` | provides: Attribute-based check applicability rules] to determine applicable checks.
2. **Inspect applicable checks** based on the shared skill's rules.
3. **Submit a report** with findings and evidence IDs for all applicable checks.
   - If any finding is defective, use `request_changes`.
   - If all findings are consistent, use `approve`.

## Verification
- Confirm attribute values match defined conditions
- Validate that only applicable checks are inspected
- Ensure findings align with attribute-based rules

## Constraints / Guardrails
- Each check depends on at most two attributes
- No attribute dependencies for Check A
- Rules are derived from observed rewards (1 = applies, 0 = does not apply)

## Output
- List of applicable checks with evidence IDs
- Findings for each applicable check
