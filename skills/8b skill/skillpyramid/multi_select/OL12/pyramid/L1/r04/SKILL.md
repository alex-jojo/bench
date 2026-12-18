---
name: multi-select-ol12-r04
description: |
  Ensures mandatory sections for onboarding workflows with conditional requirements
---

# Multi-Select OL12 R04

## Purpose
Determines required onboarding sections based on employee attributes, including mandatory and conditional requirements.

## When to Use
- When evaluating onboarding workflows with relocation, remote work, or anniversary dates
- For cases where cross-city moves or specific dates trigger additional requirements

## Inputs / Expected Context
- Employee attributes: cross_city_move, support_requested, normally_remote, start_date
- Onboarding workflow context

## Workflow
[reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]
1. Verify section 'a' (Appointment) is included via reuse
2. If start date aligns with company-defined anniversary (e.g., June 21), consider adding section 'y' ("Anniversary benefit")
3. Evaluate section 'f' ("Remote access") based on `normally_remote` status, though policy ambiguity exists
4. Add section 'e' ("Relocation support") if `cross_city_move` is true regardless of `support_requested`
5. Verify all additions against policy constraints and workflow requirements

## Verification
- Confirm section 'a' is present via reuse
- Validate conditional sections (e, y, f) against attribute values
- Ensure no policy violations or untested additions

## Constraints / Guardrails
- Cannot exclude section 'a' under any documented policy
- Section 'e' requires explicit cross-city move condition
- Section 'y' depends on untested anniversary date policy
- Section 'f' status remains unresolved due to policy ambiguity

## Output
- Onboarding draft with mandatory and conditionally required sections
- Verification confirmation of policy compliance
