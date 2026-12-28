---
name: path-based-team-assignment
description: |
  Determines team ownership based on file path structure using prioritized conditions
---

# Path-Based Team Assignment

## Purpose
Assigns file paths to teams based on directory structure and filename rules with prioritized condition checks.

## When to Use
- When determining team ownership for file paths in SDK source/test directories
- When path structure contains specific directory components
- When filename extensions indicate language-specific handling

## Inputs / Expected Context
- File path string (e.g., "sdk/src/payments/v1/generated/models/refund.py")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
1. Check condition a: Directory after sdk/src/ or sdk/tests/ is exactly "payments"
   - If true → team: @example/payments
2. Else check condition b: Path starts with "sdk/tests/"
   - If true → team: @example/quality
3. Else check condition c: Contains directory "generated"
   - If true → team: @example/sdk-tooling
4. Else check condition d: Contains directory "v2"
   - If true → team: @example/core
5. Else check condition e: Contains directory "models"
   - If true → team: @example/core
6. Else use default: @example/core

## Verification
- Confirm team assignment matches observed feedback for test cases
- Validate condition priority order (a > b > c > d > e > default)
- Ensure filename extensions (e.g., .py) are only relevant for condition f

## Constraints / Guardrails
- Conditions must be evaluated in strict priority order
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)
- Default applies only when none of the conditions are met

## Output
- Team assignment label (@example/payments, @example/quality, @example/sdk-tooling, @example/core)
