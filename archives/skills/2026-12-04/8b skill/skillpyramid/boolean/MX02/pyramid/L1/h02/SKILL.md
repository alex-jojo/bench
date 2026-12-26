---
name: mx-mx02-h02
description: |
  Determines priority by reusing the priority-determinant-e-d skill for executive (e) and deadline (d) conditions.
---

# Priority Determination (Executive/Deadline)

## Purpose
Reuses the priority-determinant-e-d skill to evaluate email priority when an executive sender (e) and deadline (d) are identified, ensuring consistent priority logic across workflows.

## When to Use
- Emails from executives (e) with stated deadlines (d)
- When priority logic depends on executive status and deadline presence

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Other conditions (a, b, c, f) as needed

## Workflow
[reuse skill: priority-determinant-e-d | when: e and d | provides: priority based on executive/deadline]

## Verification
- Confirm priority aligns with executive sender (e) and deadline (d) presence
- Validate reuse of priority-determinant-e-d logic for consistency

## Constraints / Guardrails
- Only applies when both e and d are true
- Relies on priority-determinant-e-d for condition evaluation
- Does not handle service failure (a) or customer impact (b) as standalone triggers

## Output
- Priority level (P0, P1, P2, or P3) based on executive sender (e) and deadline (d) presence
