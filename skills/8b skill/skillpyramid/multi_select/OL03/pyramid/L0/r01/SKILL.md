---
name: multi-select-ol03-r01
description: |
  **Skill: Provisional Rules for Section Selection**
---

**Skill: Provisional Rules for Section Selection**  
**Established Observations:**  
- **Section 'y' (Anniversary benefit)** is required when `normally_remote` is **true** (confirmed by the trajectory, as the employee works remotely).  
- **Section 'a' (Appointment)** is added by default for new hires, as it was included in the successful draft.  
- **Section 'e' (Relocation support)** was added despite `support_requested` and `cross_city_move` both being **false**, indicating an untested possibility. The policy may allow 'e' under other conditions (e.g., company equipment issuance or training attendance), but this remains unresolved.  

**Untested Possibilities:**  
- Could 'e' be triggered by `cohort_training` being true? The trajectory includes 'e' alongside `cohort_training` = true, but this lacks explicit policy linkage.  
- Could 'y' depend on other factors (e.g., tenure, role type)? The example only ties 'y' to `normally_remote`.  

**Excluded Cases:**  
- **Section 'd' (Equipment handover)** was not added despite `company_equipment` being true. This suggests the policy for 'd' may depend on additional criteria (e.g., remote work status) or is optional.  
- **Section 'c' (Training schedule)** was not added despite `cohort_training` being true, implying it may not be required for all training types.  

**Unresolved Alternatives:**  
- The inclusion of 'e' without `support_requested` or `cross_city_move` could reflect a policy loophole, an error, or an unrecorded condition (e.g., company-wide relocation support).  
- The absence of 'd' despite `company_equipment` = true may indicate a dependency on remote work status (since the employee is remote).  

**Note:** This example does not establish universal rules. Further cases are needed to confirm or refute these patterns.

## Purpose
Applies provisional rules for selecting onboarding sections based on employee attributes

## When to Use
When determining required sections for an onboarding work order

## Inputs / Expected Context
- `normally_remote` (boolean)
- `cohort_training` (boolean)
- `company_equipment` (boolean)
- `support_requested` (boolean)
- `cross_city_move` (boolean)

## Workflow
[reuse skill: appointment-requirement | when: always | provides: mandatory appointment section]
[reuse skill: multi-select-ol03-r02 | when: normally_remote is true | provides: anniversary benefit]
[reuse skill: multi-select-ol03-r03 | when: support_requested is true or cross_city_move is true | provides: relocation support]
[reuse skill: multi-select-ol03-r04 | when: company_equipment is true and normally_remote is false | provides: equipment handover]
[reuse skill: multi-select-ol03-r05 | when: cohort_training is true and normally_remote is false | provides: training schedule]

## Verification
Confirm the presence of required sections based on attribute values

## Constraints / Guardrails
- Rules are provisional and may require refinement
- Certain sections may be added without explicit policy linkage
- Default sections (like 'a') are always included

## Output
A draft containing selected onboarding sections based on employee attributes
