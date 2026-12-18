---
name: mx-mx12-h11
description: |
  Determines priority based on shared condition evaluation
---

# MX-mx12-h11 Priority Evaluation

## Purpose
Evaluates email priority using the shared condition 1 logic to determine P0 or continue to other conditions.

## When to Use
When assessing email priority under the policy's condition hierarchy. This condition takes precedence over others.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available

## Workflow
1. [reuse skill: evaluate-condition-1 | when: condition 1 evaluation | provides: P0 trigger]
2. If P0 is triggered, assign P0 priority
3. If not triggered, proceed to evaluate subsequent conditions

## Verification
Confirm P0 is assigned when (a AND b) OR c is true. Ensure no priority is set when both conditions are false.

## Constraints / Guardrails
- This condition must be evaluated first in the priority hierarchy
- Does not account for deadlines, executive senders, or urgent requests
- Only applies when no workaround (c) is explicitly stated

## Output
P0 if (a AND b) OR c is true; otherwise, continue to evaluate other conditions
