---
name: multi-select-ol12-r17
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observed Rules (Established by R17):**
1. **Section a** (position, start_date) is **always required**.  
   - Evidence: Included in R17's draft and rewarded (reward:1). No flags directly tie to this section, implying it is mandatory regardless of conditions.

2. **Section b** (contact_name, contact_email) is **required when support_requested is true**.  
   - Evidence: `support_requested: true` in R17's work_order, and section b was included and rewarded (reward:1).

3. **Section d** (handover_method, handover_date) is **required when company_equipment is true**.  
   - Evidence: `company_equipment: true` in R17, and section d was included and rewarded (reward:1).

4. **Section e** (relocation_contact, relocation_deadline) is **required when cross_city_move is true**.  
   - Evidence: `cross_city_move: true` in R17, and section e was included and rewarded (reward:1).

**Untested Possibilities:**
- Whether **sections c** (training details: training_session, training_date) or **section f** (equipment details, if any) are required when `cohort_training: true` or `company_equipment: true`.  
  - R17's draft omitted these sections, but the task failed, suggesting they were **missing required sections**. However, this could also reflect incomplete catalog knowledge (e.g., if sections c/f do not exist).

**Evidence-Ruled-Out Cases:**
- Sections unrelated to the five flags (e.g., benefits, referral codes) are **not required** in this context.  
  - R17's work_order includes `benefit_name` and `referral_code`, but no section was written for these, and the task failure does not indicate a reward for omitting them.

**Unresolved Alternatives:**
- The policy allows sections to depend on **at most two attributes**. For example, section e might depend on both `cross_city_move` and `support_requested`, but this is not confirmed.  
- The failure in R17 may stem from missing sections (e.g., training or equipment details) or incorrect field values in existing sections (though no errors were reported in the draft).  

**Actionable Rule:**  
Include sections a, b, d, and e when their respective flags are true (`support_requested`, `company_equipment`, `cross_city_move`). Test for additional sections (e.g., training or equipment) when `cohort_training` or `company_equipment` are true.
