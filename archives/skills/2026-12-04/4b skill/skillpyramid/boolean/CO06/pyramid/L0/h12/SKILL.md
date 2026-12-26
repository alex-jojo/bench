---
name: CO-co06-h12
description: |
  Applies team assignment logic to determine team ownership for file paths based on directory structure and filename rules.
---

# CO-co06-h12

## Purpose  
Uses the team-assignment logic to determine the correct team for file paths based on directory hierarchy and filename rules.

## When to Use  
- Paths requiring team assignment based on directory hierarchy and filename rules.

## Inputs / Expected Context  
- File path (e.g., `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts`).  

## Workflow  
1. [reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: file path | provides: team assignment]  
   - This skill systematically applies directory and filename rules to determine the correct team.  

## Verification  
- Confirm the team assignment by checking the output of the reuse reference.  
- Test with paths like `sdk/src/payments/...` (payments), `sdk/tests/...` (quality), `generated/...` (sdk-tooling), `v2/...` (core), `models/...` (core), and `.py` files (core).  

## Constraints / Guardrails  
- The reuse reference ensures adherence to the prioritized conditions (a → b → c → d → e → f).  
- The logic respects the strict order of conditions and overrides as defined.  

## Output  
Team assignment: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`, or default `@example/core`.
