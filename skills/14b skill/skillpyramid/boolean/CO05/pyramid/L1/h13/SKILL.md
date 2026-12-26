---
name: CO-co05-h13
description: |
  Delegates team assignment to hierarchical path evaluation framework for generated/v2/models directories.
---

# Generated/Tooling Path Evaluation

## Purpose
Assign files containing `generated`, `v2`, or `models` directories to `@example/sdk-tooling` using the prioritized hierarchical path evaluation framework.

## When to Use
When a file path contains any of the directories `generated`, `v2`, or `models` at any depth, and no higher-priority conditions (like `payments` directories) are present.

## Inputs / Expected Context
- A file path string containing `generated`, `v2`, or `models` at any depth
- Context from hierarchical-path-evaluation skill for prioritized condition checking

## Workflow
[reuse skill: hierarchical-path-evaluation | when: path includes generated/v2/models | provides: team assignment based on hierarchical rules]

## Verification
- Confirm that the hierarchical-path-evaluation framework correctly identifies and applies the `generated`/`v2`/`models` condition before lower-priority rules
- Validate that `@example/sdk-tooling` is assigned when these directories are present and no higher-priority conditions override them

## Constraints / Guardrails
- This skill only applies when the hierarchical-path-evaluation framework determines that `generated`, `v2`, or `models` directories are the first-matching condition
- Does not override higher-priority rules like `payments` directories or test path conditions

## Output
Team label `@example/sdk-tooling` when the hierarchical-path-evaluation framework identifies `generated`, `v2`, or `models` directories as the first-matching condition
