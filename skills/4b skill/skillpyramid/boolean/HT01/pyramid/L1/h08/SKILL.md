---
name: HT-ht01-h08
description: |
  Select hotel based on conditions a, b, c, d, e, f. Prioritizes condition b (train arrival) when applicable.
---

# Hotel Selection Based on Conditions

## Purpose
Select hotel based on priority conditions a, b, c, d, e, f. Uses a reusable train arrival rule when applicable.

## When to Use
When evaluating hotel selection for a business trip itinerary with multiple conditions.

## Inputs / Expected Context
- Conditions a, b, c, d, e, f (truth values)
- Itinerary details (check-in date, meeting time, arrival time, etc.)

## Workflow
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]  
If condition b is false:  
  [reuse skill: HT-ht01-h03 | when: condition a is true | provides: Hechuan Hotel]  
  If condition a is false:  
    [reuse skill: HT-ht01-h16 | when: condition d is true | provides: Qinglan Hotel]  
    If condition d is false:  
      [reuse skill: HT-ht01-h03 | when: condition c is true | provides: Yunbo Hotel]  
      If condition c is false:  
        [reuse skill: HT-ht01-h03 | when: condition e is true | provides: Songting Hotel]  
        If condition e is false:  
          [reuse skill: HT-ht01-h03 | when: condition f is true | provides: Hechuan Hotel]

## Verification
Confirm condition b is true for Yunbo Hotel. If not, verify condition a, d, c, e, or f as per priority.

## Constraints / Guardrails
- Prioritizes condition b (train arrival) over other conditions.
- Overrides previous conditions when applicable.
- Assumes no conflicting rules from other conditions.

## Output
Yunbo Hotel (when condition b is true), or hotel selected based on next applicable condition.
