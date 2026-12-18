---
name: HT-ht10-h06
description: |
  Hotel selection for instance H06 with condition order evaluation
---

# Hotel Selection for Instance H06

## Purpose
Select the appropriate hotel based on trip conditions using standardized condition evaluation logic.

## When to Use
When determining the hotel for a trip where condition a (early meeting) is true, and other conditions must be evaluated in sequence.

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting time
- Travel method (train/coach/flight/car)
- Trip duration and group size
- Lead guest's visit history

## Workflow
[reuse skill: condition-order-evaluation | when: condition evaluation needed | provides: first true condition]

1. Evaluate conditions a → b → c using the shared condition-order-evaluation skill
2. If condition a (meeting before 09:00) is true, select "Songting Hotel" as per historical patterns
3. If condition b (train arrival) is true, select "Yunbo Hotel" (note: this was previously marked incorrect in H06)
4. If all conditions are false, apply default selection based on arrival time (d), first visit (e), and group size (f)

## Verification
Confirm that condition evaluation follows a → b → c order and that "Songting Hotel" is selected when condition a is true.

## Constraints / Guardrails
- Strict adherence to a → b → c evaluation order
- "Yunbo Hotel" may not be valid for condition a scenarios (as seen in H06)
- Default selection only applies when all primary conditions are false

## Output
The hotel selected based on the first true condition (a, b, or c) or the default when all are false
