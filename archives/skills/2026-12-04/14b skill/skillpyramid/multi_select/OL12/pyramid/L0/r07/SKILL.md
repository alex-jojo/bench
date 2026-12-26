---
name: multi-select-ol12-r07
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Conditions (from trajectory R07):**
- **Section a** (position, start_date) is always included.  
- **Section d** (handover_method, handover_date) is included when `company_equipment` is **true**.  
- **Section b** (contact_name, contact_email) and **Section e** (relocation_contact, relocation_deadline) are included when `support_requested` is **true** (even if `cross_city_move` is false).  

**Evidence for Inclusion:**  
- `company_equipment: true` → Section d added.  
- `support_requested: true` → Sections b and e added.  
- Section a is included regardless of flags.  

**Unresolved Alternatives:**  
- **Section e** might also depend on `cross_city_move` (untested here, as `cross_city_move: false` but `support_requested: true`).  
- **Section b** could be tied to `cross_city_move` or `normally_remote` (not confirmed).  

**Excluded Possibilities:**  
- No evidence supports that `cohort_training` or `normally_remote` directly influence section inclusion in this case.  

**Note:** A single example cannot confirm universal rules. Future cases must validate these patterns.
