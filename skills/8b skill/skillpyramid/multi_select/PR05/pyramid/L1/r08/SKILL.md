---
name: multi-select-pr05-r08
description: |
  Supplier Application Review Rules with attribute-based check applicability using shared determination skill
---

# Supplier Application Review Rules

## Purpose
Selects applicable checks for supplier applications using a reusable attribute-based determination system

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
1. [reuse skill: attribute-based-check-applicability | when: attribute values are available | provides: applicable check list]
2. Inspect all applicable checks from the determination result
3. Collect findings and evidence IDs from inspections
4. Submit report with all applicable checks and decision

## Verification
- Confirm checks are selected using the shared determination skill
- Ensure no checks are included that don't match defined conditions

## Constraints / Guardrails
- Depends on the attribute-based-check-applicability skill for applicability determination
- Follows the policy of at most two attribute dependencies per check
- Maintains original decision logic for approval/request_changes

## Output
- List of applicable checks with evidence IDs
- Decision to approve or request changes based on findings
