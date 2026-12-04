---
name: multi-select-ol05-r12
description: |
  Provisional Skill: Accurate Reference Field Mapping
---

### Provisional Skill: Accurate Reference Field Mapping

**Supported Rule:**  
Each section's fields must be copied verbatim from the work order's reference data. Deviating from the provided values (e.g., using "Unassigned" instead of "courier delivery" for `handover_method`) results in failed validation, even if the section is correctly included.

**Applicability:**  
- **Inclusion:** Sections are required based on policy rules tied to attributes (e.g., `company_equipment` may trigger equipment-related sections).  
- **Exclusion:** Sections not triggered by the employee's attributes (e.g., relocation support sections if `support_requested` is false) are omitted.  
- **Field Accuracy:** All fields in included sections must match the reference data exactly. Partial correctness (e.g., correct `handover_date` but incorrect `handover_method`) invalidates the section.

**Unresolved Alternatives:**  
- The policy does not clarify whether missing sections (e.g., no `relocation_contact` section when `cross_city_move` is true) are required.  
- The example does not test whether duplicate sections (if allowed by policy) would override incorrect fields.  

**Evidence:**  
- Trajectory R12: Section `d` failed because `handover_method` was manually set to "Unassigned" instead of copying the reference value "courier delivery" (observation step 3, reward 0).  
- Task failure occurred despite correct sections `a` and `b`, confirming that field-level accuracy is mandatory.  

**Actionable Insight:**  
Always map fields directly from the reference data. Do not infer, default, or modify values. Validate that every field in every written section matches the reference exactly.
