---
name: mx-mx12-h12
description: |
  Determines email priority using shared condition evaluation for P0 and subsequent priority checks
---

# MX-mx12-h12 Priority Evaluation

## Purpose
Evaluates email priority by first checking for P0 conditions using a shared atomic skill, then assessing lower priority thresholds.

## When to Use
When determining email priority under the organization's policy. Delegates condition 1 evaluation to a shared skill.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available
- d: Deadline stated
- e: Sender is executive
- f: Urgent request explicitly stated

## Workflow
1. [reuse skill: evaluate-condition-1 | when: (a AND b) OR c | provides: P0 determination]
2. If P0 not assigned, check if d (deadline), e (executive), or f (urgent request) is true
3. Assign P2 if any of d/e/f is true
4. Assign P1 if b (customer impact) AND c (no workaround)
5. Default to P3 if all conditions are false

## Verification
Confirm P0 is assigned via shared skill when (a AND b) OR c is true. Validate subsequent priorities (P2/P1/P3) follow correct condition order.

## Constraints / Guardrails
- Must use evaluate-condition-1 for condition 1 evaluation
- Cannot set P0 without first verifying (a AND b) OR c
- Maintains original condition evaluation order
- Does not handle deadline/urgency overrides for P0

## Output
P0 if condition 1 met, P2/P1/P3 based on subsequent conditions, or P3 as default
