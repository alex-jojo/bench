---
name: mx08-h08-priority-eval
description: |
  Determines email priority using standardized condition evaluation logic
---

# Priority Evaluation Logic

## Purpose
Evaluates email priority by delegating to a standardized condition evaluation skill, ensuring consistent priority assignment based on organizational policy.

## When to Use
- When determining priority for an email based on service failure, customer impact, deadlines, executive senders, or urgent requests.

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. [reuse skill: evaluate-priority-conditions | when: priority evaluation | provides: standardized priority assessment]
2. Return the resulting priority level from the evaluation

## Verification
- Confirm priority matches the standardized condition evaluation logic
- Validate that service failure (a) always overrides other conditions for P0

## Constraints / Guardrails
- Must use the standardized evaluation skill for consistent results
- Cannot override the evaluation skill's condition ordering or logic
- Maintains the policy that service failure (a) takes precedence over all other conditions

## Output
- Priority level: P0, P1, P2, or P3 based on condition evaluation
