---
name: multi-select-pr04-r03-reused
description: |
  Determine check applicability by reusing attribute-based rules from a shared skill
---

# Supplier Application Check Applicability

## Purpose
Identify applicable checks for supplier applications by reusing standardized attribute-based rules from a canonical skill.

## When to Use
- When evaluating check applicability for a supplier application
- When determining which checks to inspect based on attribute values

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
[reuse skill: check-applicability-attribute-rules | when: attributes are available | provides: check applicability rules]

1. **Inspect checks based on attribute conditions**  
   - Use the shared skill's defined rules for all checks (A-F)  
   - Follow the workflow in `check-applicability-attribute-rules` for attribute-based decisions

2. **Submit report**:  
   - Include only applicable checks with their findings and evidence IDs  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`

## Verification
- Confirm attribute values match defined conditions in the shared skill
- Validate that only applicable checks are inspected
- Ensure findings align with attribute-based rules from the shared skill

## Constraints / Guardrails
- Delegates to a canonical skill for attribute-based applicability decisions
- Preserves all workflow constraints from the original skill
- No standalone attribute rules are reimplemented

## Output
- List of applicable checks with evidence IDs from the shared skill
- Findings for each applicable check based on attribute conditions
