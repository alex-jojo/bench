---
name: HT-ht11-h03
description: |
  Selects the default hotel when all six conditions (a, b, c, d, e, f) are false. The default is not "Qinglan Hotel" based on the example scenario.
---

# HT-ht11-h03: Default Hotel Selection

## Purpose  
Selects the default hotel when all six conditions (a, b, c, d, e, f) are false. The default is not "Qinglan Hotel" based on the example scenario.

## When to Use  
- All six conditions (a, b, c, d, e, f) are false.  
- No other specific conditions (c or b) apply.  

## Inputs / Expected Context  
- Condition a (boolean): Whether the meeting starts strictly before 09:00.  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  
- Condition d (boolean): Whether the local hotel arrival time is at or after 22:00.  
- Condition e (boolean): Whether the lead guest is visiting the destination for the first time.  
- Condition f (boolean): Whether at least two people are on the trip.  

## Workflow  
1. [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: condition c or b is true | provides: Hechuan Hotel selection]  
2. If the shared part is not applicable (conditions c or b are false), proceed to default selection.  
3. Default selection is determined based on untested criteria (e.g., availability, budget, or unspecified rules).  
4. Avoid "Qinglan Hotel" as the default, as it was incorrect in the example scenario.  

## Verification  
- Confirm that all six conditions are false.  
- Ensure the default selection aligns with the example scenario (not "Qinglan Hotel").  

## Constraints / Guardrails  
- Only applies when conditions c or b are false.  
- Does not override other conditions (e.g., condition a, d, e, f) if they are also false.  
- Assumes the default selection is not "Qinglan Hotel" based on the example.  

## Output  
The contract hotel is **Songting Hotel** or **Yunbo Hotel** (not "Qinglan Hotel").
