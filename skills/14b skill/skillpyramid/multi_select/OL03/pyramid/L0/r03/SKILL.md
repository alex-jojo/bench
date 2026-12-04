---
name: multi-select-ol03-r03
description: |
  Provisional Skill: Section Inclusion Rules Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Rules Based on Work Order Flags

**Observations from Trajectory R03:**
- The draft included sections **a, b, d, e, f** (position/start date, contact info, handover details, relocation support, access slot).  
- The task failed due to **duplicate section a** (invalid) and **missing required sections** (e.g., training details, equipment allocation, referral/benefit info).  
- Flags in the work order:  
  - `company_equipment: true` (equipment section likely required).  
  - `support_requested: true` (relocation support section included as **e**).  
  - `normally_remote: true` (remote setup section may be required).  

**Established Rules:**  
1. **Section e** (relocation support) is required when `support_requested: true`.  
2. **Section c** (training details: `training_session`, `training_date`) is required when training data exists in the reference.  
3. **Section g** (benefits/referral: `referral_code`, `benefit_name`) is required when those fields are present.  
4. **Section h** (equipment allocation) is required when `company_equipment: true`.  

**Unresolved Alternatives:**  
- The catalog may require **section i** for remote setup if `normally_remote: true`, but this is untested.  
- The duplicate section **a** invalidates the task, but the policy does not clarify whether duplicates are rejected before submission.  

**Evidence-Based Inferences:**  
- **Required sections** are determined by the presence of fields in the work order reference and flag values.  
- **Untested possibilities**: Whether `normally_remote: true` triggers a remote setup section (not included in R03).  
- **Evidence rules out**: Sections unrelated to the work order flags (e.g., no need for `cross_city_move` sections when `cross_city_move: false`).  

**Conclusion:**  
Include sections based on the work order’s **reference fields** and **flag values**. Avoid duplicates. Missing sections (e.g., equipment, training, benefits) directly caused the failure in R03. Future tasks should verify all required sections against the catalog and flags.
