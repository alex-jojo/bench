---
name: multi-select-ol07-r17
description: |
  Provisional Skill: Section Inclusion Based on Cross-City Move and Company Equipment
---

### Provisional Skill: Section Inclusion Based on Cross-City Move and Company Equipment

**Observed Conditions:**  
In trajectory **R17**, the work order had:  
- `cross_city_move: true`  
- `company_equipment: true`  
- `support_requested: false`  
- `normally_remote: false`  

The successful draft included **sections a, b, and e**.  

**Inclusion Rules (Supported by Evidence):**  
1. **Section a** (position, start_date):  
   - Always included, as no conditional attributes (e.g., `normally_remote`, `support_requested`) were tied to its presence.  
   - **Evidence:** Included in all cases where `company_equipment: true` (here, `company_equipment` was true).  

2. **Section b** (contact details):  
   - Always included, as contact information is standard for all onboarding letters.  
   - **Evidence:** No conditional flags (e.g., `cross_city_move`) excluded it.  

3. **Section e** (relocation details):  
   - Required when `cross_city_move: true`.  
   - **Evidence:** `cross_city_move: true` triggered inclusion of `relocation_contact` and `relocation_deadline` (fields in section e).  

**Untested Possibilities:**  
- Whether `section e` is also required if `support_requested: true` (not tested here).  
- Whether `section a` is required when `company_equipment: false` (not tested here).  

**Excluded Possibilities:**  
- Sections not in the draft (e.g., training details, benefits) were omitted despite `training_session` and `benefit_name` being present in the reference data. This suggests they are **not required** under the current policy, though this could vary in other cases.  

**Unresolved Alternatives:**  
- The policy allows sections to depend on **up to two attributes**. For example, `section e` might also depend on `support_requested: true` (though not tested here).  
- A single example cannot confirm whether `section a` is universally required or only tied to `company_equipment`.  

**Conclusion:**  
Include **sections a, b, and e** when `cross_city_move: true` and `company_equipment: true`. Reserve judgment on other sections until additional episodes clarify their dependency rules.  

---  
**Cited Trajectory:** R17 (task_success: true, sections a, b, e appended).
