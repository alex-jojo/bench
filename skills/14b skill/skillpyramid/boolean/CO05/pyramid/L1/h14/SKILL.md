---
name: CO-co05-h14
description: |
  Path-to-team mapping using prioritized hierarchical path evaluation
---

# Path-to-Team Mapping with Hierarchical Evaluation

## Purpose
Assign team ownership labels based on a prioritized evaluation of directory components and file attributes using a shared hierarchical evaluation framework.

## When to Use
When evaluating file paths to determine team ownership, particularly for paths involving generated, v2, models directories or .py files.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v1/custom/models/refund.py`)
- Access to the `hierarchical-path-evaluation` skill for structured analysis

## Workflow
[reuse skill: hierarchical-path-evaluation | when: path evaluation needed | provides: team ownership label]
- Delegates full path evaluation to the shared `hierarchical-path-evaluation` skill
- Applies the prioritized logic: payments directories > generated/v2/models > test paths > default labels

## Verification
- Confirm the reuse reference to `hierarchical-path-evaluation` is correctly implemented
- Validate that the shared skill's prioritized evaluation framework produces the same team assignments as original implementation
- Ensure payments directories still override generated/v2/models conditions through the shared logic

## Constraints / Guardrails
- Must maintain strict priority order of evaluation conditions as enforced by the shared skill
- Cannot assume default labels without explicit validation through the shared skill's output
- File extensions like .py must be evaluated through the shared skill's logic

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined through the hierarchical-path-evaluation framework
