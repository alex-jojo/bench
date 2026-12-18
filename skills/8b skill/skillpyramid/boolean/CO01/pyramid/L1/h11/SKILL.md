---
name: co-co01-h11
description: |
  Assigns team ownership based on directory structure, delegating payments-specific rules to a shared skill.
---

# Path to Core Ownership

## Purpose
Assigns team ownership based on directory structure, delegating payments-specific rules to a shared skill.

## When to Use
- Paths containing `v2` in any directory component
- Paths not matching payments-specific rules

## Inputs / Expected Context
- File path string
- No filename extensions (`.ts`, `.py`, etc.) should influence this rule

## Workflow
1. [reuse skill: determine-payments-ownership | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: payments team ownership]
2. If not matched, split the path by `/`
3. Check if any directory component is exactly `v2` (condition d)
4. If true, return `@example/core`
5. If false, defer to other conditions

## Verification
- Confirm paths like `sdk/src/payments/v2/models/file.ts` use the shared skill
- Ensure paths like `sdk/src/orders/v2/custom/models/file.ts` return `@example/core`
- Validate paths like `sdk/src/orders/models/file.ts` defer to other rules

## Constraints / Guardrails
- Payments-specific rules (a/b) take priority over `v2` checks
- Only valid for paths not starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Does not apply to paths with filename extensions (condition f)

## Output
- `@example/core` for paths containing `v2` in any directory
- Delegates to other rules for paths not matching payments or `v2` conditions
