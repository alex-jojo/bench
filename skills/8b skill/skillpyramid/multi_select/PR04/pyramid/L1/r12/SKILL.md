---
name: multi-select-pr04-r12
description: |
  Supplier Application Check Applicability Rules with Reuse
---

# Supplier Application Check Applicability Rules with Reuse

## Purpose
Determine applicable checks for supplier applications by reusing attribute-based applicability rules from a shared skill.

## When to Use
- When evaluating check applicability for a supplier application
- When determining which checks to inspect based on attribute values

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
1. **Reuse applicability rules**:  
   ```text
   [reuse skill: check-applicability-attribute-rules | when: evaluating check applicability | provides: attribute-based check rules]
   ```
   - Delegate applicability determination to the shared skill.  
   - Inspect all checks identified as applicable by the shared skill.  
   - Submit report with findings and evidence IDs from inspections.  
   - Use `request_changes` if any finding is defective.  

2. **Submit report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Final decision depends on findings, not applicability.  

## Verification
- Confirm attribute values are evaluated against shared rules
- Validate that only applicable checks are inspected
- Ensure findings align with attribute-based rules from the shared skill

## Constraints / Guardrails
- Relies on shared skill for attribute-based applicability determination
- No attribute dependencies for Check A (always applicable)
- Rules are derived from observed rewards (1 = applies, 0 = does not apply)

## Output
- List of applicable checks with evidence IDs
- Findings for each applicable check
