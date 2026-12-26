---
name: HT-ht09-h18
description: |
  **Provisional Skill for Instance H18**
---

# Provisional Skill for Instance H18

## Purpose
Define the hotel selection rule for condition c (three consecutive nights) and delegate evaluation to the shared condition evaluator.

## When to Use
When the booking covers at least three consecutive nights (condition c = true), this rule maps to Hechuan Hotel.

## Inputs / Expected Context
- A business trip itinerary with condition c evaluated as true
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Predefined condition evaluation order (a → b → c → d → e → f)

## Workflow
1. Check if condition c (three consecutive nights) is true
2. If true, [reuse skill: evaluate-conditions-select-hotel | when: condition c is true | provides: hotel selection based on condition mapping]
3. The shared evaluator will select Hechuan Hotel as the result for this condition

## Verification
- Confirm condition c is true based on the trip itinerary
- Verify the shared evaluator correctly maps condition c to Hechuan Hotel
- Ensure no other conditions are evaluated after c is triggered

## Constraints / Guardrails
- Only applies when condition c is explicitly true
- Does not override other condition mappings defined in other skills
- Relies on the shared evaluator's predefined condition evaluation order

## Output
Hechuan Hotel, selected when condition c (three consecutive nights) is true
