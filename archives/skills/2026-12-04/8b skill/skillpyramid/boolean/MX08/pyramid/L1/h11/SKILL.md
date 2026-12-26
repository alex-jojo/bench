---
name: mx08-h11
description: |
  Determines email priority using shared condition evaluation logic
---

# Email Priority Determination

## Purpose
Evaluates email priority by delegating to shared condition evaluation logic.

## When to Use
- When determining priority for an email with service failure, deadlines, or executive sender

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: evaluate-priority-conditions | when: email priority evaluation | provides: condition-based prioritization]

## Verification
- Confirm priority matches shared condition evaluation logic
- Validate P1 for service failures with deadlines and no workarounds

## Constraints / Guardrails
- Delegates to shared prioritization logic
- Maintains condition evaluation order from shared skill

## Output
- Priority level: P0, P1, P2, or P3 based on shared condition evaluation
