---
name: co-co03-h20
description: |
  Determine team ownership for file paths using ordered condition evaluation
---

# File Path Ownership Determination

## Purpose
Delegate file path ownership evaluation to the shared ordered-path-evaluation logic

## When to Use
When determining team ownership for a file path in the repository

## Inputs / Expected Context
- File path to evaluate

## Workflow
1. [reuse skill: ordered-path-evaluation | when: file path evaluation | provides: team ownership determination]

## Verification
- Confirm the evaluation order (a → b → c → d → e → f) is enforced by the shared skill
- Validate that condition a takes precedence over generated/v2/models/.py patterns

## Constraints / Guardrails
- Must follow the exact evaluation sequence defined in ordered-path-evaluation
- Cannot override condition a with other patterns

## Output
Team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) determined by the shared evaluation logic
