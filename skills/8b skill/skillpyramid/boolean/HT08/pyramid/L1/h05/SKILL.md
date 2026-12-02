---
name: HT-ht08-h05
description: |
  Hotel selector for instance H05 with condition-a reuse and first-true prioritization
---

# Hotel Selector for Instance H05

## Purpose
Determines hotel selection for instance H05 by prioritizing condition `a` (meeting before 09:00) and delegating condition evaluation to a shared reusable skill.

## When to Use
- For instance H05 with condition `a` evaluation
- When condition `a` is the first true condition in the sequence `a → b → c`

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that `a` is the first true condition in the evaluation order
- Exclusion of Songting Hotel for a-first-true scenarios (confirmed by feedback)

## Workflow
1. [reuse skill: condition-a-hotel-selector | when: condition a is true | provides: hotel selection for condition a]
2. If condition `a` is overridden by a later condition (e.g., `b` or `c`), defer to those conditions
3. If all conditions are false, use the default hotel (Hechuan)

## Verification
- Confirm the submitted label matches the hotel selected based on the first true condition
- Validate that `a` is evaluated before other conditions in the sequence
- Ensure Songting Hotel is excluded for a-first-true scenarios

## Constraints / Guardrails
- Cannot override condition `a` if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false
- Explicitly excludes Songting Hotel for a-first-true scenarios
