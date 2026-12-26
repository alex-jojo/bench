---
name: HT-ht08-h07
description: |
  **Skill:**
---

**Skill:**  
When the stay covers at least three consecutive nights (c = true) **AND** the lead guest is visiting the destination for the first time (e = true), **Songting Hotel** is **not** the correct choice. This is supported by observation H07, where the submission of "Songting Hotel" was ruled out despite satisfying conditions c and e. Other options (Yunbo, Hechuan, Qinglan) remain viable under this scenario.  

**Unresolved Alternatives:**  
The correct hotel for (c AND e) is unknown from this data alone. Further observations are needed to distinguish between the remaining three options.

# Evaluate Condition A and Hotel Selection for c & e

## Purpose
Determine whether Songting Hotel is excluded when conditions c (three consecutive nights) and e (first visit) are true, while ensuring condition a (meeting time) is evaluated first in the overall hotel selection logic.

## When to Use
When assessing hotel selection for scenarios where c and e are true, after confirming condition a has been evaluated as a higher priority step.

## Inputs / Expected Context
- Meeting start time (local to destination)
- Scheduled check-in date
- Stay duration (c = true)
- Lead guest's first visit status (e = true)

## Workflow
1. [reuse skill: evaluate-condition-a-check | when: initial hotel selection | provides: boolean result for condition a]
2. Confirm conditions c (three consecutive nights) and e (first visit) are both true
3. If condition a is true, proceed with hotel selection logic
4. Rule out Songting Hotel as the correct choice when c and e are true
5. Consider remaining options (Yunbo, Hechuan, Qinglan) based on additional contextual data

## Verification
Check that condition a was evaluated first and that Songting Hotel is excluded when c and e are true.

## Constraints / Guardrails
- This skill assumes condition a has already been evaluated and stored in context
- The exclusion of Songting Hotel is conditional on c and e being true
- The correct hotel remains undetermined without further observations

## Output
Confirmation that Songting Hotel is not the correct choice when c and e are true, with a reference to condition a evaluation.
