---
name: multi-select-pr04-r10
description: |
  Provisional Skill: Supplier Application Review Policy
---

### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules for Checks**
Each check applies based on the public attributes of the application. The policy is fixed and independent of material quality or action order. Below are the inferred rules:

---

**A: Entity identity**  
- **Always required** (no attributes).  
- **Observation**: Applied in R10 (reward 1), even though `data_access` was `anonymous`.  
- **Unresolved**: No counterexamples in the provided trajectory.  

---

**B: Account ownership**  
- **Applies if `data_access` is `anonymous` or `personal`** (i.e., not `none`).  
- **Observation**: Applied in R10 (reward 1), where `data_access` was `anonymous`.  
- **Unresolved**: No evidence for `data_access = none`.  

---

**C: Direct settlement documents**  
- **Applies if `settlement_channel` is `direct`**.  
- **Observation**: Did not apply in R10 (reward 0), where `settlement_channel` was `platform`.  
- **Unresolved**: No evidence for `settlement_channel = direct`.  

---

**D: Platform payment authorization**  
- **Applies if `settlement_channel` is `platform` **and** `data_access` is `personal`**.  
- **Observation**: Did not apply in R10 (reward 0), where `settlement_channel` was `platform` and `data_access` was `anonymous`.  
- **Unresolved**: No evidence for `data_access = personal`.  

---

**E: Data processing terms**  
- **Applies if `data_access` is `anonymous` or `personal`** (i.e., not `none`).  
- **Observation**: Applied in R10 (reward 1), where `data_access` was `anonymous`.  
- **Unresolved**: No evidence for `data_access = none`.  

---

**F: Onsite staff credentials**  
- **Applies if `onsite_service` is `true`**.  
- **Observation**: Did not apply in R10 (reward 0), where `onsite_service` was `false`.  
- **Unresolved**: No evidence for `onsite_service = true`.  

---

### **Procedure for Applying Rules and Submitting Reports**
1. **Inspect all checks** based on the inferred rules.  
   - For example, if `data_access` is `anonymous`, inspect **B** and **E**.  
   - If `settlement_channel` is `platform`, inspect **D** (only if `data_access` is `personal`).  
   - If `onsite_service` is `true`, inspect **F**.  

2. **Include only applicable checks** in the report.  
   - Use the `finding` and `evidence_id` from successful inspections.  

3. **Decision logic**:  
   - If **any** applicable check has a **defective finding**, submit `request_changes`.  
   - Otherwise, submit `approve`.  

---

### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed.  
- **Check D**: No evidence for `data_access = personal`.  
- **Checks C, F**: No evidence for conditions where they apply.  

**Cite**: Trajectory R10 (steps 1–7) provides the only observed evidence.
