---
name: HT-ht06-h01
description: |
  Determines the required hotel based on trip conditions, delegating condition evaluation to a shared atomic skill
---

# Hotel Selection with Condition Evaluation

## Purpose
Selects the appropriate hotel for a business trip by evaluating conditions in sequence and applying task-specific hotel mappings.

## When to Use
When determining the required hotel for a trip with specific conditions affecting selection.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel
- Task-specific hotel mappings for conditions

## Workflow
[reuse skill: condition-evaluation | when: conditions need evaluation | provides: ordered condition checks]

1. Evaluate conditions in sequence using the shared condition-evaluation skill
2. Apply task-specific hotel mappings based on the first true condition
3. If all conditions are false, use the default hotel option (Songting Hotel)

## Verification
Confirm the selected hotel matches the first true condition's mapping in the task-specific rules.

## Constraints / Guardrails
- Condition evaluation order is strictly enforced (a → b → c → d → e → f)
- Task-specific hotel mappings must be defined for all conditions
- Default option is only used when all conditions are false

## Output
The hotel selected based on the first true condition and task-specific mappings
