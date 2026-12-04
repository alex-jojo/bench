---
name: MX-mx03-h01
description: |
  Assign P1 priority when the sender is an executive (e) and none of a, b, c are true, unless overridden by the executive-urgent-action-p0 rule.
---

# Executive Priority Rule with Urgent Action Override

## Purpose
Assign P1 priority when the sender is an executive and service failure/customer impact conditions are absent, but defer to P0 if urgent action is explicitly requested.

## When to Use
When the sender is an executive (e) and none of a (service failure), b (business impact), or c (no workaround) are true, unless e and f (urgent request) are both true.

## Inputs / Expected Context
- e (sender is an executive)
- a (service failure), b (business impact), c (no workaround)
- f (explicit urgent request)

## Workflow
1. Check if the sender is an executive (e).
2. [reuse skill: executive-urgent-action-p0 | provides: P0 priority]
3. If the reuse rule applies, assign P0 and skip remaining steps.
4. If not, verify that a, b, and c are all false.
5. If a, b, and c are false, assign P1 priority.
6. If any of a, b, or c are true, apply default priority rules.

## Verification
- Confirm e is true and a/b/c are false for P1.
- Validate P0 assignment when e and f are both true via reuse rule.
- Ensure no conflicting priority rules are applied.

## Constraints / Guardrails
- The executive-urgent-action-p0 rule takes precedence over this skill's logic.
- This rule only applies when e is true and a/b/c are false.
- Does not handle cases where f is true but a/b/c are also true.

## Output
Priority assigned as P1 (unless overridden by P0 via reuse rule).
