---
name: CO-co07-h17
description: |
  **Skill for Future Cases:**
---

**Skill for Future Cases:**

When the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., **condition a** is true), delegate to a reusable rule for payments module detection. This ensures `@example/payments` is assigned unconditionally, overriding other conditions (e.g., `b` or `c/d/e`). 

**Example from Trajectory H17:**  
The path `sdk/tests/payments/v2/...` satisfies **condition a** (directory immediately after `sdk/tests/` is `payments`). Despite the presence of `v2` (satisfying **d**) and the test file (satisfying **b**), **a** takes precedence, making `@example/payments` the correct label. The submitted `@example/quality` was incorrect because it prioritized **b** over **a**.

**Unresolved Alternatives:**  
- If a path satisfies **b** (starts with `sdk/tests/`) but **not a** (e.g., `sdk/tests/other_module/...`), the team might be `@example/quality`.  
- Paths with **c**, **d**, or **e** (e.g., `generated/`, `v2/`, `models/`) and no `payments` directory may map to `@example/sdk-tooling` or `@example/core`, but this requires further examples to confirm.

# SDK Path to Payments Team Mapping (Extended)

## Purpose
Delegate to a shared atomic rule for determining the owning team of files in the `payments` module under `sdk/src/` or `sdk/tests/` paths, overriding other conditions.

## When to Use
When evaluating file ownership for paths that start with `sdk/src/payments/` or `sdk/tests/payments/`.

## Inputs / Expected Context
- File path string to evaluate
- No other directory components or filename patterns need consideration

## Workflow
[reuse skill: sdk-path-to-payments-team | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team assignment for payments module]
- Confirm the path meets the criteria handled by the reused skill
- Apply the team label returned by the reused skill

## Verification
Confirm the path starts with `sdk/src/payments/` or `sdk/tests/payments/` and that the reused skill correctly assigns `@example/payments` without evaluating other conditions.

## Constraints / Guardrails
- This rule applies only when `payments` is the immediate directory after `sdk/src/` or `sdk/tests/`
- Does not consider generated files, versioned directories, or model files in this context
- Overrides all other potential team assignments for these paths via the reused skill

## Output
Team label `@example/payments` for qualifying paths
