---
name: multi-select-pr10-r14
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicable Checks and Conditions**
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: Inspected and passed in trajectory `R14` (step 1).  
   - **Public Attributes**: Not directly tied to any attributes (e.g., `supplier_tier`, `settlement_region`, etc.), but the check is always required regardless of attributes.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Always required.  
   - **Evidence**: Inspected and passed in trajectory `R14` (step 2).  
   - **Public Attributes**: Not directly tied to any attributes (e.g., `data_access`, `onsite_service`, etc.), but the check is always required regardless of attributes.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Required when `settlement_channel` is **direct**.  
   - **Evidence**: Inspected and passed in trajectory `R14` (step 3).  
   - **Public Attributes**: Depends on `settlement_channel` (direct) and `settlement_region` (domestic).  

4. **Check D (Platform Payment Authorization)**  
   - **Applicability**: **Not required** in this case.  
   - **Reason**: The application uses `settlement_channel` = **direct**, not **platform**.  
   - **Untested Possibility**: Could be required if `settlement_channel` were **platform** (e.g., in a different application).  

5. **Check E (Data Processing Terms)**  
   - **Applicability**: **Not required** in this case.  
   - **Reason**: The application has `data_access` = **none**, which may imply no need for data processing terms.  
   - **Untested Possibility**: Could be required if `data_access` were **anonymous** or **personal**.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: **Not required** in this case.  
   - **Reason**: The application has `onsite_service` = **false**, meaning no onsite staff.  
   - **Untested Possibility**: Could be required if `onsite_service` were **true**.  

---

### **Key Inferences**
- **Always Required**: Checks A and B are universally applicable, independent of attributes.  
- **Conditional Requirements**: Check C is required when `settlement_channel` is **direct** (as in this case).  
- **Untested Scenarios**: Checks D, E, and F depend on attributes not present in this application, but their applicability could vary based on other attributes (e.g., `settlement_channel`, `data_access`, or `onsite_service`).  

### **Report Submission Procedure**
For a new application:  
1. **Inspect A, B, and C** if `settlement_channel` is **direct**.  
2. **Inspect D, E, F** only if their respective attributes (`settlement_channel`, `data_access`, `onsite_service`) match the required conditions.  
3. **Submit a report** with findings from all applicable checks. If any check fails (e.g., "defective"), use `request_changes`; otherwise, approve.  

### **Unresolved Cases**
- The applicability of Checks D, E, and F depends on unobserved attributes (e.g., `settlement_channel` = **platform**, `data_access` = **personal**, or `onsite_service` = **true**). Further trajectories are needed to confirm these scenarios.  

This skill is grounded in the observed trajectory `R14` and the fixed policy of the organization.
