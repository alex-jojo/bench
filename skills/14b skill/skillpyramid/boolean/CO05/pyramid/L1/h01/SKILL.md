---
name: CO-co05-h01
description: |
  Delegates team assignment decisions to hierarchical path evaluation logic
---

# Path Evaluation for Team Assignment (CO-co05-h01)

## Purpose
Determine team ownership for a file path using a prioritized evaluation framework that checks directory structure and file attributes in a strict order.

## When to Use
When evaluating file paths to assign ownership to @example/payments, @example/sdk-tooling, @example/core, or @example/quality based on hierarchical path analysis.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v2/generated/models/refund.py`)
- Knowledge of directory structure and file naming conventions

## Workflow
[reuse skill: hierarchical-path-evaluation | when: path evaluation needed | provides: team assignment logic]

## Verification
- Confirm that payments directories override generated/models directories as per shared evaluation rules
- Validate that test paths (sdk/tests/) are correctly prioritized in evaluation
- Ensure default assignments align with hierarchical logic

## Constraints / Guardrails
- Follow strict evaluation order: payments > generated/models > test paths > defaults
- File extensions (e.g., .py) are secondary to directory-based rules
- Maintain consistency with shared evaluation framework's prioritization

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by hierarchical path evaluation rules
