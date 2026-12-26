---
name: co-co05-h16
description: |
  Delegates team assignment decisions to the hierarchical path evaluation framework for file ownership determination.
---

# Path Evaluation Delegation

## Purpose
Route file path evaluation to the shared hierarchical-path-evaluation skill for team ownership determination based on directory structure and file attributes.

## When to Use
When processing file paths to assign team labels, particularly for paths involving `sdk/src/`, `sdk/tests/`, or directory components like `generated`, `v2`, or `models`.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v2/generated/models/refund.py`)
- The hierarchical-path-evaluation skill must be available for reuse

## Workflow
[reuse skill: hierarchical-path-evaluation | when: file path evaluation needed | provides: team ownership label]

## Verification
- Confirm the hierarchical-path-evaluation skill returns the correct team label based on prioritized conditions
- Validate that payment directories override generated/models directories as per shared rules

## Constraints / Guardrails
- Must ensure the hierarchical-path-evaluation skill is up-to-date with the latest evaluation rules
- Avoid duplicating path evaluation logic in this skill

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the shared hierarchical path evaluation framework.
