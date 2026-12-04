---
name: CO-co03-h19
description: |
  **Provisional Skill for Path-to-Team Mapping** using shared evaluation logic
---

# Provisional Path-to-Team Mapping

## Purpose
Determine the correct team ownership for a file path using the standardized ordered evaluation of conditions a-f.

## When to Use
When mapping a file path to a team in the repository, following the predefined evaluation sequence of conditions a through f.

## Inputs / Expected Context
- A file path to evaluate
- The shared skill `ordered-path-evaluation` which contains the systematic evaluation logic

## Workflow
[reuse skill: ordered-path-evaluation | when: evaluating file path conditions | provides: team ownership determination]

## Verification
- Confirm that the shared skill `ordered-path-evaluation` is used as the authoritative source for condition evaluation
- Ensure no local logic overrides the shared evaluation sequence

## Constraints / Guardrails
- Always delegate to the shared `ordered-path-evaluation` skill
- Do not implement local evaluation logic for conditions a-f

## Output
- A team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) determined by the shared evaluation logic
