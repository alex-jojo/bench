---
name: HT-ht11-h14
description: |
  Selects Hechuan Hotel when condition `a` is true using the condition evaluation order
---

# Hotel Selection for Condition `a`

## Purpose
Selects **Hechuan Hotel** when condition `a` (meeting before 09:00 on the day after check-in) is true, using the standardized condition evaluation order.

## When to Use
When condition `a` is explicitly true and no higher-priority conditions (e.g., `b` or `c`) are applicable.

## Inputs / Expected Context
- Trip itinerary with condition `a` evaluated as true
- Hotel selection criteria based on condition evaluation order

## Workflow
1. [reuse skill: condition-evaluation-order | when: condition `a` is true | provides: ordered condition check]
2. If condition `a` is the first true condition in the evaluation sequence:
   - Select **Hechuan Hotel** as the required contract hotel

## Verification
Confirm the hotel selection aligns with the condition evaluation order and matches the observed outcome for H14.

## Constraints / Guardrails
- Only applies when `a` is true and no higher-priority conditions override it
- Relies on the condition-evaluation-order skill for strict condition prioritization

## Output
**Hechuan Hotel** as the selected contract hotel when condition `a` is true
