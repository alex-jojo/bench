---
name: multi-select-ol04-r19
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (R19):**  
- **Sections a, b, c, f** were included in the successful draft.  
- **Section a** (position, start_date): Always required (no attribute dependency).  
- **Section b** (contact_name, contact_email): Always required (no attribute dependency).  
- **Section c** (training_session, training_date): Required when `cohort_training` is **true**.  
- **Section f** (access_slot): Required when `normally_remote` is **true** (observed in this case, but not definitively linked to attributes yet).  

**Excluded Possibilities:**  
- **Sections unrelated to training, contact, or access** (e.g., relocation support, equipment details) were omitted. This rules out their inclusion when `support_requested` is **false** and `company_equipment` is **false**.  

**Unresolved Alternatives:**  
- **Section f** might depend on `normally_remote` **and** `handover_method` (e.g., "desk pickup" in the reference). However, the policy restricts section inclusion to the five attributes, not reference fields. This remains untested.  
- **Section f** could also be triggered by `cross_city_move` or `relocation_deadline`, but no evidence supports this.  

**Applicability:**  
- Use the observed rules for `cohort_training` and `normally_remote` in future tasks.  
- Avoid including sections for `support_requested` or `company_equipment` unless their flags change.  
- Reserve judgment on `section f` until more data links it to attributes, not reference fields.  

**Cited Evidence:**  
- R19: `cohort_training=true` → section c included; `normally_remote=true` → section f included.  
- R19: `support_requested=false` and `company_equipment=false` → no sections for relocation or equipment.
