---
name: HT-ht07-h11
description: |
  Excludes Songting Hotel when conditions b and c are true, using the standardized condition evaluation process.
---

# Hotel Selection with Condition Constraints

## Purpose
Selects a hotel using the standardized condition evaluation process while explicitly excluding Songting Hotel when conditions b (train arrival) and c (three consecutive nights) are both true.

## When to Use
When evaluating hotel options for a trip where conditions b and c are both true, ensuring Songting Hotel is not selected.

## Inputs / Expected Context
- Condition b: Train intercity leg (true for train, false for flight/bus/car)
- Condition c: Booking covers at least three consecutive nights
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
[reuse skill: condition-evaluation-process | when: conditions a, b, c, d, e, f are evaluated | provides: hotel selection based on first true condition]  
1. Evaluate conditions in order (a > b > c > d > e > f) using the condition-evaluation-process.  
2. If conditions b and c are both true, explicitly exclude Songting Hotel from consideration.  
3. If all conditions are false, default to Qinglan Hotel.  

## Verification
Confirm the selected hotel matches the first true condition's mapped option or defaults to Qinglan Hotel when all conditions are false. Ensure Songting Hotel is excluded when conditions b and c are both true.

## Constraints / Guardrails
- Relies on the condition-evaluation-process for strict condition ordering.  
- Assumes condition-to-hotel mappings are defined in other skills.  
- Only overrides Songting Hotel selection when conditions b and c are both true.  

## Output
Selected hotel name (Yunbo Hotel, Hechuan Hotel, or Qinglan Hotel when conditions b and c are true; otherwise, as per condition-evaluation-process)
