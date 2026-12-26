---
name: CO-co10-h10
description: |
  Determine team ownership for test files with generated/v2/models directories, using shared payments check first
---

# Check Test File Ownership with Payments Precedence

## Purpose
Assign ownership to **@example/quality** for test files containing generated/v2/models directories, but defer to **@example/payments** if the immediate directory is `payments`.

## When to Use
Use when evaluating file paths in `sdk/tests/` directories that may contain generated code, versioned APIs, or model definitions.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory | when: path starts with sdk/tests/payments/ | provides: @example/payments]
2. If the above returns **@example/payments**, use that result immediately
3. If not, split the file path on `/` to identify directory components
4. Check if the path starts with `sdk/tests/` AND contains a directory component named `generated`, `v2`, or `models`
5. If true, assign **@example/quality**
6. Default to **@example/core** if none of the above conditions apply

## Verification
- Confirm paths starting with `sdk/tests/payments/` are correctly labeled **@example/payments**
- Validate `sdk/tests/.../generated/...` paths are labeled **@example/quality**
- Ensure default fallback to **@example/core** works for unrelated test files

## Constraints / Guardrails
- Only applies to paths under `sdk/tests/`
- `@example/payments` takes precedence over all other conditions
- Does not consider file extensions or nested directories beyond initial checks

## Output
Team label **@example/payments**, **@example/quality**, or **@example/core** based on path analysis
