---
name: condition-order-hotel-mapping
description: |
  Maps conditions a, b, c to specific hotels in priority order, with a default fallback.
---

# Condition-Order Hotel Mapping with Priority Rules

## Purpose
Defines the hotel selection logic based on conditions a (early meeting), b (train arrival), c (consecutive nights), and a default. Conditions are evaluated in order: a → b → c → default.

## When to Use
- When selecting a hotel for a business trip with conditions a, b, c, or default.
- When the first true condition among a, b, c dictates the hotel choice.

## Inputs / Expected Context
- Condition status: a (meeting before 09:00), b (train arrival), c (three consecutive nights), d (arrival after 22:00), e (first visit), f (multiple travelers).
- Hotel options: Songting, Yunbo, Hechuan, Qinglan.
- Evaluation order: a → b → c → default.

## Workflow
1. **Condition a (meeting before 09:00):** If true, select **Qinglan Hotel** (confirmed by H05, H10).
2. **Condition b (train arrival):** If a is false, check b. If true, select **Yunbo Hotel** (confirmed by H03, H16).
3. **Condition c (three consecutive nights):** If b is false, check c. If true, select **Hechuan Hotel** (confirmed by H15, H20).
4. **Default:** If all conditions a, b, c are false, select **Qinglan Hotel** (confirmed by H12, H14).

## Verification
- Confirm the first true condition's hotel mapping matches the submitted label.
- Validate that the evaluation order (a → b → c → default) is strictly followed.
- Ensure the default is used only when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in the fixed order: **a → b → c → default**.
- Hotel mappings are determined by this skill and are consistent across instances.
- The default selection is **Qinglan Hotel** unless overridden by a higher-priority condition.

## Output
- The hotel selected based on the first true condition (a, b, c) or the default.
