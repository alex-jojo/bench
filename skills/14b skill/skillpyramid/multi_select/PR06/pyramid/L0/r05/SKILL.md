---
name: multi-select-pr06-r05
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observations in **trajectory R05**, the following rules are established:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Evidence**: In R05, `settlement_channel` was `direct`, and the check was required (reward = 1).  
   - **Untested possibilities**: Not applicable if `settlement_channel` is `platform`.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In R05, `onsite_service` was `false`, and the check was **not required** (reward = 0). This rules out applicability when `onsite_service` is false.  
   - **Untested possibilities**: Applicability when `onsite_service` is true remains untested in this trajectory.  

3. **Check B (Account ownership)**  
   - **Applies when**: `data_access` is **anonymous** or **personal**.  
   - **Evidence**: In R05, `data_access` was `anonymous`, and the check was required (reward = 1).  
   - **Untested possibilities**: Applicability for `data_access` = `none` is untested.  

4. **Check A (Entity identity)**  
   - **No clear rule established**.  
   - **Observation**: The check was required (reward = 1) in R05, but no attributes (e.g., `supplier_name`, `credential_name`) were explicitly tied to its applicability.  
   - **Untested possibilities**: May depend on attributes not observed (e.g., name mismatches), but this remains unresolved.  

5. **Checks D and E**  
   - **No evidence** for applicability in this trajectory.  
   - **Untested possibilities**: May depend on attributes like `supplier_tier` or `settlement_region`, but no observations confirm this.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attribute conditions**:  
   - Use **Check C** if `settlement_channel` is `direct`.  
   - Use **Check F** if `onsite_service` is `true`.  
   - Use **Check B** if `data_access` is `anonymous` or `personal`.  
   - **Avoid** checks not triggered by the above rules unless further evidence emerges.  

2. **Report findings**:  
   - Include all applicable checks with their `finding` and `evidence_id` from inspections.  
   - If any applicable check has a **defective finding** (e.g., `subject_identity_mismatch`), submit `request_changes`.  

3. **Decision logic**:  
   - **Approve** only if all applicable checks have non-defective findings.  

---

#### **Unresolved Cases**
- **Check A**: No attribute-based rule can be inferred from this trajectory.  
- **Checks D and E**: No evidence of applicability or conditions.  
- **Check F**: Applicability when `onsite_service` is `true` remains untested.  

**Cite**: Trajectory R05 (steps 1–5).
