---
name: mx-mx12-h06
description: |
  Determines email priority by delegating P0 condition evaluation to a shared skill.
---

# MX-mx12-h06: Priority Evaluation with Shared Condition Check

## Purpose
Assigns P0 priority when an email meets the shared condition evaluation criteria for service failures, customer impact, or no workaround availability.

## When to Use
When evaluating email priority under the policy's condition hierarchy. Delegates condition checking to a shared skill.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available

## Workflow
1. [reuse skill: evaluate-condition-1 | when: evaluating condition 1 | provides: check (a AND b) OR c for P0]
2. If condition 1 is true, assign P0 priority
3. If condition 1 is false, proceed to evaluate subsequent conditions

## Verification
Confirm P0 is assigned when (a AND b) OR c is true. Ensure no priority is set when both conditions are false.

## Constraints / Guardrails
- Delegates condition evaluation to evaluate-condition-1
- This condition must be evaluated first in the priority hierarchy
- Does not account for deadlines, executive senders, or urgent requests

## Output
P0 if (a AND b) OR c is true; otherwise, continue to evaluate other conditions
