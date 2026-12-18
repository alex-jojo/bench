---
name: multi-select-ol02-r07
description: |
  Onboarding Section Selection Based on Employee Attributes with Reuse
---

**Skill: Onboarding Section Selection Based on Employee Attributes**

**Supported Rules:**
1. **Appointment (a)** and **Remote Access (f)** are determined by the `appointment-remote-access` skill based on employee attributes.
2. **Training Schedule (c)** is required if the employee is not attending cohort training.
3. **Referral Award (x)** is always included in onboarding workflows.
4. **Anniversary Benefit (y)** is included for all new hires, regardless of tenure.

**Unresolved Cases:**  
- **Relocation Support (e):** Not added despite `cross_city_move` being true. This could reflect a policy exception (e.g., no support requested) or an untested rule.  
- **Equipment Handover (d):** Not added even though `company_equipment` is true. This may depend on unobserved conditions (e.g., equipment type) or an untested policy.  

**Observations:**  
- The trajectory confirms that sections a, c, x, and y are required under the given facts.  
- The policy allows for fixed sections (x) and conditionally dependent ones (c).  
- Untested possibilities (e.g., d or e) remain unresolved due to lack of explicit rules or evidence.  

**Citations:**  
- Trajectory IDs: R07 (steps 1–5, submission).  
- Observations: All added sections were rewarded, confirming their inclusion.

# Onboarding Section Selection Based on Employee Attributes

## Purpose
Selects onboarding sections based on employee attributes, delegating mandatory sections to a reusable skill.

## When to Use
- When selecting onboarding sections for an employee with known attributes.

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move or normally_remote | provides: a and/or f]
2. If `cohort_training = false`, add "c" (Training Schedule)
3. Add "x" (Referral Award)
4. Add "y" (Anniversary Benefit)
5. Exclude other sections based on policy rules

## Verification
Confirm "a" and/or "f" are present based on attribute values
Confirm "c" is present when cohort_training is false
Confirm "x" and "y" are always included
Ensure no other sections are included

## Constraints / Guardrails
- Relies on `appointment-remote-access` for mandatory sections
- Does not handle conditional requirements for other sections
- Must be used in conjunction with other section rules

## Output
Set containing "a", "f", "c", "x", and "y" based on attribute values
