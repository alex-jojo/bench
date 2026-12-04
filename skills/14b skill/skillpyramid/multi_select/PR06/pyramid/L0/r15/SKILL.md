---
name: multi-select-pr06-r15
description: |
  Provisional Skill for Supplier Review in PR01_multi_v1
---

### Provisional Skill for Supplier Review in PR01_multi_v1

#### **Applicability Rules Derived from Trajectory R15**
- **Check D (Platform payment authorization)**  
  **Applies when:** `settlement_channel == "platform"`  
  **Observation:** In R15, `settlement_channel` was "platform", and the check was applied (reward 1). This aligns with the check's purpose of verifying platform-specific authorization.  
  **Untested possibilities:** Whether it applies when `settlement_channel == "direct"` (not observed).  
  **Ruled out:** No evidence it applies when `settlement_channel` is irrelevant (e.g., "none" or other values).

- **Check B (Account ownership)**  
  **Applies when:** `data_access == "none"`  
  **Observation:** In R15, `data_access` was "none", and the check was applied (reward 1). This may reflect stricter account ownership verification for suppliers with no data access.  
  **Untested possibilities:** Whether it applies for `data_access == "anonymous"` or `data_access == "personal"` (not observed).  
  **Ruled out:** No evidence it applies when `data_access` is irrelevant (e.g., "none" is the only observed case).

- **Check A (Entity identity)**  
  **Observation:** Applied in R15 (reward 1), but **no public attribute** (from `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) directly correlates with its applicability.  
  **Untested possibilities:** Whether it applies universally, or depends on attributes like `supplier_tier` (e.g., "premium" in R15).  
  **Ruled out:** No evidence it depends on `data_access` or `settlement_region` (only unobserved attributes).

#### **Unobserved Checks (C, E, F)**  
- **Check C (Direct settlement documents):**  
  **No evidence** in R15 (settlement_channel was "platform", not "direct").  
  **Untested possibility:** May apply when `settlement_channel == "direct"` and/or `settlement_region == "domestic"` (common in direct settlements).  

- **Check E (Data processing terms):**  
  **No evidence** in R15 (data_access was "none").  
  **Untested possibility:** May apply when `data_access == "personal"` or `data_access == "anonymous"` (not observed).  

- **Check F (Onsite staff credentials):**  
  **No evidence** in R15 (`onsite_service == false`).  
  **Untested possibility:** May apply when `onsite_service == true` (not observed).  

---

### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes:**  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
   - If `data_access == "none"`, inspect **Check B**.  
   - If `data_access` is "personal" or "anonymous", consider **Check E** (untested).  
   - If `onsite_service == true`, inspect **Check F** (untested).  
   - **Check A** may always apply, but its rule remains unresolved.  

2. **Submit report:**  
   - Include findings for all applicable checks (e.g., in R15: A, B, D).  
   - Use `request_changes` if any finding is defective (e.g., B's "account_owner_mismatch" in R15).  

---

### **Limitations and Unresolved Cases**
- **Check A** and **Check C** lack clear attribute dependencies.  
- **Checks E and F** are untested in this trajectory.  
- **No evidence** to confirm or refute rules for attributes not observed (e.g., `supplier_tier` for Check A).  

> **Cite:** Trajectory R15 (steps 1–3) provides the only observed evidence for checks A, B, and D. Other checks remain untested.
