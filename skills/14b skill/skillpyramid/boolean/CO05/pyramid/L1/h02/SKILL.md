---
name: CO-co05-h02
description: |
  Fallback team assignment using hierarchical path evaluation
---

# Fallback Team Assignment with Reuse

## Purpose
Determine team ownership for file paths using hierarchical-path-evaluation, with default outcomes managed by the shared evaluation logic.

## When to Use
When evaluating file paths that require a fallback team assignment after prioritized condition checks.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/core/utils/config.py`)
- Reuse of `hierarchical-path-evaluation` for prioritized condition checks

## Workflow
1. [reuse skill: hierarchical-path-evaluation | when: file path evaluation | provides: team label]

## Verification
- Confirm that the hierarchical-path-evaluation skill is applied and returns a valid team label.
- Validate that fallback defaults (`@example/core` or `@example/quality`) are handled exclusively by the shared evaluation logic.

## Constraints / Guardrails
- Do not implement fallback logic locally; rely entirely on hierarchical-path-evaluation's output.
- Ensure the file path is correctly passed to the hierarchical-path-evaluation skill.

## Output
A team label (`@example/core` or `@example/quality`) determined by the hierarchical-path-evaluation's default rules.
