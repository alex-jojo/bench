---
name: multi-select-pr12-r01
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Supported Rules**  
1. **Check B (Account ownership)**  
   - **Applicability**: Always required.  
   - **Evidence**: In trajectory R01, check B was inspected first (step 1) and rewarded (reward=1). The application attributes do not directly influence this check, suggesting it is universally required.  
   - **Unresolved**: No counterexamples in this trajectory.  

2. **Check D (Platform payment authorization)**  
   - **Applicability**: Required if `settlement_channel` is **platform**.  
   - **Evidence**: In trajectory R01, `settlement_channel` is "platform," and check D was inspected (step 2) with reward=1.  
   - **Ruled Out**: Not required if `settlement_channel` is "direct."  

3. **Check E (Data processing terms)**  
   - **Applicability**: Required if `data_access` is **anonymous** or **personal**.  
   - **Evidence**: In trajectory R01, `data_access` is "anonymous," and check E was inspected (step 3) with reward=1.  
   - **Unresolved**: No evidence for `data_access`="personal" in this trajectory.  

#### **Unresolved Cases**  
- **Checks A, C, F**: No observations in trajectory R01. Their applicability depends on other attributes (e.g., `onsite_service`, `supplier_tier`) not tested here.  
- **Check B**: While always required in this case, the policy allows for conditional applicability (e.g., based on `supplier_tier`). Further data is needed to confirm.  

#### **Procedure**  
1. **Inspect checks based on rules**:  
   - Always inspect **B**.  
   - Inspect **D** if `settlement_channel` is "platform."  
   - Inspect **E** if `data_access` is "anonymous" or "personal."  
2. **Submit report**: Include all applicable checks with findings and evidence IDs. Use `approve` if no defective findings; otherwise, use `request_changes`.  

#### **Citations**  
- **Check B**: Trajectory R01, step 1 (reward=1).  
- **Check D**: Trajectory R01, step 2 (reward=1).  
- **Check E**: Trajectory R01, step 3 (reward=1).  

#### **Notes**  
- A single example cannot establish an "always" or "never" rule. Further trajectories are needed to validate conditional rules (e.g., Check B's dependency on `supplier_tier`).  
- Untested checks (A, C, F) may depend on attributes not observed in this case.
