---
name: CO-co05-h15
description: |
  File Ownership Assignment with Hierarchical Path Evaluation
---

# File Ownership Assignment with Hierarchical Path Evaluation

## Purpose
Delegate file ownership determination to a shared hierarchical path evaluation framework that prioritizes payments modules, generated/tooling directories, test paths, and file attributes.

## When to Use
When assigning team labels to files based on their directory structure and file attributes, relying on a standardized evaluation process.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v2/generated/models/refund.py`)
- Access to the `hierarchical-path-evaluation` skill for automated decision-making

## Workflow
1. [reuse skill: hierarchical-path-evaluation | when: file path evaluation | provides: team ownership label]
2. Apply the returned label from the hierarchical path evaluation process directly to the file.

## Verification
- Confirm that the reuse reference to `hierarchical-path-evaluation` is correctly implemented
- Validate that the resulting team label aligns with the prioritized rules for the given path
- Ensure that payments directories override generated/v2/models directories, and test paths take precedence

## Constraints / Guardrails
- Must maintain strict priority order: payments > generated/v2/models > test paths > file attributes
- Cannot assume default labels without explicit validation through the shared evaluation framework
- File extensions (e.g., `.py`) must be evaluated through the shared skill's structured workflow

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the hierarchical path evaluation framework.
