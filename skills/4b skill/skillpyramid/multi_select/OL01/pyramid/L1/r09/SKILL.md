---
name: multi-select-ol01-r09
description: |
  Adds required onboarding sections based on employee facts through reusable skill delegation
---

# Multi-Select Onboarding Sections  

## Purpose  
Delegates section selection to a specialized skill that applies sections based on employee facts, ensuring policy alignment.  

## When to Use  
When determining which onboarding sections to add for an employee based on their specific facts.  

## Inputs / Expected Context  
- `cohort_training` (boolean)  
- `company_equipment` (boolean)  
- `cross_city_move` (boolean)  
- `support_requested` (boolean)  
- `normally_remote` (boolean)  

## Workflow  
[reuse skill: onboarding-requirements | when: facts provided | provides: a, c, d, f]  

## Verification  
Confirm that sections `a`, `c`, `d`, and `f` are added only when their corresponding facts are true, and no other sections are included.  

## Constraints / Guardrails  
- Only applies when all required facts are explicitly provided.  
- Does not add sections `b`, `e`, `x`, or `y` unless explicitly required by policy.  
- Ensures no untested possibilities are included.  

## Output  
A draft containing exactly the sections `a`, `c`, `d`, and `f` when their facts are true, in any order.
