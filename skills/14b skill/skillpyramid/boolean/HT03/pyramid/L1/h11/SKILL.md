---
name: HT-ht03-h11
description: |
  Select **Yunbo Hotel** when conditions **d = true**, **e = false**, and **f = true** are the first matching conditions in the evaluation sequence, using shared condition evaluation logic.
---

# Condition Mapping for Yunbo Hotel

## Purpose
Select **Yunbo Hotel** when conditions **d = true**, **e = false**, and **f = true** are the first true conditions in the ordered evaluation sequence, using shared condition evaluation logic.

## When to Use
When the lead guest arrives after 22:00 on the check-in date (d = true), is not a first-time visitor (e = false), and the trip includes at least two travelers (f = true), and these are the first true conditions in the evaluation order.

## Inputs / Expected Context
- Business trip itinerary with explicit values for conditions a-f.
- [reuse skill: condition-evaluation-for-hotel-selection | when: sequential condition check | provides: hotel selection based on first true condition]

## Workflow
1. [reuse skill: condition-evaluation-for-hotel-selection | when: sequential condition check | provides: hotel selection based on first true condition]
2. If the shared evaluation identifies **d = true**, **e = false**, and **f = true** as the first applicable conditions, select **Yunbo Hotel**.
3. If no conditions match, apply the default hotel selection via the shared evaluation.

## Verification
- Confirm the shared evaluation was used in the correct order (a → b → c → d → e → f).
- Verify that **d = true**, **e = false**, and **f = true** were the first matching conditions triggering Yunbo Hotel.

## Constraints / Guardrails
- Only applies when **d = true**, **e = false**, and **f = true** are the first true conditions in the evaluation sequence.
- The shared evaluation must be used strictly as defined.

## Output
**Yunbo Hotel** if conditions **d = true**, **e = false**, and **f = true** are the first true conditions; otherwise, the hotel selected by the shared evaluation or default.
