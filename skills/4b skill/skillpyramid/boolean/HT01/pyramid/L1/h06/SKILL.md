---
name: HT-ht01-h06
description: |
  Select hotel based on conditions a, b, c, d, e, f in order, with reuse of select-yunbo-on-train for train arrivals.
---

# Hotel Selection Based on Conditions

## Purpose
Select the appropriate hotel based on the evaluation of conditions a, b, c, d, e, f in sequence, with a specific reuse for train arrivals.

## When to Use
When evaluating hotel selection based on the lead guest's intercity leg, arrival time, and other criteria.

## Inputs / Expected Context
- Condition a: meeting time before 09:00 on the morning after check-in
- Condition b: train arrival (high-speed or conventional)
- Condition c: at least three consecutive nights
- Condition d: arrival at or after 22:00 on check-in date
- Condition e: first visit to destination
- Condition f: at least two people on trip

## Workflow
[reuse skill: HT-ht01-h03 | when: condition a is true | provides: Yunbo Hotel]  
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]  
[reuse skill: HT-ht01-h16 | when: condition c is true | provides: Yunbo Hotel]  
[reuse skill: HT-ht01-h03 | when: condition d is true | provides: Yunbo Hotel]  
[reuse skill: HT-ht01-h03 | when: condition e is true | provides: Yunbo Hotel]  
[reuse skill: HT-ht01-h03 | when: condition f is true | provides: Yunbo Hotel]  

## Verification
Confirm that the first true condition (a, b, c, d, e, or f) is met and the corresponding hotel is selected. Ensure the reuse references are correctly applied based on condition evaluations.

## Constraints / Guardrails
- Conditions are evaluated in order (a → b → c → d → e → f).
- Reuse references override local logic when their conditions are met.
- Assumes no conflicting rules from other conditions.

## Output
Yunbo Hotel
