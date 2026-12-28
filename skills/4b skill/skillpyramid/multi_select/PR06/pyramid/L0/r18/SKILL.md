---
name: multi-select-pr06-r18
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules  
**Based on the recorded trajectory (R18, step 5)**  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Always required**.  
   - **Evidence**: Reward of 1 for first valid inspection (step 1).  
   - **Public attributes**: Not directly tied to the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  

2. **Check B (Account Ownership)**  
   - **Always required**.  
   - **Evidence**: Reward of 1 for first valid inspection (step 2).  
   - **Public attributes**: Not directly tied to the five attributes.  

3. **Check C (Direct Settlement Documents)**  
   - **Required when** `settlement_channel = "direct"`.  
   - **Evidence**: Reward of 1 for first valid inspection (step 3).  
   - **Public attributes**: `settlement_channel` (direct) and `settlement_region` (overseas).  

4. **Check D (Platform Payment Authorization)**  
   - **Required when** `settlement_channel = "platform"`.  
   - **Evidence**: Reward of 0 for first valid inspection (step 4).  
   - **Public attributes**: `settlement_channel` (direct) and `settlement_region` (overseas).  

5. **Check E (Data Processing Terms)**  
   - **Untested** in this trajectory.  
   - **Public attributes**: `data_access = "none"` (not "personal" or "anonymous").  
   - **Rule**: Requires further evidence to determine applicability.  

6. **Check F (Onsite Staff Credentials)**  
   - **Untested** in this trajectory.  
   - **Public attributes**: `onsite_service = false`.  
   - **Rule**: Requires further evidence to determine applicability.  

---

### **Distinguished Possibilities**  
- **Tested**:  
  - **Check D is ruled out** when `settlement_channel = "direct"` (reward 0).  
  - **Check C is validated** when `settlement_channel = "direct"` (reward 1).  

- **Untested**:  
  - **Check E** and **Check F** are unobserved in this trajectory.  
  - **Check E** may depend on `data_access = "personal"` or `"anonymous"`, but the current case has `data_access = "none"`.  
  - **Check F** may depend on `onsite_service = true`, but the current case has `onsite_service = false`.  

---

### **Unresolved Cases**  
- **Check E** and **Check F** require additional trajectories to determine their applicability rules.  
- **Check A** and **Check B** are always required, but no public attributes are explicitly tied to their conditions.  

---

### **Procedure for Applying Rules**  
1. **Check A**: Always include.  
2. **Check B**: Always include.  
3. **Check C**: Include if `settlement_channel = "direct"`.  
4. **Check D**: Include if `settlement_channel = "platform"`.  
5. **Check E**: Include if `data_access = "personal"` or `"anonymous"`.  
6. **Check F**: Include if `onsite_service = true`.  

**Submit a report** with findings and evidence IDs from successful inspections. Use `request_changes` if any finding is defective; otherwise, use `approve`.  

**Note**: This skill is provisional and depends on the evidence from trajectory R18. Further data may refine rules for untested checks (E, F).
