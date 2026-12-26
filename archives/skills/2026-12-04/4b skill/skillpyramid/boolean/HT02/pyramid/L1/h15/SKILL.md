---
name: HT-ht02-h15
description: |
  Determine the contract hotel as Hechuan Hotel when the default conditions (a, b, c all false) apply, with a check for condition a using the shared skill.
---

# HT-ht02-h15

## Purpose
Determine the contract hotel as Hechuan Hotel when the default conditions (a, b, c all false) apply, with a check for condition a using the shared skill.

## When to Use
- When all three primary conditions (a, b, c) are false, and the default is triggered by **e (first visit)** and **f (multiple travelers)**.

## Inputs / Expected Context
- Conditions a, b, c, d, e, f as defined in the task.
- The default is triggered when a, b, c are all false.

## Workflow
1. Check if condition a (meeting before 09:00) is true.  
   [reuse skill: select-songting-for-meeting-before-0900 | when: a is true | provides: Songting Hotel selection]  
2. If a is true, select Songting Hotel as the contract hotel.  
3. If a is false, evaluate the remaining conditions (b, c, d, e, f) in order.  
4. If none of the conditions are true, trigger the default by checking **e (first visit)** and **f (multiple travelers)**.  
   - If both e and f are true, select Hechuan Hotel.  
   - If either e or f is false, re-evaluate conditions or use other rules.

## Verification
- Confirm that condition a is false and the default conditions (e and f) are true.  
- Ensure no higher-priority condition (b, c, d) is true and overrides the default.

## Constraints / Guardrails
- Only applies when a, b, c are all false.  
- The shared skill for condition a is only used if a is true.  
- Assumes the default conditions (e and f) are valid when a, b, c are false.

## Output
Hechuan Hotel (when default applies) or Songting Hotel (when condition a is true and first valid condition).
