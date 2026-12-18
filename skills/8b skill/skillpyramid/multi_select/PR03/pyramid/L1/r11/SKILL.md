---
name: multi-select-pr03-r11
description: |
  Supplier Application Check Applicability Rules with Check A reuse
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks are required for supplier applications based on attribute conditions while reusing Check A for entity identity verification.

## When to Use
When evaluating applicability of checks for supplier applications. Always requires Check A for entity identity verification.

## Inputs / Expected Context
- Application attributes: supplier_tier, settlement_channel, settlement_region, data_access, onsite_service
- Entity verification records
- Credential information

## Workflow
1. [reuse skill: check-a-entity-identity | when: Always required | provides: Entity identity verification]
2. For other checks:
   - Check B: When supplier_tier is premium
   - Check C: When settlement_channel is direct and data_access is personal
   - Check D: [Unresolved - requires additional inspection]
   - Check E: When data_access is personal
   - Check F: When onsite_service is true

## Verification
Confirm all required checks are applied based on attribute conditions. Check A must always be completed first.

## Constraints / Guardrails
- Check A must be applied unconditionally
- Other checks follow their specific attribute dependencies
- Cannot skip Check A even with defective findings

## Output
Applicability decisions for all checks with evidence IDs from inspections
