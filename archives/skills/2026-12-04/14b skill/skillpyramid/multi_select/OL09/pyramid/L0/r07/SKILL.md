---
name: multi-select-ol09-r07
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observed Rule:**  
When `cohort_training`, `company_equipment`, `cross_city_move`, and `support_requested` are **true**, and `normally_remote` is **false**, the required sections are **a, b, c, d, e** (as seen in trajectory **R07**). Each section corresponds to fields explicitly provided in the work order's `reference` object.  

**Evidence for Inclusion:**  
- **Section a** (position, start_date): Always included, as these are core onboarding details.  
- **Section b** (contact_name, contact_email): Always included for communication purposes.  
- **Section c** (training_session, training_date): Required when `cohort_training` is **true**.  
- **Section d** (handover_method, handover_date): Required when `company_equipment` is **true** (equipment handover).  
- **Section e** (relocation_contact, relocation_deadline): Required when `cross_city_move` or `support_requested` is **true** (relocation support).  

**Unresolved Alternatives:**  
- **Untested Possibility:** If `cross_city_move` is **false** but `support_requested` is **true**, does **section e** still apply? The evidence here does not rule this out.  
- **Excluded Case:** If `normally_remote` is **true**, would sections like **d** (equipment handover) or **e** (relocation) be excluded? This remains untested.  

**Limitation:**  
A single trajectory cannot confirm universal rules. For example, `company_equipment` being **true** might not always require **section d** if handover details are absent. Always validate against multiple cases.  

**Actionable Rule:**  
Include sections **a, b, c, d, e** when the work order flags match the observed conditions in **R07**. For other flag combinations, test explicitly.
