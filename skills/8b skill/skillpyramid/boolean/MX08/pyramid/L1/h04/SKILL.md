---
name: mx08-h04
description: |
  Determines email priority using shared evaluation logic
---

# Email Priority Evaluation

## Purpose
Evaluates email priority by leveraging shared condition-checking logic to determine P0-P3 based on service failure, customer impact, deadlines, and urgency.

## When to Use
- When assessing priority for emails with deadlines (d) and urgent requests (f) but no service failures (a), customer impact (b), or workaround absence (c).

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: evaluate-priority-conditions | when: "email priority evaluation" | provides: "ordered condition checking for P0-P3"]

## Verification
- Confirm priority aligns with shared condition evaluation logic
- Validate that deadline (d) and urgent request (f) trigger P2 when a, b, c are false

## Constraints / Guardrails
- Relies on strict condition order from shared skill
- Executive (e) and urgent (f) flags only influence priority if earlier conditions are false
- Deadlines (d) are secondary to service failures (a) and customer impact (b)

## Output
- Priority level: P0, P1, P2, or P3 based on condition evaluation
