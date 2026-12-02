---
name: CO-co06-h13
description: |
  Delegates team assignment to the shared team-assignment-based-on-directory-structure-and-filename-suffix skill for consistent path-based team determination.
---

# CO-co06-h13: Team Assignment via Directory Rules

## Purpose  
Delegates team assignment decisions to a shared skill that applies directory and filename rules systematically.

## When to Use  
- File paths require team assignment based on directory structure (payments, tests, generated, v2, models) and filename suffix (.py).

## Inputs / Expected Context  
- File path (e.g., `sdk/src/payments/v2/codecs/refund_codec.py`).

## Workflow  
[reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: file path | provides: team assignment]

## Verification  
- Confirm team assignment matches the shared skill's logic for paths like `sdk/src/payments/...`, `sdk/tests/...`, `generated/...`, `v2/...`, `models/...`, and `.py` files.

## Constraints / Guardrails  
- Relies on the shared skill's strict condition order (a → b → c → d → e → f).  
- Overrides no logic; simply delegates to the shared team-assignment skill.

## Output  
Team assignment: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`, or default `@example/core`.
