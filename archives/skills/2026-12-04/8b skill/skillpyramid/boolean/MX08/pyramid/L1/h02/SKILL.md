---
name: MX-mx08-h02
description: |
  Prioritizes emails based on executive sender status and urgent requests using shared evaluation logic
---

# Email Priority Evaluation

## Purpose
Determines email priority by evaluating executive sender status (e) and urgent requests (f) through shared condition logic.

## When to Use
- When assessing priority for emails from executives (e) with urgent requests (f)
- When service failure (a) or deadlines (d) are not present

## Inputs / Expected Context
- Facts: e (executive sender), f (urgent request), a (service failure), b (customer impact), c (no workaround), d (deadline)

## Workflow
[reuse skill: evaluate-priority-conditions | when: e or f | provides: priority evaluation]
If the sender is an executive (e) and the email explicitly requests urgent action (f), the shared logic will evaluate these factors against the ordered conditions to determine priority.

## Verification
- Confirm priority matches the shared evaluation logic
- Validate that e/f flags influence priority only when earlier conditions (a, b/c) are false

## Constraints / Guardrails
- Executive (e) and urgent (f) flags are secondary to service failures (a) and customer impact (b)
- Must use the shared evaluation logic for consistent prioritization

## Output
- Priority level: P0, P1, P2, or P3 based on shared condition evaluation
