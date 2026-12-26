---
name: HT-ht10-h05
description: |
  **Skill Induction:** When condition **a** is true, the correct hotel is determined by the `single-condition-hotel-selector` for condition **a**, with explicit validation against feedback H05 that rules out Hechuan Hotel for this scenario.
---

# HT-ht10-h05 - Condition-a-Hotel-Rule-Out

## Purpose  
Determine the correct hotel when condition **a** is true, delegating core evaluation to the shared `single-condition-hotel-selector` while enforcing feedback H05 constraints.

## When to Use  
- When evaluating hotel selection for a business trip.  
- When condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is explicitly true.  

## Inputs / Expected Context  
- The specific condition **a** (meeting starts strictly before 09:00 on the morning after check-in).  
- The full set of conditions (a-f) for fallback logic.  

## Workflow  
1. [reuse skill: single-condition-hotel-selector | when: condition **a** is true | provides: hotel selection based on condition **a**]  
2. If the shared skill selects Hechuan Hotel for condition **a**, this rule explicitly overrides it as incorrect based on feedback H05.  
3. Defer to the next condition in the hierarchy or default selection if **a** is false.  

## Verification  
- Confirm condition **a** is true (e.g., meeting at 08:59).  
- Validate that Hechuan Hotel is explicitly ruled out as incorrect.  

## Constraints / Guardrails  
- This rule only applies when **a** is true and **e** is also true (per feedback H05).  
- The shared skill must be evaluated first to ensure consistency with task rules.  

## Output  
- A rule that Hechuan Hotel is incorrect when **a** is true, with the actual hotel determined by fallback logic or the shared skill’s evaluation.
