---
name: HT-ht09-h10
description: |
  Select Songting Hotel when condition a is true and e is true
---

# Select Songting Hotel for Early Meeting and First Visit

## Purpose
Determine when to select Songting Hotel based on specific condition combinations during business trip evaluation

## When to Use
When condition a (early meeting after check-in) is true AND condition e (first visit to destination) is true

## Inputs / Expected Context
- Business trip itinerary with evaluated conditions a-f
- [reuse skill: evaluate-conditions-select-hotel | when: condition evaluation | provides: hotel selection logic]
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. Evaluate condition a (meeting starts before 09:00 after check-in)
2. Evaluate condition e (first visit to destination city)
3. If both a and e are true:
   a. Map to Songting Hotel
   b. Use [reuse skill: evaluate-conditions-select-hotel] to confirm selection
4. If either condition is false, let the shared evaluation logic handle selection

## Verification
- Confirm conditions a and e were correctly evaluated
- Verify Songting Hotel is selected only when both a and e are true
- Ensure shared evaluation logic is properly referenced

## Constraints / Guardrails
- Only applies when both a and e are explicitly true
- Does not override earlier conditions in evaluation sequence
- Must use shared evaluation logic for final selection

## Output
Songting Hotel when conditions a and e are both true, otherwise let shared logic decide
