---
name: ht-ht09-h13
description: |
  Selects a hotel using shared condition evaluation logic with specific mappings for this instance.
---

# HT-ht09-h13 Hotel Selector

## Purpose
Selects a hotel by evaluating conditions a, b, c through shared logic with specific mappings for this instance.

## When to Use
When conditions a, b, c must be evaluated sequentially to determine a hotel selection, with this instance's specific mappings.

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Feedback indicating "Yunbo Hotel" is incorrect when condition a is true

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: conditions a, b, c | provides: first true condition's hotel mapping]
2. If condition a is true, select **Songting Hotel** (feedback rules out "Yunbo Hotel" for this scenario).
3. If condition b is true, select **Hechuan Hotel**.
4. If condition c is true, select **Qinglan Hotel**.
5. If all conditions are false, apply default selection logic (e.g., "Yunbo Hotel").

## Verification
Confirm the selected hotel matches the first true condition's mapping or the default logic, ensuring "Yunbo Hotel" is excluded when condition a is true.

## Constraints / Guardrails
- Conditions must be evaluated in the strict order: a → b → c.
- Default logic is only used when all three conditions are false.
- "Yunbo Hotel" is explicitly excluded when condition a is true due to feedback.

## Output
The hotel selected based on the first true condition or default logic, with "Yunbo Hotel" excluded for condition a.
