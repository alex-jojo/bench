---
name: CO-co11-h12
description: |
  Apply priority-based path-to-team mapping for sdk/tests/payments/ paths
---

# SDK Tests Payments Team Mapping

## Purpose
Determine team ownership for file paths in `sdk/tests/payments/...` by delegating to the shared `priority-based-path-to-team-mapping` logic with specific contextual constraints.

## When to Use
When analyzing file paths that start with `sdk/tests/payments/` to assign them to teams like @example/payments, @example/sdk-tooling, @example/quality, or @example/core.

## Inputs / Expected Context
- A file path string starting with `sdk/tests/payments/`
- Reuse of the `priority-based-path-to-team-mapping` skill

## Workflow
[reuse skill: priority-based-path-to-team-mapping | when: file path starts with sdk/tests/payments/ | provides: team ownership determination]

## Verification
Confirm that paths meeting condition a (payments directory) are assigned to @example/payments even if they contain generated/v2/models. Verify that paths starting with sdk/tests/ and containing generated/v2/models with .py files are assigned to @example/sdk-tooling. Ensure paths with generated/v2/models but no sdk/tests/ prefix are assigned to @example/core.

## Constraints / Guardrails
- Follow the strict priority hierarchy defined in the shared skill (a > b > c/d/e > f)
- Do not assume .py files in sdk/src/ paths map to @example/sdk-tooling unless condition b is met
- Avoid using @example/core as a default for paths outside sdk/ or without generated/v2/models

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) based on the priority hierarchy defined in the shared skill.
