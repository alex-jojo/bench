---
name: CO-co05-h10
description: |
  **Provisional Skill:**
---

Delegates hierarchical path evaluation to determine team ownership using a prioritized framework for file path analysis.

# Hierarchical Path Evaluation (Delegated)

## Purpose
Leverage a shared atomic capability to determine team ownership for file paths based on directory structure and file attributes.

## When to Use
When evaluating file paths to assign ownership to teams like @example/payments, @example/sdk-tooling, @example/core, or @example/quality.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v2/generated/models/refund.py`)
- Knowledge of directory structure and file naming conventions

## Workflow
[reuse skill: hierarchical-path-evaluation | when: evaluating file paths for team assignment | provides: team label determination]

## Verification
- Confirm that the shared evaluation logic correctly applies prioritized rules (e.g., `payments` directories override `generated`/`models`).
- Validate that the final team assignment aligns with the shared framework's prioritized conditions.

## Constraints / Guardrails
- Trust the shared logic to enforce strict evaluation order; avoid duplicating or overriding its rules.
- Ensure contextual inputs (e.g., file paths) are correctly passed to the shared evaluation skill.

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the shared hierarchical evaluation of the file path.
