---
name: multi-select-pr07-r14
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules  
**Based on the trajectory R14 (application P1), the following rules govern check applicability:**  

#### **Check A (Entity Identity)**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward = 1) and found consistent, regardless of attributes.  
- **Unresolved**: No attribute dependencies are explicitly tied to this check in the trajectory.  

#### **Check B (Account Ownership)**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward = 1) and found consistent, regardless of attributes.  
- **Unresolved**: No attribute dependencies are explicitly tied to this check in the trajectory.  

#### **Check D (Platform Payment Authorization)**  
- **Applicability**: Required when `settlement_channel = platform`.  
- **Evidence**: The application has `settlement_channel = platform`, and the check was successfully inspected (reward = 1).  
- **Untested Possibility**: Could this check also apply when `settlement_region = overseas`? The trajectory does not test this.  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability**: Required when `onsite_service = true`.  
- **Evidence**: The application has `onsite_service = true`, and the check was successfully inspected (reward = 1).  
- **Untested Possibility**: Could this check also apply when `supplier_tier = premium`? The trajectory does not test this.  

#### **Check E (Data Processing Terms)**  
- **Applicability**: Not tested in this trajectory.  
- **Evidence**: The application has `data_access = none`, but the check was not inspected.  
- **Unresolved**: The policy may require this check when `data_access = none`, but this remains unconfirmed.  

---

### **Key Inferences**  
- **Always Required Checks**: A and B are independent of attributes.  
- **Attribute-Dependent Checks**: D and F are tied to `settlement_channel` and `onsite_service`, respectively.  
- **Untested Cases**: E’s applicability when `data_access = none` is unresolved.  

### **Report Submission Procedure**  
1. **Inspect all checks** based on the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
2. **Include only applicable checks** (e.g., D when `settlement_channel = platform`, F when `onsite_service = true`).  
3. **Use findings and evidence IDs** from successful inspections.  
4. **Decision**: If all applicable checks are consistent, approve; otherwise, request changes.  

### **Unresolved Cases**  
- Check E’s applicability when `data_access = none` remains unconfirmed.  
- The policy may allow checks to apply under combinations of attributes not tested in this trajectory.  

This skill is grounded in the observed trajectory (R14) and adheres to the fixed policy constraints. Further evidence is required to resolve untested possibilities.
