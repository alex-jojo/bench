---
name: ht-ht09-h15
description: |
  Skill Induction for H15 with condition-to-hotel selector
---

# Skill Induction for H15

## Purpose
Selects a hotel based on sequential condition evaluation using the shared condition-to-hotel-selector logic.

## When to Use
When conditions a, b, c must be evaluated sequentially to determine a hotel selection for H15-specific scenarios.

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Hotel mapping rules for this skill's context

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: conditions a, b, c are evaluated | provides: hotel selection based on first true condition]
2. For condition **a**, map to **Hechuan Hotel**.
3. For condition **b**, map to **Songting Hotel**.
4. For condition **c**, map to **Qinglan Hotel**.
5. If all conditions are false, use the default **Yunbo Hotel**.

## Verification
Confirm the selected hotel matches the first true condition's mapping or the default logic.

## Constraints / Guardrails
- Conditions must be evaluated in the strict order: a → b → c.
- Default logic is only used when all three conditions are false.
- Hotel mappings are specific to this skill's context.

## Output
The hotel selected based on the first true condition or default logic.
