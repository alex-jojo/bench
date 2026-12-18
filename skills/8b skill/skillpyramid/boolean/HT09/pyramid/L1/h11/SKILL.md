---
name: HT-ht09-h11
description: |
  Selects Songting Hotel when condition **a** is true, delegating condition evaluation to a shared logic module.
---

# Hotel Selector for Condition a

## Purpose
Selects Songting Hotel when condition **a** (meeting before 09:00 on check-in day) is true, using shared condition-evaluation logic.

## When to Use
When evaluating trip itineraries where a meeting starts strictly before 09:00 on the day after check-in.

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Hotel mapping rules for each condition (specifically, **a → Songting Hotel**)

## Workflow
[reuse skill: condition-to-hotel-selector | when: conditions a/b/c are evaluated | provides: sequential condition-checking]
1. Evaluate conditions a, b, and c in order using the shared selector.
2. If condition **a** is true, select **Songting Hotel** (mapped to condition a).

## Verification
Confirm **Songting Hotel** is selected when condition **a** is true, and other conditions are evaluated in sequence.

## Constraints / Guardrails
- Only condition **a** is explicitly mapped to **Songting Hotel** in this skill.
- Shared logic ensures strict condition order: a → b → c.
- Assumes other conditions (b, c) are handled by other skills or default logic.

## Output
**Songting Hotel** when condition **a** is true; otherwise, result of shared logic evaluation.
