---
name: multi-select-pr05-r15
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Inferred from Trajectory R15**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R15, `settlement_channel` was "direct", and the inspection succeeded (reward=1). This aligns with the check's focus on direct payment documentation.  
   - **Unresolved**: No evidence yet for other conditions (e.g., `settlement_region` or `supplier_tier`).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R15, `onsite_service` was true, and the inspection succeeded (reward=1). The check verifies credentials for onsite staff, which logically depends on whether onsite service is required.  
   - **Unresolved**: No data on whether this rule holds for `onsite_service == false`.

3. **Check A (Entity identity), B (Account ownership), D (Platform payment authorization), E (Data processing terms)**  
   - **No conclusive rule inferred** from R15.  
   - **Observations**:  
     - **Check A** passed with `data_access == "anonymous"` (no direct link to attributes).  
     - **Check B** passed with `supplier_tier == "standard"` (no clear attribute dependency).  
     - **Checks D and E** were untested in R15.  
   - **Unresolved**: These checks may depend on combinations of attributes (e.g., `data_access` and `supplier_tier`) or other conditions not observed here.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - **Always inspect Check C** if `settlement_channel == "direct"`.  
   - **Always inspect Check F** if `onsite_service == true`.  
   - For other checks (A, B, D, E), **inspect if their conditions are unresolved or if attributes suggest relevance** (e.g., `data_access == "personal"` for E).  

2. **Report findings**:  
   - Include only checks with successful inspections (evidence IDs and findings).  
   - Use `approve` unless a defective finding is observed (e.g., inconsistent data).  

3. **Decision logic**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any defective finding (e.g., mismatched entity IDs, invalid credentials) is found.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed (e.g., `data_access` or `supplier_tier`).  
- **Check B**: No attribute dependency confirmed (e.g., `account_owner_entity_id` vs. `supplier_tier`).  
- **Check D**: No evidence for conditions (e.g., `platform` vs. `direct` settlement).  
- **Check E**: No evidence for conditions (e.g., `data_access == "personal"`).  

**Note**: These unresolved checks require additional data to confirm or refute their dependency on attributes. Do not assume applicability based on this single trajectory.  

--- 

**Citations**:  
- Trajectory R15, steps 1–5 (checks C, B, A, F inspected; reward=1 for applicable checks).  
- Policy constraints: Each check depends on at most two attributes (e.g., `settlement_channel` for C, `onsite_service` for F).
