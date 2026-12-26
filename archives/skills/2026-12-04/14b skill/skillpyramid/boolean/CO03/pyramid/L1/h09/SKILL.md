---
name: CO-co03-h09
description: |
  Delegates path evaluation to shared ordered condition logic
---

# Generated File Ownership Rule

## Purpose
Determine team ownership for files in generated directories using shared path evaluation logic

## When to Use
When evaluating file paths that contain the directory component `generated`

## Inputs / Expected Context
- File path to evaluate
- Knowledge of the shared condition evaluation order (a → b → c/d/e/f)

## Workflow
[reuse skill: ordered-path-evaluation | when: path contains generated | provides: team ownership determination]

## Verification
- Confirm that generated directories are evaluated before payments modules
- Ensure the shared evaluation order is respected in all cases

## Constraints / Guardrails
- Only applies to paths containing the `generated` directory component
- Relies on the shared skill's complete condition evaluation sequence

## Output
Team ownership label based on shared path evaluation logic
