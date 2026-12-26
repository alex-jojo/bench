---
name: HT-ht08-h17
description: |
  **Skill Induction for Instance H17 with Condition A Check**
---

# Skill Induction for Instance H17 with Condition A Check

## Purpose
Determine hotel selection for instance H17 by evaluating conditions related to travel method, stay duration, and visit status while delegating condition a evaluation to a shared reusable skill.

## When to Use
When processing a business trip itinerary for a lead guest arriving by train, staying ≥3 nights, and making their first visit to the destination city.

## Inputs / Expected Context
- Lead guest's intercity travel method (train)
- Stay duration (≥3 nights)
- First visit status (true)
- Meeting start time (after 09:00)
- Hotel arrival time (before 22:00)
- Travel party size (single traveler)

## Workflow
1. [reuse skill: evaluate-condition-a-check | when: meeting time check | provides: condition a result]
2. Confirm condition a status (false in this case)
3. Evaluate ordered conditions:
   - Check if condition b (train arrival) is true
   - If false, check condition c (≥3 nights)
   - If false, check condition e (first visit)
4. Select hotel based on first true condition
5. Verify against historical submission feedback to avoid incorrect mappings

## Verification
Ensure condition a is evaluated first using local time at the destination. Confirm the selected hotel aligns with the correct condition trigger (c or e in this case).

## Constraints / Guardrails
- Condition a must be evaluated before other conditions
- Train arrival (b) should be prioritized before c or e if applicable
- Default hotel selection is not triggered in this case
- Single-traveler status (f = false) does not affect condition evaluation

## Output
Hotel selection result (Yunbo Hotel was incorrect in this case; verify correct mapping for conditions c or e)
