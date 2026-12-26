---
name: multi-select-pr02-r05
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity identity)**  
   - **Applies when**: `data_access == "none"`  
   - **Evidence**: In trajectory R05, check A was applied (reward 1) for `data_access: "none"`. The finding was "consistent," indicating the check is triggered by the absence of data access.  
   - **Unresolved**: No counterexamples in this trajectory.  

2. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Evidence**: In trajectory R05, check B was applied (reward 1) for `supplier_tier: "premium"`. The finding was "account_owner_mismatch," confirming the check is tied to tier status.  
   - **Unresolved**: No evidence of applicability for `supplier_tier: "standard"`.  

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In trajectory R05, check C was inspected (reward 0) for `settlement_channel: "direct"`, suggesting it does not apply to direct channels.  
   - **Unresolved**: No data for `settlement_channel: "platform"` in this trajectory.  

4. **Check D (Platform payment authorization)**  
   - **Unresolved**: No observations in this trajectory. Applicability conditions are unknown.  

5. **Check E (Data processing terms)**  
   - **Unresolved**: No observations in this trajectory. Applicability conditions are unknown.  

6. **Check F (Onsite staff credentials)**  
   - **Unresolved**: No observations in this trajectory. Applicability conditions are unknown.  

---

#### **Observations and Rulings**
- **Tested Possibilities**:  
  - Check A and B are confirmed to depend on `data_access` and `supplier_tier`, respectively.  
  - Check C is ruled out for `settlement_channel: "direct"`.  

- **Untested Possibilities**:  
  - Checks D, E, and F lack observations. Their applicability rules cannot be inferred from this trajectory.  
  - Check C’s applicability for `settlement_channel: "platform"` remains untested.  

- **Material Defects**:  
  - Check B’s finding ("account_owner_mismatch") indicates a material defect, but the process reward (1) confirms applicability, not validity.  

---

#### **Procedure for Applying Rules**
1. **Check Applicability**:  
   - For each check, evaluate the public attributes against the inferred rules (e.g., `data_access == "none"` for Check A).  
   - If a rule is unresolved (e.g., Check D), inspect the check to gather evidence.  

2. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any applicable check has a defective finding (e.g., Check B).  
   - Complete all checks even after finding defects.  

3. **Termination**:  
   - Submit the report on the 12th call or when all applicable checks are completed.  

#### **Citations**
- **Check A**: Trajectory R05, step 3 (reward 1).  
- **Check B**: Trajectory R05, step 1 (reward 1).  
- **Check C**: Trajectory R05, step 2 (reward 0).  

This skill is limited to the observed conditions in trajectory R05. Unresolved rules require further testing.
