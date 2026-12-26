---
name: CO-co10-h18
description: |
  Provisional Skill for Team Assignment with Reused Payment Check
---

# Provisional Skill for Team Assignment

## Purpose
Assign team ownership labels based on SDK path patterns using a shared payment directory check as the first evaluation step.

## When to Use
Use when evaluating file paths in the `sdk/` directory structure to determine team ownership, prioritizing payment directory checks first.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory | when: evaluating SDK path | provides: @example/payments if immediate payments directory]
2. If payment check fails, evaluate if path starts with `sdk/tests/` (b) **and** contains `generated` (c) or `models` (e) → assign to `@example/quality`
3. If not, check if path contains `v2` (d) **and** ends with `.py` (f) → assign to `@example/sdk-tooling`
4. If none of the above apply, assign to `@example/core` as default

## Verification
- Confirm payment directory check is evaluated first and overrides all other conditions
- Validate `@example/quality` is only assigned for test paths with `generated`/`models`
- Ensure `@example/sdk-tooling` is only assigned for `v2` + `.py` combinations
- Verify `@example/core` is fallback for all unclassified paths

## Constraints / Guardrails
- Payment directory check must be evaluated before any other conditions
- `generated`/`models` only trigger `@example/quality` when under `sdk/tests/`
- `v2` + `.py` combination is specific to `@example/sdk-tooling`
- Default `@example/core` applies only when no other conditions match

## Output
Team label based on evaluation order: @example/payments → @example/quality → @example/sdk-tooling → @example/core
