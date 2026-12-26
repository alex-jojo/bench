---
name: CO-co07-h04
description: |
  Determine team ownership for Python files in payments module with model directories using shared path mapping
---

# CO-co07-h04: Payments Module Model File Team Assignment

## Purpose
Assign the correct team label for Python files in the payments module that also contain model directories, prioritizing @example/sdk-tooling when specific conditions are met using a shared path mapping rule.

## When to Use
When evaluating file ownership for paths that:
- Start with `sdk/src/payments/` or `sdk/tests/payments/` (satisfies condition a)
- Contain a directory named `models` (satisfies condition e)
- End with `.py` (satisfies condition f)

## Inputs / Expected Context
- File path string to evaluate
- Context of directory structure and filename patterns

## Workflow
1. [reuse skill: sdk-path-to-payments-team | when: path starts with payments module | provides: unambiguous @example/payments assignment]
2. If the above reuse reference returns `@example/payments`, check if the path also contains a `models` directory (condition e) and ends with `.py` (condition f)
3. If both e and f are true, override the default assignment to `@example/sdk-tooling`
4. Otherwise, use the result from the reuse reference

## Verification
- Confirm path starts with `sdk/src/payments/` or `sdk/tests/payments/` via reuse reference
- Verify presence of `models` directory and `.py` extension when applicable
- Validate final team assignment against known examples

## Constraints / Guardrails
- Only applies to paths that explicitly meet condition a
- Overrides other conditions only when e and f are both true
- Does not consider generated files, versioned directories, or non-Python files

## Output
Team label `@example/payments` or `@example/sdk-tooling` based on evaluation
