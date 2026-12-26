---
name: CO-co06-h01
description: |
  Delegates team assignment for paths under `sdk/src/payments/` to the centralized rule-based team assignment skill.
---

# CO-co06-h01: Team Assignment for Payments Directory

## Purpose  
Delegates team assignment for paths under `sdk/src/payments/` to a centralized rule-based skill.

## When to Use  
- Paths in `sdk/src/payments/` directory structure.  

## Inputs / Expected Context  
- File path (e.g., `sdk/src/payments/v2/codecs/refund_codec.py`).  

## Workflow  
[reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: path starts with sdk/src/payments/ | provides: team assignment based on directory and filename rules]

## Verification  
- Confirms team assignment for `sdk/src/payments/...` paths via centralized logic.  

## Constraints / Guardrails  
- Relies on the team assignment skill's prioritized conditions (a → b → c → d → e → f).  
- `payments` directories under `sdk/src/` always map to `@example/payments`.  

## Output  
Team assignment: `@example/payments` for paths in `sdk/src/payments/` directory.
