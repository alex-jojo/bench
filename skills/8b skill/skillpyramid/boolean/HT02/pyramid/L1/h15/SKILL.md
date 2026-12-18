---
name: HT-ht02-h15
description: |
  Selects Hechuan Hotel for first-time group visits using condition evaluation priority
---

# Hotel Selection for First-Time Group Visits

## Purpose
Selects Hechuan Hotel for trips where the lead guest is visiting the city for the first time (e = true) and at least two people are traveling (f = true), using condition evaluation priority.

## When to Use
- When evaluating hotel selection for first-time group visits
- When conditions a, b, c, and default must be checked in sequence

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition b: Train intercity leg (true for train, false for flight/coach)
- Condition c: Three consecutive nights
- Default: All conditions false
- e = true (first visit)
- f = true (group trip)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a→b→c→default | provides: condition priority]
2. If condition evaluation returns "default":
   a. Verify e = true and f = true
   b. Select Hechuan Hotel as default
3. If any other condition is true, follow hotel selection logic from other skills

## Verification
- Confirm condition evaluation order (a→b→c→default)
- Validate Hechuan Hotel selection when e = true and f = true
- Ensure default selection only occurs when all conditions are false

## Constraints / Guardrails
- Requires e = true and f = true for default selection
- Condition evaluation must follow strict priority order
- Hotel mappings are task-specific and not defined in this skill

## Output
Hotel selection based on condition evaluation priority, defaulting to Hechuan Hotel for first-time group visits
