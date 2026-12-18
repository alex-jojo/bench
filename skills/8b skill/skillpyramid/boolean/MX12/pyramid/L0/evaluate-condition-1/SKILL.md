---
name: evaluate-condition-1
description: |
  Determines P0 priority based on service failure with customer impact or no workaround availability.
---

# Evaluate Condition 1 for P0 Priority

## Purpose
Checks if a service failure with customer impact or no workaround exists to trigger P0 priority.

## When to Use
When evaluating email priority under the policy's condition hierarchy. This condition takes precedence over others.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available

## Workflow
1. Check if (a AND b) is true (service failure with customer impact)
2. If false, check if c is true (no workaround available)
3. If either condition is true, assign P0 priority
4. If both are false, proceed to evaluate subsequent conditions

## Verification
Confirm P0 is assigned when (a AND b) OR c is true. Ensure no priority is set when both conditions are false.

## Constraints / Guardrails
- This condition must be evaluated first in the priority hierarchy
- Does not account for deadlines, executive senders, or urgent requests
- Only applies when no workaround (c) is explicitly stated

## Output
P0 if (a AND b) OR c is true; otherwise, continue to evaluate other conditions

[reuse skill: evaluate-condition-1 | when: (a AND b) OR c | provides: P0 priority determination]
