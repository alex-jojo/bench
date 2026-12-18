---
name: mx-mx10-h08
description: |
  Determines email priority by reusing standardized condition evaluation logic for priority assignment.
---

# MX-mx10-h08: Priority Determination with Condition Evaluation

## Purpose
Identifies email priority (P0-P3) by leveraging standardized condition evaluation logic to assess urgency based on service status, customer impact, deadlines, executive involvement, and urgent requests.

## When to Use
- When prioritizing emails based on organizational policies
- When evaluating urgency through structured condition checks

## Inputs / Expected Context
- Email content containing potential conditions (a, b, c, d, e, f)
- Priority levels (P0-P3) as defined by policy

## Workflow
1. Extract email content and identify relevant conditions (a, b, c, d, e, f).
2. [reuse skill: condition-evaluation-for-priority-assignment | when: conditions identified | provides: priority level]
3. Return the determined priority level (P0-P3) based on condition evaluation.

## Verification
- Confirm priority aligns with the condition evaluation skill's output
- Validate that conditions are processed in the correct order (a → b → c → d → e → f)

## Constraints / Guardrails
- Strict adherence to condition evaluation order from the shared skill
- No local condition-checking logic; all evaluation is delegated
- Maintains policy alignment with the shared condition evaluation framework

## Output
- Priority level (P0, P1, P2, or P3) determined through standardized condition evaluation
