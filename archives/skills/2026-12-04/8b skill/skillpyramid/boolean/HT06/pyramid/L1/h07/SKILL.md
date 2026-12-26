---
name: condition-evaluation-hechuan
description: |
  Selects Hechuan Hotel when condition e (first visit) is true using the shared condition evaluation logic
---

# Condition Evaluation for Hechuan Hotel

## Purpose
Selects Hechuan Hotel when the lead guest's first visit to the destination city (e = true) is confirmed, using the shared condition evaluation sequence.

## When to Use
When determining the required hotel for a business trip where the lead guest's first visit to the destination city is a key factor.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
[reuse skill: condition-evaluation | when: e = true | provides: Hechuan Hotel selection]
If condition `e` (first visit) is true, select Hechuan Hotel via the shared condition evaluation logic. This ensures consistency with the global condition evaluation sequence while retaining the specific hotel mapping for e = true.

## Verification
Confirm the selected hotel matches the shared condition evaluation logic's output when e = true.

## Constraints / Guardrails
- Relies on the shared condition evaluation sequence (a → b → c → d → e → f) for ordering
- Only applies when e = true and all prior conditions (a-d) are false
- Maintains the specific hotel mapping for e = true as per original task rules
