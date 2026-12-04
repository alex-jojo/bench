---
name: CO-co11-h20
description: |
  Use priority-based rule hierarchy to assign paths to @example/sdk-tooling when conditions apply.
---

# Path-to-Team Mapping for SDK-Tooling

## Purpose
Determine if a file path should be assigned to @example/sdk-tooling using a prioritized evaluation of directory components and filename patterns.

## When to Use
When analyzing file paths that might belong to @example/sdk-tooling, particularly those involving generated code, versioned directories, or specific filename extensions.

## Inputs / Expected Context
- A file path string
- Knowledge of directory structure components (`generated`, `v2`, `models`)
- Filename extension (e.g., `.py`)

## Workflow
[reuse skill: priority-based-path-to-team-mapping | when: evaluating file path ownership | provides: team assignment based on priority rules]

## Verification
Confirm that the shared skill correctly assigns paths meeting condition a (payments directory) to @example/payments and excludes them from @example/sdk-tooling. Verify that the shared skill assigns paths starting with `sdk/tests/` and containing `generated`/`v2`/`models` with `.py` files to @example/sdk-tooling. Ensure the shared skill assigns paths with `generated`/`v2`/`models` but no `sdk/tests/` prefix to @example/core.

## Constraints / Guardrails
- Follow the strict priority hierarchy defined in the shared skill `priority-based-path-to-team-mapping`.
- Do not assume `.py` files in `sdk/src/` paths map to @example/sdk-tooling unless the shared skill's condition b is met.
- Avoid using @example/core as a default for paths outside `sdk/` or without `generated`/`v2`/`models` as governed by the shared skill.

## Output
A team label (`@example/sdk-tooling` or other teams) based on the priority hierarchy defined in the shared skill.
