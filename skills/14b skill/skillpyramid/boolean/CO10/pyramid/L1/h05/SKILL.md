---
name: CO-co10-h05
description: |
  Determine team ownership for SDK test paths with models directory or payments subdirectory
---

# Determine SDK Test Path Ownership

## Purpose
Assign ownership to @example/quality if path starts with `sdk/tests/` and contains `models`, otherwise delegate payments check to shared atomic skill

## When to Use
Use when evaluating file paths in `sdk/tests/` directories for team assignment

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. Split path on `/` to identify directory components
2. If path starts with `sdk/tests/` **and** contains `models` directory component:
   - Assign **@example/quality**
3. Else:
   - [reuse skill: check-immediate-payments-directory | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team assignment to @example/payments]
4. If no conditions match, default to **@example/core**

## Verification
- Confirm `sdk/tests/` + `models` → @example/quality
- Validate payments directory check uses shared atomic skill
- Ensure fallback to @example/core when no conditions match

## Constraints / Guardrails
- Only applies to `sdk/tests/` paths
- Models directory check takes precedence over payments check
- Payments check uses standardized atomic skill

## Output
Team label (@example/quality, @example/payments, or @example/core) based on path evaluation
