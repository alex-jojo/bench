---
name: multi-select-pr12-r12
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Check Applicability Rules**  
1. **Check C (Direct settlement documents)**  
   - **Applicable if**: `settlement_channel == "direct"`  
   - **Inapplicable if**: `settlement_channel == "platform"` (observed in trajectory R12, reward 0 for check C).  
   - **Unresolved**: No evidence for cases where `settlement_channel == "direct"`.  

2. **Check E (Data processing terms)**  
   - **Applicable if**: `data_access == "personal"` (observed in trajectory R12, reward 1 for check E).  
   - **Inapplicable if**: `data_access == "none"` or `"anonymous"` (untested).  

3. **Check B (Account ownership)**  
   - **Applicable if**: `supplier_tier == "standard"` (observed in trajectory R12, reward 1 for check B).  
   - **Unresolved**: No evidence for `supplier_tier == "premium"`.  

#### **Unresolved Cases**  
- **Check A (Entity identity)**: No observations in trajectory R12. Applicability depends on attributes not yet tested (e.g., `settlement_region`, `onsite_service`).  
- **Check D (Platform payment authorization)**: Not inspected in trajectory R12. Applicability may depend on `settlement_channel == "platform"` (observed in R12).  
- **Check F (Onsite staff credentials)**: Not inspected in trajectory R12. Applicability may depend on `onsite_service == true` (observed in R12).  

#### **Procedure for New Applications**  
1. Inspect checks based on attributes:  
   - Inspect **Check C** if `settlement_channel == "direct"`.  
   - Inspect **Check E** if `data_access == "personal"`.  
   - Inspect **Check B** if `supplier_tier == "standard"`.  
   - Inspect **Check D** if `settlement_channel == "platform"`.  
   - Inspect **Check F** if `onsite_service == true`.  
   - Inspect **Check A** if `settlement_region` or `onsite_service` are relevant (unresolved).  
2. Submit findings and decision:  
   - Use `request_changes` if any applicable check has a defective finding (e.g., `account_owner_mismatch` in R12).  
   - Use `approve` if all applicable checks are consistent.  

#### **Citations**  
- **Check C inapplicability**: Trajectory R12, step 1 (reward 0).  
- **Check E applicability**: Trajectory R12, step 2 (reward 1).  
- **Check B applicability**: Trajectory R12, step 3 (reward 1).  

This skill preserves alternative explanations (e.g., untested conditions for checks A, D, F) and distinguishes observed rules from unresolved cases.
