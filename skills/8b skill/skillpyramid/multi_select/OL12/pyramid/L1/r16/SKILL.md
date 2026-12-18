---
name: multi-select-ol12-r16
description: |
  Adds required sections for cross-city moves with relocation support, leveraging a standardized appointment requirement
---

# Multi-Select OL12 R16

## Purpose
Adds required sections for cross-city moves with relocation support, leveraging a standardized appointment requirement.

## When to Use
- When `cross_city_move = true` and `support_requested = true`
- During onboarding workflows requiring mandatory appointment and relocation support

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `support_requested` (boolean)
- Onboarding workflow initiation

## Workflow
[reuse skill: always-appointment | when: initiating onboarding | provides: Appointment (a)]
1. Add **b (Onboarding contact)**  
2. Add **e (Relocation support)**  
3. Evaluate conditionally required sections (**c**, **d**, **f**) based on facts  
4. Avoid adding **x** and **y** unless explicit policy justification exists  

## Verification
- Confirm **a** is included via reuse reference  
- Validate **b** and **e** are added  
- Ensure conditional sections (**c**, **d**, **f**) align with facts  
- Confirm **x** and **y** are excluded unless policy explicitly requires them  

## Constraints / Guardrails
- **a** cannot be excluded under any policy (enforced via reuse)  
- **x** and **y** require explicit policy linkage to facts  
- Conditional sections (**c**, **d**, **f**) must be evaluated against facts  
- No dependencies affect **a**'s inclusion  
- **e** is only required when `support_requested = true` and `cross_city_move = true`
