---
name: MX-mx03-h12
description: |
  Provisional Skill for Priority Labeling with Executive Urgency Check
---

# Provisional Skill for Priority Labeling with Executive Urgency Check

## Purpose
Determine priority labels for emails with executive urgency checks, using a shared P0 override rule.

## When to Use
When (e OR f) AND (b OR c) is true, but e AND f are explicitly true for P0 override.

## Inputs / Expected Context
- e (sender is an executive)
- f (explicit request for urgent/immediate action)
- b (customer's business affected)
- c (no workaround available)

## Workflow
1. Check if (e OR f) AND (b OR c) is true.
2. If true, proceed to evaluate conditions:
   - [reuse skill: executive-urgent-action-p0 | when: e AND f | provides: P0 priority override]
   - If P0 is assigned via reuse, finalize as P0.
   - If not, continue to Condition 3 evaluation:
     - Confirm e is true (executive sender)
     - Confirm f is true (explicit urgent request)
     - Confirm b or c is true (business impact or no workaround)
3. If Condition 3 is true, assign P1 priority.

## Verification
- Validate e OR f and b OR c are true for initial trigger.
- Confirm P0 override via reuse when e AND f are true.
- Validate P1 assignment when Condition 3 is met without P0 override.

## Constraints / Guardrails
- P0 override takes precedence over all other conditions.
- Only applies when e AND f are explicitly true.
- Does not apply if either e or f is false.

## Output
P0 or P1 priority label based on condition evaluation.
