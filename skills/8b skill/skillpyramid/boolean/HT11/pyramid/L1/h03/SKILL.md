---
name: HT-ht11-h03
description: |
  Selects hotel based on condition evaluation order and default fallback
---

# Hotel Selection with Default Fallback

## Purpose
Selects a hotel using the condition evaluation order and applies a default when all conditions are false.

## When to Use
When all three conditions (a, b, c) are false and a default hotel selection is required.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Hotel selection criteria based on condition evaluation
- Confirmation that all conditions (a, b, c) are false

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions a, b, c are checked | provides: strict evaluation sequence]
2. If any condition (a, b, c) is true, use the corresponding hotel selection
3. If all conditions are false, apply the default hotel selection
4. Avoid "Qinglan Hotel" when lead guest is solo (f false), has visited before (e false), arrives by flight (b false), and stays for fewer than three nights (c false)

## Verification
Confirm the hotel selection aligns with the first true condition in the evaluation sequence or the default fallback.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c)
- Default selection only applies when all three conditions are false
- No condition can override the evaluation sequence

## Output
The hotel selected based on the first true condition in the evaluation sequence or the default fallback
