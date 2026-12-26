---
name: multi-select-pr06-r19
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory **R19**, the following checks are determined to apply under specific conditions. Unresolved cases are noted where insufficient evidence exists.

---

#### **Check A: Entity identity**  
- **Observation**: Applied and found consistent (reward=1).  
- **Conditions**: **Unresolved**. No public attributes directly correlate with this check.  
- **Note**: This check was required in this case but cannot be generalized from a single example.

---

#### **Check B: Account ownership**  
- **Observation**: Applied and found consistent (reward=1).  
- **Conditions**: **Unresolved**. No public attributes directly correlate with this check.  
- **Note**: This check was required in this case but cannot be generalized from a single example.

---

#### **Check C: Direct settlement documents**  
- **Observation**: Not applied (reward=0).  
- **Conditions**: **Applies only if** `settlement_channel == "direct"`.  
- **Evidence**: In this case, `settlement_channel == "platform"`, so the check was inapplicable.

---

#### **Check D: Platform payment authorization**  
- **Observation**: Applied and found consistent (reward=1).  
- **Conditions**: **Applies only if** `settlement_channel == "platform"`.  
- **Evidence**: In this case, `settlement_channel == "platform"`, so the check was required.

---

#### **Check E: Data processing terms**  
- **Observation**: Not applied (reward=0).  
- **Conditions**: **Applies only if** `data_access == "personal"`.  
- **Evidence**: In this case, `data_access == "anonymous"`, so the check was inapplicable.

---

#### **Check F: Onsite staff credentials**  
- **Observation**: Not applied (reward=0).  
- **Conditions**: **Applies only if** `onsite_service == true`.  
- **Evidence**: In this case, `onsite_service == false`, so the check was inapplicable.

---

### **Procedure for Applying Rules**
1. **Determine public attributes** of the application (e.g., `settlement_channel`, `data_access`, `onsite_service`).  
2. **Select checks** based on the resolved conditions:  
   - **Check C** if `settlement_channel == "direct"`.  
   - **Check D** if `settlement_channel == "platform"`.  
   - **Check E** if `data_access == "personal"`.  
   - **Check F** if `onsite_service == true`.  
   - **Check A** and **Check B** are unresolved; include them only if prior evidence or policy dictates their use.  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit a report** with findings and evidence IDs for all applicable checks.  
   - If any finding is **defective**, use `decision: request_changes`.  
   - Otherwise, use `decision: approve`.

---

### **Unresolved Cases**
- **Check A** and **Check B**: No public attributes were identified to determine their applicability. Their inclusion in the report for this application may be due to policy or prior context not captured in the current data.  

---

### **Example Application**
For the given application (`P1`):  
- `settlement_channel == "platform"` → **Check D** applies.  
- `data_access == "anonymous"` → **Check E** does not apply.  
- `onsite_service == false` → **Check F** does not apply.  
- **Check A** and **Check B** were applied in this case but their conditions remain unresolved.  

**Report**: Include only **Check D** (if valid) and any checks required by unresolved policy (e.g., A, B). Use `approve` if all findings are consistent.  

--- 

### **Citations**  
- **Trajectory R19, Steps 1–7**: Observations for checks C, D, E, F, and partial checks A/B.  
- **Reward Logic**: Rewards for first successful inspection determine applicability (1 = applies, 0 = does not apply).
