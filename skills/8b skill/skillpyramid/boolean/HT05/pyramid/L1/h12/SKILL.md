---
name: ht-ht05-h12
description: |
  Selects Yunbo Hotel when the first true condition among a, b, c, d, e, f is condition b (train arrival), with no conflicting conditions overriding.
---

# HT-HT05-H12: Yunbo Hotel Selection

## Purpose
Selects Yunbo Hotel when the first true condition in the evaluation sequence is condition **b** (train intercity leg), with no higher-priority conditions (a, c, d, e, f) being true.

## When to Use
When evaluating hotel selection for a trip where the lead guest arrives via train (b = true) and no higher-priority conditions (a, c, d, e, f) are met.

## Inputs / Expected Context
- Conditions a, b, c, d, e, f evaluated via the condition-evaluation-process.
- Default hotel option for fallback.

## Workflow
[reuse skill: condition-evaluation-process | when: conditions a, b, c, d, e, f | provides: sequential condition check]

1. Evaluate conditions a, b, c, d, e, f in order using the condition-evaluation-process.
2. If **condition b** is the first true condition (i.e., a is false, and b is true before c, d, e, f), select **Yunbo Hotel**.
3. If all conditions are false, use the default hotel.

## Verification
Confirm that the condition-evaluation-process identifies **b** as the first true condition (with a = false and c, d, e, f = false), resulting in Yunbo Hotel selection.

## Constraints / Guardrails
- Conditions must follow the specified order (a → b → c → d → e → f).
- Overrides are not allowed; the first true condition determines the outcome.
- Default hotel is only used if all conditions are false.

## Output
The selected hotel, which is **Yunbo Hotel** when **b** is the first true condition, or the default hotel otherwise.
