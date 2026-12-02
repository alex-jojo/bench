---
name: CO-co09-h02
description: |
  Determines team ownership when condition a is not met but conditions b and others apply, using payments-directory-check for condition a evaluation
---

# CO-co09-h02: Payments-Tests Ownership Check

## Purpose
Identifies team ownership for paths that do not meet condition a (payments directory after sdk/src/ or sdk/tests/) but may satisfy condition b (path starts with sdk/tests/) and lack directories generated/v2/models.

## When to Use
- Paths that do not match condition a
- Paths starting with sdk/tests/
- Paths lacking generated/v2/models directories

## Inputs / Expected Context
- File path string to analyze
- Result from payments-directory-check (if applicable)

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: check for condition a]
2. If payments-directory-check returns @example/payments, return that team
3. Else, check if path starts with sdk/tests/ (condition b)
4. Verify no directories named generated, v2, or models exist in the path
5. If both b is true and no c/d/e directories, return @example/core as default
6. Otherwise, evaluate remaining conditions (c/d/e, f) for team assignment

## Verification
- Confirm paths like sdk/tests/payments/custom/test.py (with no c/d/e) return @example/core
- Ensure paths matching condition a are redirected to payments-directory-check
- Validate paths with condition b but containing c/d/e are evaluated for other conditions

## Constraints / Guardrails
- Must evaluate payments-directory-check before any other conditions
- Cannot override condition a results
- Preserves original logic for non-a paths

## Output
- @example/payments if condition a is met
- @example/core if conditions b and no c/d/e are met
- Other team assignments based on remaining conditions
