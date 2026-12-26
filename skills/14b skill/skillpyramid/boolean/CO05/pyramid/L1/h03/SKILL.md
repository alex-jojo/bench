---
name: CO-co05-h03
description: |
  Delegates team assignment for test files with generated/v2/models directories to the hierarchical path evaluation framework.
---

# Test File Evaluation with Generated/Tooling Directories

## Purpose
Assign ownership to @example/quality for test files containing `generated`, `v2`, or `models` directories using the shared hierarchical path evaluation logic.

## When to Use
When evaluating file paths starting with `sdk/tests/` that include `generated`, `v2`, or `models` directories at any depth.

## Inputs / Expected Context
- A file path string starting with `sdk/tests/`
- Presence of `generated`, `v2`, or `models` in any directory component

## Workflow
1. [reuse skill: hierarchical-path-evaluation | when: path starts with `sdk/tests/` and contains `generated`/`v2`/`models` | provides: team assignment based on hierarchical evaluation]

## Verification
- Confirm the reuse reference correctly delegates to the shared hierarchical evaluation logic
- Validate that the evaluation order respects payments > generated/v2/models > test-specific rules

## Constraints / Guardrails
- Do not override the shared evaluation framework's prioritization rules
- Ensure test paths with generated/v2/models are correctly assigned to @example/quality via the shared logic

## Output
Team label (`@example/quality`) determined through the hierarchical path evaluation framework for test files with `generated`/`v2`/`models` directories.
