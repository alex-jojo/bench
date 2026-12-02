---
name: co-co10-h17
description: |
  Determines team ownership for paths containing `generated` directories by reusing the shared path-team-assignment logic.
---

# Path Team Assignment for Generated Directories

## Purpose
Assigns team ownership to files in `generated` directories using the shared path evaluation logic.

## When to Use
- When determining ownership for files in directories named `generated`
- When paths contain `generated` at any depth within `sdk/src/` or `sdk/tests/`

## Inputs / Expected Context
- File path string
- The shared path-team-assignment skill for condition evaluation

## Workflow
[reuse skill: path-team-assignment | when: path contains `generated` directory | provides: team ownership based on priority rules]

## Verification
- Confirm paths like `sdk/src/orders/v1/generated/file.py` return @example/sdk-tooling
- Validate `sdk/tests/generated/models/file.py` returns @example/sdk-tooling

## Constraints / Guardrails
- Relies on the shared path-team-assignment logic for priority evaluation
- Only applies when `generated` directories are present
- Does not handle nested `payments` directories or ambiguous path structures

## Output
- Team label: @example/sdk-tooling (when `generated` directories are present and no higher-priority conditions apply)
