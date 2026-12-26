---
name: HT-ht09-h05
description: |
  **Provisional Skill for Instance H05** with condition evaluation delegation
---

# Provisional Skill for Instance H05

## Purpose
Select the appropriate hotel by delegating condition evaluation to a shared atomic capability and applying instance-specific hotel mapping rules.

## When to Use
When evaluating hotel selection for a business trip with specific constraints related to arrival time, visit status, and travel mode.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Hotel selection rules mapped to condition identifiers
- Reuse reference to evaluate-first-true-condition-for-hotel-selection

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation | provides: first true condition identifier]
2. If the evaluation returns "default" (all prior conditions false), select **Songting Hotel**
3. For other condition identifiers, apply instance-specific hotel mapping rules (not shown in this excerpt)

## Verification
Confirm that the shared condition evaluation returns the correct identifier and that the hotel selection matches the instance's mapping logic for that identifier.

## Constraints / Guardrails
- Requires complete condition set (a-f) to be available
- Hotel mapping rules are instance-specific and not shown in this skill
- Default mapping to Songting Hotel is explicitly defined in this skill

## Output
The selected hotel name based on condition evaluation and instance-specific mapping rules
