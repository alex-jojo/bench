---
name: mx-email-priority-evaluation
description: |
  Determines email priority using a standardized condition evaluation workflow
---

# Email Priority Evaluation

## Purpose
Evaluates email priority by leveraging a shared condition-checking skill to determine P0-P3 based on service failure, customer impact, deadlines, executive senders, and urgent requests.

## When to Use
- When determining priority for an email that may involve service failures, customer impact, deadlines, or executive senders

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. [reuse skill: evaluate-priority-conditions | when: service failure or customer impact | provides: priority level]
2. Use the output from evaluate-priority-conditions to set the email's priority level

## Verification
- Confirm priority matches the first true condition in the ordered list from evaluate-priority-conditions
- Validate that executive status (e) and urgent requests (f) only influence priority when earlier conditions are false

## Constraints / Guardrails
- Must use the evaluate-priority-conditions skill for consistent prioritization logic
- Cannot override the condition evaluation order from the referenced skill

## Output
- Priority level: P0, P1, P2, or P3 based on condition evaluation
