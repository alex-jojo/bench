---
name: CO-co06-h20
description: |
  Determines team ownership for file paths containing a 'models' directory component using a shared reuse pattern.
---

# CO-co06-h20: Models Directory Team Assignment

## Purpose  
Delegates team assignment for file paths containing a 'models' directory component using a shared reuse pattern.

## When to Use  
- Paths with 'models' as a directory component (e.g., `sdk/src/orders/v1/custom/models/dispatch.py`).  

## Inputs / Expected Context  
- File path containing a directory named 'models' (e.g., `sdk/src/payments/v2/models/refund.py`).  

## Workflow  
[reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: path contains 'models' directory | provides: team assignment via directory structure and filename rules]

## Verification  
- Confirms team is `@example/core` when 'models' directory is present.  
- Validates that no other conditions (payments, tests, generated, v2) override this rule.  

## Constraints / Guardrails  
- Only applies when 'models' is a directory component, not a filename.  
- Follows strict condition order from the shared team-assignment skill.  

## Output  
Team assignment: `@example/core` for paths with 'models' directory component.
