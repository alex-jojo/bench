---
name: mx08-h09
description: |
  Determines email priority using the shared evaluation logic for executive status and urgent requests
---

# Priority Evaluation with Executive Check

## Purpose
Evaluates email priority by leveraging the shared condition-checking logic for executive senders and urgent requests, delegating to the standardized evaluation skill.

## When to Use
- When determining priority for emails with potential executive involvement or urgent requests
- When the priority logic requires checking service failures, customer impact, deadlines, and executive status

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: evaluate-priority-conditions | when: priority evaluation | provides: ordered condition checking]

## Verification
- Confirm priority matches the output of the shared evaluation skill
- Validate that executive status (e) and urgent requests (f) are properly considered in the evaluation hierarchy

## Constraints / Guardrails
- Must use the standardized evaluation skill for consistent priority determination
- Cannot implement custom condition-checking logic independently
- Maintains the original policy's condition evaluation order through the shared skill

## Output
- Priority level: P0, P1, P2, or P3 based on the shared evaluation skill's output
