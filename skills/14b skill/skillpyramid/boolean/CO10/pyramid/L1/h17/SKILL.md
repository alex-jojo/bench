---
name: CO-co10-h17
description: |
  Determine team ownership for generated Python files following the immediate payments directory check
---

# Generated Python Files Belong to SDK Tooling (Post-Payments Check)

## Purpose
Identify ownership for Python files in generated, v2, or models directories after the immediate payments directory check has been performed.

## When to Use
Use when evaluating file paths in the `sdk/src/` or `sdk/tests/` directories for Python files in generated, v2, or models directories, following the immediate payments directory check.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory | when: path starts with `sdk/src/` or `sdk/tests/` | provides: immediate payments directory check]
2. If the reuse reference returns true, assign **@example/payments** immediately
3. If false, check if the file path contains `generated`, `v2`, or `models` directories **and** ends with `.py`
4. If true, assign **@example/sdk-tooling**
5. Otherwise, default to **@example/core**

## Verification
- Confirm payments directory check is executed first and overrides all other conditions
- Validate generated/v2/models + .py pattern correctly identifies SDK tooling files
- Ensure fallback to @example/core only when no conditions apply

## Constraints / Guardrails
- Only applies to paths under `sdk/src/` or `sdk/tests/`
- Payments directory check must be evaluated before other conditions
- Maintains original fallback behavior to @example/core

## Output
Team label **@example/payments** if immediate payments directory is present, **@example/sdk-tooling** for generated/v2/models + .py files, or **@example/core** as fallback
