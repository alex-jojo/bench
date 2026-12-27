---
name: CO-co08-h01
description: |
  If a file path contains a directory named `v2`, the team is `@example/core`. This is confirmed by the feedback ruling out `@example/sdk-tooling` for this path. The presence of `v2` (condition d) takes precedence over other conditions. [reuse skill: directory-structure-analysis | when: path contains v2 directory | provides: team assignment based on directory structure]
---

# CO-co08-h01

## Purpose
Determines team ownership for file paths containing the `v2` directory component.

## When to Use
When evaluating file paths that include a `v2` directory in their structure.

## Inputs / Expected Context
- File path string
- Directory-structure-analysis skill for path validation

## Workflow
1. Check if the file path contains a `v2` directory component.
2. Delegate to `directory-structure-analysis` to determine the team based on directory structure rules.
3. Return the team assignment from the analysis.

## Verification
- Test paths like `sdk/src/orders/v2/...` → `@example/core`
- Ensure `v2` takes precedence over other conditions like `models` or `generated`

## Constraints / Guardrails
- Only applies to paths with `v2` in the directory structure
- Delegates to `directory-structure-analysis` for consistent team assignment

## Output
Team assignment: `@example/core` when `v2` directory is present in the path
