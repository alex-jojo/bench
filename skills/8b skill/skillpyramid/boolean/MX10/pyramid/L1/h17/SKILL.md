---
name: mx-mx10-h17
description: |
  Determines email priority by delegating condition evaluation to the standardized condition-evaluation-for-priority-assignment skill.
---

# Email Priority Evaluation

## Purpose
Determines the priority (P0-P3) of an email by reusing the condition-evaluation-for-priority-assignment skill for structured condition checks.

## When to Use
- When assessing email urgency based on organizational policy
- When prioritizing tasks with structured condition checks

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f)
- Priority levels (P0-P3) as defined by policy

## Workflow
[reuse skill: condition-evaluation-for-priority-assignment | when: email conditions are available | provides: priority assignment]

## Verification
- Confirm priority aligns with the first true condition in the evaluation order
- Validate that the condition-evaluation skill correctly handles the email's specific conditions

## Constraints / Guardrails
- Must provide complete email context for accurate condition evaluation
- Cannot override the condition-evaluation skill's priority logic
- Delegates all condition evaluation to the shared skill implementation

## Output
- Priority level (P0, P1, P2, or P3) based on condition evaluation
