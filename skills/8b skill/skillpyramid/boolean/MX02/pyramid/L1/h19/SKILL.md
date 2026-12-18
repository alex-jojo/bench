---
name: mx-mx02-h19
description: |
  Determines email priority by reusing standardized condition evaluation logic
---

## Purpose
Assigns email priority using a standardized condition-checking process from a shared skill.

## When to Use
- When evaluating email urgency based on service failure, business impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: condition-priority-evaluation | when: email priority evaluation | provides: condition-based priority assignment]
- Pass all six facts (a, b, c, d, e, f) to the shared condition-priority-evaluation skill
- The shared skill evaluates conditions in sequence and returns P0, P1, P2, or P3

## Verification
- Confirm the shared skill's output matches the expected priority level
- Ensure no local condition logic overrides the shared skill's decision

## Constraints / Guardrails
- Must use the exact condition evaluation order defined in condition-priority-evaluation
- Cannot reimplement condition-checking logic locally
- All six facts (a, b, c, d, e, f) must be passed to the shared skill

## Output
- Priority level P0, P1, P2, or P3 based on the first true condition in the shared skill's evaluation
