---
name: HT-ht09-h12
description: |
  **Skill:**
---

# Business Trip Hotel Selection for HT-ht09-h12

## Purpose
Select the appropriate hotel for a business trip based on specific condition mappings, reusing a shared evaluation mechanism.

## When to Use
When processing a business trip itinerary for HT-ht09-h12 where the lead guest arrives by train and has a 3+ night stay.

## Inputs / Expected Context
- Business trip itinerary with evaluated conditions (a-f)
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Predefined condition-hotel mappings for this instance

## Workflow
1. Define the three ordered conditions for this instance:
   - Condition 1: b (train arrival) AND c (3+ nights) → Yunbo Hotel
   - Condition 2: e (first visit) AND d (arrival after 22:00) → Hechuan Hotel
   - Condition 3: a (meeting before 09:00) AND f (2+ people) → Qinglan Hotel
2. [reuse skill: evaluate-conditions-select-hotel | when: condition evaluation | provides: hotel selection]
3. If no conditions match, default to Songting Hotel

## Verification
- Confirm conditions are evaluated in the correct order
- Verify the first true condition matches the defined mapping
- Ensure the selected hotel aligns with the evaluation result

## Constraints / Guardrails
- Conditions must follow the task structure (a → b → c → d → e → f)
- Hotel mappings are specific to this instance
- Default hotel is used only when all conditions are false

## Output
The hotel selected based on the first true condition in the evaluation sequence
