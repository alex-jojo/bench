---
name: MX-mx08-h07
description: |
  Determines email priority using shared condition evaluation logic
---

# Email Priority Evaluation

## Purpose
Evaluates email priority by delegating to the shared condition evaluation skill.

## When to Use
- When determining priority for an email with reported service failure (a), customer impact (b), or urgent requests (f)

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: evaluate-priority-conditions | when: a or b or c or d or e or f | provides: priority level]

## Verification
- Confirm priority matches the shared condition evaluation logic
- Validate P0 when service failure (a) is true

## Constraints / Guardrails
- Delegates to shared priority evaluation logic
- Maintains strict condition evaluation order from the shared skill

## Output
- Priority level: P0, P1, P2, or P3 based on shared condition evaluation
