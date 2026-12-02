---
name: CO-co11-h01
description: |
  Identifies the team for files in the sdk/src/payments/ directory structure by delegating to a dedicated module identifier skill.
---

# CO-co11-h01

## Purpose
Identifies the team for files in the sdk/src/payments/ directory structure by delegating to a dedicated module identifier skill.

## When to Use
- File paths starting with sdk/src/payments/
- Paths where the directory immediately after sdk/src/ is payments

## Inputs / Expected Context
- File path relative to sdk/src/
- Directory structure containing payments as the immediate child of sdk/src/

## Workflow
1. Check if the path starts with sdk/src/payments/.
2. [reuse skill: payments-module-identifier | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team ownership]
3. Ignore deeper directories like v2, generated, or models in this context.

## Verification
- Confirm the directory structure matches sdk/src/payments/.
- Ensure the payments-module-identifier skill correctly identifies the team.

## Constraints / Guardrails
- Only applies to paths starting with sdk/src/payments/.
- Does not override other conditions if payments is not the immediate child directory.

## Output
@example/payments when the path starts with sdk/src/payments/
