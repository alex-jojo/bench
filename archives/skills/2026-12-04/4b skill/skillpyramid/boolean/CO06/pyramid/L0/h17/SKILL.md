---
name: CO-co06-h17
description: |
  Determines team assignment for test files using directory structure and filename rules via shared analysis skill.
---

# CO-co06-h17: Team Assignment for Test Files

## Purpose  
Delegates team assignment for test files based on directory structure and filename rules using a shared analysis skill.

## When to Use  
- File paths in `sdk/tests/` directories requiring team assignment.  
- Paths with `payments` as an immediate subdirectory after `sdk/tests/`.  

## Inputs / Expected Context  
- File path (e.g., `sdk/tests/payments/v2/generated/models/refund.test.ts`).  

## Workflow  
[reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: path starts with sdk/tests/ and next directory is payments | provides: team assignment based on directory structure and filename suffix]  

## Verification  
- Confirm the reuse skill correctly identifies `@example/payments` for paths meeting condition a.  
- Validate that other conditions (c, d, e, f) do not override when condition a is met.  

## Constraints / Guardrails  
- Relies on the ordered conditions from the reused skill (a → b → c → d → e → f).  
- Assumes the reused skill’s logic is correctly implemented.  

## Output  
Team assignment: `@example/payments` for paths starting with `sdk/tests/payments/`.
