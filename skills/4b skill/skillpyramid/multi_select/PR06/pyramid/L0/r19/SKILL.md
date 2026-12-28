---
name: multi-select-pr06-r19
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules Based on Public Attributes:**

1. **Check A (Entity Identity):**  
   - **Applies when:** `supplier_tier` is **standard**.  
   - **Evidence:** In the trajectory, `supplier_tier` was **standard**, and Check A was inspected and found consistent (reward 1).  
   - **Unresolved:** No evidence for non-standard tiers.  

2. **Check B (Account Ownership):**  
   - **Applies when:** `supplier_tier` is **standard**.  
   - **Evidence:** In the trajectory, `supplier_tier` was **standard**, and Check B was inspected and found consistent (reward 1).  
   - **Unresolved:** No evidence for non-standard tiers.  

3. **Check C (Direct Settlement Documents):**  
   - **Does not apply when:** `settlement_channel` is **platform**.  
   - **Evidence:** In the trajectory, `settlement_channel` was **platform**, and Check C was not applied (reward 0).  

4. **Check D (Platform Payment Authorization):**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Evidence:** In the trajectory, `settlement_channel` was **platform**, and Check D was inspected and found consistent (reward 1).  

5. **Check E (Data Processing Terms):**  
   - **Does not apply when:** `data_access` is **anonymous**.  
   - **Evidence:** In the trajectory, `data_access` was **anonymous**, and Check E was not applied (reward 0).  

6. **Check F (Onsite Staff Credentials):**  
   - **Does not apply when:** `onsite_service` is **false**.  
   - **Evidence:** In the trajectory, `onsite_service` was **false**, and Check F was not applied (reward 0).  

---

**Key Inferences:**  
- **Check A and B** are always required for **standard-tier** suppliers, regardless of other attributes.  
- **Check D** is required when payments are made via **platform** (not direct).  
- **Check C, E, F** are excluded based on specific attribute combinations (e.g., `settlement_channel`, `data_access`, `onsite_service`).  

**Unresolved Cases:**  
- No evidence for non-standard tiers (e.g., `supplier_tier` = **premium**) or non-platform channels (e.g., `settlement_channel` = **direct**).  
- The applicability of Check E for `data_access` = **personal** remains untested.  

**Procedure for Submitting a Report:**  
1. Inspect all checks based on the above rules.  
2. Include only checks with a reward of **1** (first valid inspection).  
3. Use findings and evidence IDs from successful inspections.  
4. Submit a report with `decision` = **approve** if all checks are consistent; otherwise, `request_changes`.  

**Example from Trajectory R19:**  
- **Applied Checks:** A, B, D.  
- **Findings:** All consistent.  
- **Decision:** `approve`.  

**Note:** This skill is based on the single trajectory provided. Additional evidence is required to confirm or refute rules for non-standard tiers or other attribute combinations.
