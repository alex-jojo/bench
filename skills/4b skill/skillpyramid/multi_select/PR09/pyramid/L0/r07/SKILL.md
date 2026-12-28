---
name: multi-select-pr09-r07
description: |
  Skill Output
---

### Skill Output

**Provisional Skill: Supplier Review Applicability Rules**

**Applicability Rules:**

- **Check E (Data processing terms):**  
  - **Applies when** `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
  - **Does not apply** when `data_access` is "none".  
  - **Evidence:** Trajectory `R07` step 1: `data_access` is "none", and the first valid inspection of check E (reward 0) indicates it is not applicable here.

- **Check F (Onsite staff credentials):**  
  - **Applies when** `onsite_service` is **true**.  
  - **Evidence:** Trajectory `R07` step 2: `onsite_service` is true, and the first valid inspection (reward 1) confirms applicability.

- **Check B (Account ownership):**  
  - **Applies when** `onsite_service` is **true**.  
  - **Evidence:** Trajectory `R07` step 3: `onsite_service` is true, and the first valid inspection (reward 1) confirms applicability.

**Untested Possibilities:**  
- **Check C (Direct settlement documents):**  
  - **May apply** when `settlement_channel` is "direct".  
  - **Unverified** in this trajectory, as the application’s `settlement_channel` is "platform".  

- **Check D (Platform payment authorization):**  
  - **May apply** when `settlement_channel` is "platform".  
  - **Unverified** in this trajectory, as it was not inspected.  

**Unresolved Cases:**  
- **Check A (Entity identity):**  
  - **No evidence** from this trajectory. Its applicability depends on attributes not observed here (e.g., `supplier_tier` or `settlement_region`).  

**Procedure for Applying Rules:**  
1. **Check E:** If `data_access` is "none", do not apply. Else, inspect.  
2. **Check F:** If `onsite_service` is true, inspect.  
3. **Check B:** If `onsite_service` is true, inspect.  
4. **Other checks (A, C, D):** Inspect based on untested conditions (e.g., `settlement_channel` for C/D, `supplier_tier` for A).  

**Report Submission:**  
- Include **only applicable checks** (E, F, B in this case) with their findings and evidence IDs.  
- Use `request_changes` if any finding is defective; otherwise, `approve`.  
- Complete all applicable checks even after defects are found.  

**Citation:**  
- Trajectory `R07` steps 1–3: Observations for checks E, F, B.  
- Policy constraints: Checks depend on at most two attributes, independent of IDs or order.  

**Note:** This skill is provisional and may require further validation with additional trajectories.
