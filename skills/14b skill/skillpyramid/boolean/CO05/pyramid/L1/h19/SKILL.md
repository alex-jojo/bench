---
name: CO-co05-h19
description: |
  Evaluate test paths with models directory using hierarchical path evaluation for team assignment.
---

# Test Path Evaluation with Models Directory

## Purpose
Assign team ownership for file paths starting with `sdk/tests/` and containing `models` directories by delegating to a shared hierarchical evaluation framework.

## When to Use
When evaluating file paths in test directories (`sdk/tests/`) that include `models` at any depth, requiring team assignment based on structured path analysis.

## Inputs / Expected Context
- A file path string (e.g., `sdk/tests/payments/v2/custom/models/refund.test.ts`)
- Knowledge of directory structure and file naming conventions

## Workflow
1. **Delegate to Shared Evaluation**: [reuse skill: hierarchical-path-evaluation | when: evaluating test paths with models | provides: team assignment based on hierarchical rules]
2. **Confirm Contextual Priority**: Ensure the shared evaluation correctly applies `sdk/tests/` priority over `generated`/`models` in test contexts, as enforced by the shared framework.

## Verification
- Confirm the shared evaluation correctly applies `sdk/tests/` priority over `generated`/`models` in test contexts.
- Validate that the output aligns with the shared framework's prioritized rules for the given path.

## Constraints / Guardrails
- Rely on the shared evaluation's strict priority order: `payments` > `generated`/`v2`/`models` > `sdk/tests/` > default.
- Avoid overriding the shared framework's logic for directory precedence or file attribute handling.

## Output
A team label (`@example/sdk-tooling` or others) determined by the shared hierarchical evaluation of the file path.
