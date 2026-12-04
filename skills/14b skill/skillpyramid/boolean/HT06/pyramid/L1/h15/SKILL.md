---
name: HT-ht06-h15
description: |
  **Skill for Instance H15 with Default Fallback**
---

**Skill for Instance H15**  
If the lead guest's final intercity leg is a train (condition **b**), select **Qinglan Hotel**. If none of the conditions are met, use the default fallback mechanism.

**Observations from H15**:  
- The lead guest traveled via a **high-speed train** (a train), triggering condition **b = true**.  
- This was the **first true condition** evaluated (a = false, b = true), mapping directly to **Qinglan Hotel**.  
- Other facts (e.g., first visit, 3 travelers) were not part of the first condition evaluated.  

**Unresolved Alternatives**:  
- The mapping of other conditions (e.g., **e** or **f**) to hotels remains unspecified in this case.  
- No evidence rules out that **e** (first visit) or **f** (group size) might influence other conditions in future cases.  

**Instance-Specific Guidance**:  
Prioritize condition **b** (train as final leg) over other conditions when selecting Qinglan Hotel. If no conditions are met, use the default fallback.

## Purpose
Select Qinglan Hotel when condition **b** is true, or fall back to the default hotel selection when all conditions are false.

## When to Use
When evaluating condition **b** (train as final leg) for hotel selection, or when no conditions are met and a fallback is required.

## Inputs / Expected Context
- Evaluation of condition **b** (final intercity leg is a train)
- Evaluation of all other conditions (a, c, d, e, f) having been determined as false

## Workflow
1. Check if condition **b** is true (final intercity leg is a train).
   - If true, select Qinglan Hotel.
2. If condition **b** is false, confirm that all other conditions (a, c, d, e, f) are false.
   - If all are false, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: default hotel selection]
   - If any are true, proceed with other condition-specific logic (not covered by this skill).

## Verification
- Confirm condition **b** evaluation and selection logic.
- Ensure that the default fallback is only used when all conditions are explicitly false.

## Constraints / Guardrails
- Only applicable when evaluating condition **b** or when all conditions are false.
- Cannot override other condition-specific hotel selection rules that may apply.

## Output
Qinglan Hotel (if condition **b** is true) or fallback to Qinglan Hotel via default mechanism (if all conditions are false).
