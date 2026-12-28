---
name: multi-select-pr05-r13
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check D (Platform Payment Authorization)**  
- **Applicability Rule**: Required when `settlement_channel` is **platform**.  
- **Evidence**: Trajectory `R13`, step 1: `settlement_channel` is "platform", and check D was successfully inspected with a reward of 1.  
- **Finding**: Consistent (applicant and authorized entity IDs matched, signature verified).  

#### **Check B (Account Ownership)**  
- **Applicability Rule**: Required when `data_access` is **anonymous**.  
- **Evidence**: Trajectory `R13`, step 2: `data_access` is "anonymous", and check B was successfully inspected with a reward of 1.  
- **Finding**: Consistent (applicant and account owner entity IDs matched).  

#### **Check A (Entity Identity)**  
- **Applicability Rule**: Not determined by public attributes (unresolved).  
- **Evidence**: Trajectory `R13`, step 3: `data_access` is "anonymous", but check A was inspected and found to have a **subject identity mismatch** (applicant name "S1" vs. credential name "S2").  
- **Note**: This check’s applicability is not tied to public attributes (e.g., `settlement_region`, `settlement_channel`, etc.), as the policy requires checks to depend on at most two public attributes. This suggests **check A is not governed by the fixed review policy** and may require material-specific validation.  

---

### **Unresolved Cases**  
- **Check F (Onsite Staff Credentials)**: Not inspected in this trajectory.  
- **Check C (Direct Settlement Documents)**: Not inspected in this trajectory.  
- **Check E (Data Processing Terms)**: Not inspected in this trajectory.  

---

### **Policy Inference**  
- **Always Required Checks**:  
  - **Check D**: When `settlement_channel` is "platform".  
  - **Check B**: When `data_access` is "anonymous".  
- **Untested Possibilities**:  
  - **Check A** may depend on material-specific data (e.g., names) rather than public attributes, violating the policy’s requirement for checks to depend on public attributes.  
  - **Checks C, E, F** are not tested in this trajectory and may depend on other attributes (e.g., `settlement_region`, `onsite_service`, or `supplier_tier`).  

---

### **Procedure for Applying Rules**  
1. **Check D**: Inspect if `settlement_channel` is "platform".  
2. **Check B**: Inspect if `data_access` is "anonymous".  
3. For other checks (A, C, E, F): Inspect based on unresolved conditions or material-specific evidence.  
4. Submit a report with findings and evidence IDs for all applicable checks, using `request_changes` if any defect is found.  

**Note**: This skill is based on the provided trajectory and may require further testing to confirm applicability for other attributes.
