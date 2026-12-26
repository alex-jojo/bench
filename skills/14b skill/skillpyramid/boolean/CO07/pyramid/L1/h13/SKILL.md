---
name: CO-co07-h13
description: |
  **Skill:**
---

If a file path contains **generated**, **v2**, and **models** directories (conditions c, d, e), the team is **@example/payments**. This is supported by trajectory **H13**, where the path `sdk/src/orders/v2/generated/models/dispatch.ts` satisfied all three conditions and was correctly labeled as `@example/payments`.  

**Unresolved Alternatives:**  
- The rule for `@example/payments` may also apply to other combinations of conditions not tested here.  
- No evidence yet links `@example/sdk-tooling` or `@example/quality` to specific conditions.  

# SDK Path to Payments Team Mapping with Fallback

## Purpose
Determine the owning team for files in the `payments` module under `sdk/src/` or `sdk/tests/` paths, overriding other conditions, and fall back to generated/v2/models checks if the path does not match the payments module.

## When to Use
When evaluating file ownership for paths that may start with `sdk/src/payments/` or `sdk/tests/payments/`, or contain generated, v2, and models directories.

## Inputs / Expected Context
- File path string to evaluate
- No other directory components or filename patterns need consideration

## Workflow
1. [reuse skill: sdk-path-to-payments-team | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: unambiguous `@example/payments` assignment]
2. If the reused skill returns `@example/payments`, assign it unconditionally.
3. If not, check if the path contains **generated**, **v2**, and **models** directories (conditions c, d, e).
4. If true, assign the team `@example/payments`.
5. Otherwise, evaluate other conditions.

## Verification
Confirm the path either starts with `sdk/src/payments/` or `sdk/tests/payments/` (via reuse reference) or contains **generated**, **v2**, and **models** directories.

## Constraints / Guardrails
- This rule applies only when `payments` is the immediate directory after `sdk/src/` or `sdk/tests/` (handled by the reused skill).
- If the reused skill returns a team, it overrides all other conditions.
- The fallback to generated/v2/models applies only when the path does not match the payments module.

## Output
Team label `@example/payments` for qualifying paths, prioritizing the `sdk-path-to-payments-team` rule.
