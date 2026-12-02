---
name: multi-select-pr03-r05
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check E (Data processing terms)**  
   - **Applies if**: `data_access = "personal"` **and** `supplier_tier = "premium"`.  
   - **Observation**: In trajectory R05, `data_access` is "personal" and `supplier_tier` is "premium" (step 1, reward 1).  
   - **Untested Possibility**: Could depend on `settlement_region` (e.g., overseas vs. domestic), but no evidence in this case.  

2. **Check B (Account ownership)**  
   - **Applies if**: `supplier_tier = "premium"`.  
   - **Observation**: Trajectory R05's premium tier triggered this check (step 2, reward 1).  
   - **Ruled Out**: Not applicable for standard tiers (no evidence in this case).  

3. **Check F (Onsite staff credentials)**  
   - **Applies if**: `onsite_service = true`.  
   - **Observation**: Trajectory R05's `onsite_service` is true (step 3, reward 1).  
   - **Untested Possibility**: Could depend on `settlement_region` or `settlement_channel`, but no evidence here.  

4. **Check D (Platform payment authorization)**  
   - **Applies if**: `settlement_channel = "platform"`.  
   - **Observation**: Trajectory R05's `settlement_channel` is platform (step 4, reward 1).  
   - **Ruled Out**: Not applicable for direct settlements (no evidence here).  

5. **Check A (Entity identity)**  
   - **Applies if**: No explicit condition observed.  
   - **Observation**: Trajectory R05's check A was applicable (step 5, reward 1), but no attribute correlation is evident.  
   - **Untested Possibility**: May always apply or depend on unobserved attributes (e.g., `settlement_region`).  

6. **Check C (Direct settlement documents)**  
   - **Untested**: No observations in trajectory R05.  
   - **Possibility**: Could depend on `settlement_channel = "direct"` or `settlement_region`.  

---

#### **Procedure for Applying Rules**
1. **Determine Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Select Applicable Checks**:  
   - Use `data_access` and `supplier_tier` for Check E.  
   - Use `supplier_tier` for Check B.  
   - Use `onsite_service` for Check F.  
   - Use `settlement_channel` for Check D.  
   - Check A is untested but assumed applicable in this case.  
   - Check C is untested; defer to future data.  
3. **Inspect Materials**: Perform `inspect` calls for applicable checks, using material handles (e.g., `M5` for Check E).  
4. **Submit Report**: Include findings and evidence IDs for applicable checks. Use `request_changes` if any findings are defective (e.g., Check B's "account_owner_mismatch").  

---

#### **Key Distinctions**
- **Ruled Out**:  
  - Check B is not applicable for standard tiers (no evidence).  
  - Check D is not applicable for direct settlements (no evidence).  
- **Untested**:  
  - Check C's conditions (e.g., `settlement_channel = "direct"`).  
  - Check A's dependency on unobserved attributes.  

#### **Citations**
- **Check E**: Trajectory R05, step 1 (reward 1).  
- **Check B**: Trajectory R05, step 2 (reward 1).  
- **Check F**: Trajectory R05, step 3 (reward 1).  
- **Check D**: Trajectory R05, step 4 (reward 1).  
- **Check A**: Trajectory R05, step 5 (reward 1).  

This skill is provisional and requires validation with additional trajectories to confirm rules for untested checks (e.g., C) and edge cases.
