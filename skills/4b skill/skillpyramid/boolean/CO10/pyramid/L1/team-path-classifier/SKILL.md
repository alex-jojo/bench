---
name: team-path-classifier
description: |
  Abstract skill for classifying repository paths into teams based on hierarchical path conditions.
---

# Team Path Classifier

## Purpose
Determine team ownership for repository paths by evaluating directory structure and file extensions against a prioritized condition hierarchy.

## When to Use
- Path classification for team assignment in codebase organization
- Determining repository module ownership based on file location
- Resolving team ownership for code quality, core, and tooling modules

## Inputs / Expected Context
- File path relative to repository root
- File extension (for .py detection)
- Directory structure containing payments, tests, generated, v2, models, etc.

## Workflow
1. Check if path starts with `sdk/tests/` → assign to @example/quality
2. If not, check if directory immediately after `sdk/src/` is `payments` → assign to @example/payments
3. If not, check for any occurrence of `generated`, `v2`, or `models` directories → assign to @example/sdk-tooling
4. If none of the above conditions apply → default to @example/core

## Verification
- Confirm team assignment matches the first true condition in the evaluation order
- Validate that deeper directory components (e.g., `generated/models`) do not override higher-priority conditions
- Ensure .py files are only considered when no other conditions apply

## Constraints / Guardrails
- Conditions must be evaluated in strict priority order
- `sdk/tests/` always overrides other conditions
- `generated`, `v2`, and `models` directories at any depth override lower-priority conditions
- Default applies only when no conditions are met

## Output
Team assignment based on path structure:
- @example/quality for `sdk/tests/` paths
- @example/payments for `sdk/src/payments/` paths
- @example/sdk-tooling for paths containing `generated`, `v2`, or `models` directories
- @example/core for all other paths
