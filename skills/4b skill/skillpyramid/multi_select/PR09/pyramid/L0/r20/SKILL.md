---
name: multi-select-pr09-r20
description: |
  Skill: Determining Applicability of Supplier Review Checks Based on Attributes
---

### Skill: Determining Applicability of Supplier Review Checks Based on Attributes  

#### **Observed Conditions**  
From the recorded trajectory (R20), the following checks were applied and their findings established:  
1. **Check C (Direct settlement documents)**:  
   - **Applicability**: Required when `settlement_channel` is **direct**.  
   - **Evidence**: The application has `settlement_channel: direct`, and the check was successfully inspected (reward = 1).  
   - **Finding**: Consistent (certificate valid, issuer verified).  

2. **Check E (Data processing terms)**:  
   - **Applicability**: Required when `data_access` is **personal**.  
   - **Evidence**: The application has `data_access: personal`, and the check was applied (reward = 1).  
   - **Finding**: Consistent (terms for purpose limitation, access control, and deletion are present).  

3. **Check A (Entity identity)**:  
   - **Applicability**: Unresolved.  
   - **Evidence**: The check was applied (reward = 1), but no attribute (e.g., `supplier_tier`, `settlement_region`, etc.) directly determines its applicability in this case.  
   - **Finding**: Consistent (applicant name matches credential).  

4. **Check B (Account ownership)**:  
   - **Applicability**: Unresolved.  
   - **Evidence**: The check was applied (reward = 1), but no attribute (e.g., `settlement_region`, `onsite_service`, etc.) directly determines its applicability in this case.  
   - **Finding**: Account owner mismatch (applicant entity ID ≠ account owner entity ID).  

#### **Unresolved Possibilities**  
- **Check A**: May depend on `supplier_tier` (e.g., premium tier requires entity identity verification), but this is not confirmed by the evidence.  
- **Check B**: May depend on `onsite_service` (e.g., if onsite services are required, account ownership checks are mandatory), but this is not confirmed.  

#### **Rules Established**  
- **Check C**: Always required when `settlement_channel` is **direct** (as in this case).  
- **Check E**: Always required when `data_access` is **personal** (as in this case).  

#### **Untested Possibilities**  
- **Check A**: Could depend on `supplier_tier` (e.g., premium tier requires entity identity checks).  
- **Check B**: Could depend on `onsite_service` (e.g., if onsite services are provided, account ownership checks are required).  

#### **Procedure for Applying Rules**  
1. **Check C**: If `settlement_channel = "direct"`, apply and inspect.  
2. **Check E**: If `data_access = "personal"`, apply and inspect.  
3. **Check A and B**: Apply if no attribute-based rule is confirmed; findings are evaluated independently.  

#### **Final Report Decision**  
- **Approve** if all applicable checks are consistent.  
- **Request changes** if any check finds a defect (e.g., `Check B` in this case).  

**Citation**: Trajectory R20, steps 1–5.
