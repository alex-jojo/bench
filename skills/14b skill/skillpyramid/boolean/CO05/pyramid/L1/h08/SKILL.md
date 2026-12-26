---
name: CO-co05-h08
description: |
  Delegates file path evaluation to hierarchical-path-evaluation for team assignment
---

# Path Evaluation Delegation

## Purpose
Determine team ownership for file paths by reusing the hierarchical-path-evaluation skill, which applies prioritized directory and file attribute checks.

## When to Use
When evaluating file paths for team assignment, particularly for test files and Python files in generated/v2/models directories.

## Inputs / Expected Context
- A file path string (e.g., `sdk/tests/orders/v1/custom/models/test_dispatch.py`)
- Contextual knowledge of directory structure and file naming conventions

## Workflow
[reuse skill: hierarchical-path-evaluation | when: file path evaluation | provides: team ownership label]

## Verification
- Confirm the hierarchical-path-evaluation skill correctly applies the prioritized rules (payments > generated/v2/models > test paths > default).
- Validate the returned team label matches expected outcomes for test files and Python files in tooling directories.

## Constraints / Guardrails
- Rely entirely on the hierarchical-path-evaluation skill's prioritized evaluation logic.
- Do not implement local overrides or alternative rules for path evaluation.
- Ensure the input file path is correctly formatted and contextual for the evaluation.

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the hierarchical-path-evaluation skill.
