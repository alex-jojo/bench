---
name: CO-co07-h14
description: |
  **Skill:**
---

If the path starts with `sdk/tests/`, assign to `@example/quality`. Otherwise, reuse the [sdk-path-to-payments-team] skill to check for `payments` module ownership. If neither applies, check if any directory component is `generated`, `v2`, or `models` **and** the filename ends with `.py` (maps to `@example/sdk-tooling`). Default to `@example/core` if none apply.  

**Observations from H14:**  
- Path starts with `sdk/tests/` → triggers `@example/quality` (confirmed correct).  
- No `payments` directory or `.py` suffix → rules out other conditions.  

# SDK Path to Team Mapping with Payments Reuse

## Purpose
Determine the owning team for files based on path patterns, with a reusable check for `payments` module ownership.

## When to Use
When evaluating file ownership for paths in `sdk/` directories, prioritizing `payments` module checks.

## Inputs / Expected Context
- File path string to evaluate
- No other directory components or filename patterns need consideration unless `payments` is not the immediate directory

## Workflow
1. Check if the path starts with `sdk/tests/` → assign `@example/quality`  
2. [reuse skill: sdk-path-to-payments-team | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: `@example/payments` ownership]  
3. If neither applies, check if any directory component is `generated`, `v2`, or `models` **and** the filename ends with `.py` → assign `@example/sdk-tooling`  
4. Default to `@example/core` if none apply  

## Verification
Confirm the path starts with `sdk/tests/` triggers `@example/quality`, and the [sdk-path-to-payments-team] skill correctly identifies `@example/payments` for qualifying paths. Validate other conditions fall back as expected.

## Constraints / Guardrails
- The [sdk-path-to-payments-team] skill must be called before checking `generated`/`v2`/`models` + `.py` conditions  
- This rule applies only when `payments` is not the immediate directory after `sdk/src/` or `sdk/tests/`  
- Does not consider generated files, versioned directories, or model files unless `.py` suffix is present  

## Output
Team label (`@example/quality`, `@example/payments`, `@example/sdk-tooling`, or `@example/core`) based on path evaluation
