---
name: ht-ht09-h16
description: |
  Selects a hotel using shared condition evaluation logic with a specific exclusion for Songting when condition `a` is true.
---

# Hotel Selector for Condition a with Songting Exclusion

## Purpose
Selects a hotel by evaluating conditions in sequence, prioritizing condition `a` when true, and explicitly excluding Songting for this scenario.

## When to Use
When conditions a, b, c must be evaluated sequentially to determine a hotel selection, with a specific exclusion of Songting for condition `a`.

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Hotel mapping rules for each condition (including Songting exclusion for condition `a`)

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: conditions a, b, c | provides: prioritized hotel selection]
2. If condition `a` is true and the selected hotel is Songting, select a hotel other than Songting (e.g., Qinglan, Yunbo, or Hechuan).
3. Return the selected hotel from step 1 or step 2.

## Verification
Confirm the selected hotel matches the first true condition's mapping or the default logic, ensuring Songting is excluded for condition `a`.

## Constraints / Guardrails
- Conditions must be evaluated in the strict order: a → b → c.
- Default logic is only used when all three conditions are false.
- Explicitly excludes Songting for condition `a` based on historical feedback.

## Output
The hotel selected based on the first true condition or default logic, with condition `a` mapped to a hotel other than Songting.
