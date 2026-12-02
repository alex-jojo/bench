---
name: HT-ht10-h07
description: |
  Selects Qinglan Hotel when lead guest's first visit (e) and ≥2 people (f) are true, leveraging priority rules from condition-a logic
---

# HT-ht10-h07: Qinglan Hotel Selection for First Visit with Group

## Purpose
Selects Qinglan Hotel when the lead guest's first visit (e) and at least two people (f) are both true, leveraging priority rules from condition-a hotel selection logic.

## When to Use
When evaluating hotel options for a trip where the lead guest's first visit (e) and ≥2 people (f) are both true, and condition-a (meeting before 09:00) is false.

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting schedule
- Lead guest's intercity travel details (train/flight/bus)
- Hotel options: Songting, Yunbo, Hechuan, Qinglan
- Condition-a status (false in this case)

## Workflow
1. Check if e (first visit) and f (≥2 people) are both true
2. [reuse skill: condition-a-priority-rules | when: e AND f | provides: priority-based hotel selection]
3. Return Qinglan Hotel as the selected option based on priority rules

## Verification
- Confirm e and f are true
- Validate hotel selection follows priority order (Yunbo > Qinglan > Songting)
- Ensure Hechuan Hotel is excluded when condition-a is true (which it isn't in this case)

## Constraints / Guardrails
- Only applies when e and f are both true
- Requires condition-a to be false for this specific selection path
- Cannot resolve conflicts between conditions d and a

## Output
Qinglan Hotel selection when e AND f are true, using priority rules from condition-a logic
