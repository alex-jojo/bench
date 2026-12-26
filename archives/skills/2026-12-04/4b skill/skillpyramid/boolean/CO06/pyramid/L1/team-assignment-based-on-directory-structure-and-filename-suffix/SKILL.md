---
name: team-assignment-based-on-directory-structure-and-filename-suffix
description: |
  Systematically applies prioritized directory and filename rules to assign file paths to specific teams.
---

# Team Assignment Based on Directory Structure and Filename Suffix

## Purpose  
Delegates team assignment decisions to a shared logic system that evaluates directory structure and filename suffix in prioritized order.

## When to Use  
- Paths requiring team assignment based on directory hierarchy (payments, tests, generated, v2, models) and filename suffix (.py).

## Inputs / Expected Context  
- File path (e.g., `sdk/src/payments/v2/codecs/refund_codec.py`).

## Workflow  
1. Evaluate directory structure:  
   - If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.  
   - If path starts with `sdk/tests/`, assign to `@example/quality`.  
   - If directory contains `generated/`, assign to `@example/sdk-tooling`.  
   - If directory contains `v2/` or `models/`, assign to `@example/core`.  
   - If filename ends with `.py`, assign to `@example/core`.  
   - Default: `@example/core`.

## Verification  
- Confirm team assignment matches expected labels via feedback.  
- Test with paths like `sdk/src/payments/...` (payments), `sdk/tests/...` (quality), `generated/...` (sdk-tooling), `v2/...` (core), `models/...` (core), and `.py` files (core).

## Constraints / Guardrails  
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- `payments` directories under `sdk/src/` or `sdk/tests/` override other conditions.  
- `.py` files only override if no other conditions apply.

## Output  
Team assignment: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`, or default `@example/core`.
