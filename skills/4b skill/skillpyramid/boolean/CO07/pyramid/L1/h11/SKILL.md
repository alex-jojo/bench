---
name: CO-co07-h11
description: |
  Determines the correct team for a file path by delegating to a standardized skill that evaluates conditions in a specified order.
---

# CO-co07-h11  

## Purpose  
Delegates path team determination to a standardized skill that evaluates conditions in a specified order.  

## When to Use  
- When resolving team ownership for file paths in a repository.  
- When the path structure requires analysis against predefined conditions.  

## Inputs / Expected Context  
- A file path string (e.g., `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`).  

## Workflow  
1. [reuse skill: path-team-determination | when: determining team for path | provides: team determination]  
2. The skill evaluates the path against conditions (a → b → c → d → e → default) and returns the correct team label.  

## Verification  
- Test with `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` (should return `@example/core`).  
- Test with `sdk/src/payments/v1/models/refund.py` (should return `@example/payments`).  

## Constraints / Guardrails  
- Conditions are evaluated in order: a (payments directory), b (tests prefix), c (generated), d (v2), e (models), then default.  
- File extensions (e.g., `.test.ts`) do not override condition evaluation.  

## Output  
- The correct team label (`@example/payments`, `@example/quality`, `@example/core`) based on the path structure.
