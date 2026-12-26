---
name: HT-ht12-h07
description: |
  Excludes Songting Hotel when conditions a and d are both true
---

# Hotel Selection Rule for a and d Conditions

## Purpose
Determines hotel selection when conditions `a` (meeting before 09:00 on check-in day after) and `d` (arrival after 22:00) are both true

## When to Use
After evaluating conditions a → b → c in priority order using the shared condition-priority-enforcement skill

## Inputs / Expected Context
- Condition a (meeting before 09:00 on check-in day after)
- Condition d (arrival after 22:00 on check-in date)
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-priority-enforcement | when: conditions a → b → c | provides: priority order result]
2. If the first true condition is `a` and `d` is true:
   - Exclude "Songting Hotel" from valid options
   - Select from remaining hotels based on other criteria
3. If conditions a and d are not both true:
   - Follow standard hotel selection logic

## Verification
Confirm "Songting Hotel" is excluded when both `a` and `d` conditions are met

## Constraints / Guardrails
- Only applies when both `a` and `d` are true
- Requires prior condition evaluation using condition-priority-enforcement
- Does not override other condition-specific rules

## Output
Hotel selection result with "Songting Hotel" excluded when conditions a and d are both true
