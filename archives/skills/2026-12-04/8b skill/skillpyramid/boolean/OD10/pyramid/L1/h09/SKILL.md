---
name: od10-h09
description: |
  Apply promotion logic for instance h09 using sequential condition evaluation
---

# Apply Promotion Logic for Instance H09

## Purpose
Determine the promotion for an order based on specific condition combinations and default fallback using a shared sequential evaluation process.

## When to Use
When handling an order that meets a first-time customer (a), app placement (c), store-brand item (e), and weekend placement (f), but lacks membership (¬b) and subtotal ≥200 (¬d).

## Inputs / Expected Context
- Three ordered conditions using facts a, b, c, d, e, f exactly once
- Default promotion "No promotion"
- Order facts: a=true, c=true, e=true, f=true, b=false, d=false

## Workflow
[reuse skill: evaluate-conditions-sequentially | when: conditions are ordered and mutually exclusive | provides: sequential promotion evaluation]
1. Evaluate conditions in specified order using the shared condition evaluation process
2. Conditions must collectively use all six facts (a–f) exactly once
3. If any condition evaluates to true, apply its associated promotion
4. If all conditions are false, default to "No promotion"

## Verification
- Confirm "No promotion" is selected when all conditions are false
- Validate conditions exclude false facts (b, d) while including true ones (a, c, e, f)

## Constraints / Guardrails
- Conditions must be explicitly ordered and mutually exclusive
- Each condition must map to a unique promotion
- Default must be specified for all condition combinations
- Conditions must follow the shared sequential evaluation framework

## Output
The promotion label determined by the first true condition or the default "No promotion"
