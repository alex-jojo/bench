---
name: HT-ht06-h01
description: |
  **Skill Induction for Instance H01 with Default Fallback**
---

**Skill Induction for Instance H01**  
**Observations:**  
- **a is true** (meeting starts at 08:59, before 09:00).  
- **c is true** (3 consecutive nights).  
- **d is false** (arrival at 21:59, before 22:00).  
- **e is false** (lead guest has visited before).  
- **f is false** (only the lead guest is traveling).  
- **b is false** (intercity coach, not a train).  

**Key Inference:**  
The first true condition is **a**, which maps to a specific hotel (not Qinglan, as the submission was incorrect). The default hotel selection mechanism is delegated to a separate skill.  

**Guidance for Future Cases:**  
- If **a** is true, **avoid Qinglan Hotel** (as it was incorrectly selected here).  
- If **c** is true but **a** is false, prioritize the hotel mapped to **c**.  
- If **d** is true, prioritize the hotel mapped to **d**.  
- If **e** or **f** are true, they may influence the default mapping, but they were false here.  

**Unresolved Alternatives:**  
- The exact mapping of conditions (a, c, d) to hotels is unclear, but **a** definitively rules out Qinglan.  
- The default hotel selection is handled by a dedicated fallback mechanism.  

**Example Skill:**  
> If the first meeting starts before 09:00 on the day after check-in (a is true), select the hotel mapped to **a** (not Qinglan). If a is false, check if c (3+ nights) or d (arrival after 22:00) applies, and use the [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: default hotel fallback] if all are false.
```

```text
# Default Hotel Selection Fallback

## Purpose
Provide the default hotel selection mechanism when all evaluation conditions (a, c, d, b, e, f) are false

## When to Use
When none of the task-specific conditions (a, c, d, b, e, f) are true and the hotel selection requires a fallback option

## Inputs / Expected Context
- Evaluation of all six conditions (a, c, d, b, e, f) having been explicitly determined as false
- No other hotel selection rules have been triggered

## Workflow
1. Confirm that conditions a, c, d, b, e, and f are all false
2. Return Qinglan Hotel as the default selection

## Verification
- Confirm that all six conditions were explicitly evaluated and found false
- Ensure no other hotel selection rules were triggered in the evaluation sequence

## Constraints / Guardrails
- Only applicable when all other conditions have been explicitly evaluated and found false
- Cannot override any condition that would have been triggered earlier in the evaluation sequence

## Output
Qinglan Hotel
