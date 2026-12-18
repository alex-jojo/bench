---
name: multi-select-pr05-r03
description: |
  Supplier Application Check Applicability Rules with attribute-based determination
---

# Supplier Application Check Applicability Rules

## Purpose
Selects applicable checks for supplier applications using a reusable attribute-based determination skill

## When to Use
- When evaluating check requirements for a supplier application
- When determining which checks to inspect based on attribute combinations

## Inputs / Expected Context
- settlement_channel (platform/direct)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
1. [reuse skill: attribute-based-check-applicability | when: attributes are available | provides: applicable check list]
2. For each applicable check from the shared skill:
   - Use `inspect(application_id, check_id)` to verify requirements
   - Prioritize checks with confirmed rules (e.g., C, E)
3. Collect findings and evidence IDs from successful inspections
4. Submit report with:
   - All applicable checks
   - Findings from inspections
   - Decision (approve/request_changes) based on defectiveness

## Verification
- Confirm checks are selected via the shared skill's attribute evaluation
- Ensure no checks are included that don't match defined conditions

## Constraints / Guardrails
- Only uses the five public attributes
- Does not include task-specific logic
- Follows the policy of at most two attribute dependencies per check

## Output
- List of applicable checks with evidence IDs
- Decision to approve or request changes based on findings
