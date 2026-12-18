---
name: HT-ht02-h19
description: |
  Selects Qinglan Hotel when condition `a` (early meeting) is true, using shared condition evaluation logic
---

# HT-ht02-h19: Early Meeting Hotel Selection

## Purpose
Selects Qinglan Hotel when a meeting starts strictly before 09:00 on the day after check-in, using shared condition evaluation logic.

## When to Use
- When evaluating hotel selection based on trip conditions
- When condition `a` (early meeting) is true

## Inputs / Expected Context
- Condition `a`: Meeting starts strictly before 09:00 on check-in day
- Shared condition evaluation priority (a → b → c → default)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: any | provides: condition priority]
2. If the condition priority is "a":
   - Select **Qinglan Hotel** as the required hotel
3. If other conditions (b, c, default) are met, delegate to other skills

## Verification
- Confirm condition `a` is true (meeting before 09:00)
- Validate hotel selection matches Qinglan Hotel for `a` condition

## Constraints / Guardrails
- Only applies when condition `a` is true
- Relies on shared condition evaluation order (a → b → c → default)
- Does not override mappings for other conditions

## Output
Hotel selection based on condition `a` priority, defaults to Qinglan Hotel
