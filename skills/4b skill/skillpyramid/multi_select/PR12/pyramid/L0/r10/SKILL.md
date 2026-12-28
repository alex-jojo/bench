---
name: multi-select-pr12-r10
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check A (Entity Identity)**  
- **Applicability**: Always required.  
- **Observations**:  
  - Applied in trajectory `R10` (step 4).  
  - **Finding**: `subject_identity_mismatch` (defective).  
  - **Evidence**: `V4`.  
  - **Attributes**: Not explicitly tied to public attributes (e.g., `data_access` is `personal`, `onsite_service` is `false`).  
  - **Unresolved**: The check is applied regardless of attributes, but the policy allows checks to depend on up to two attributes.  

#### **Check B (Account Ownership)**  
- **Applicability**: Required when `data_access` is `personal`.  
- **Observations**:  
  - Applied in trajectory `R10` (step 1).  
  - **Finding**: `consistent`.  
  - **Evidence**: `V1`.  
  - **Attributes**: `data_access` is `personal`.  
  - **Rule**: `data_access = "personal"` → Check B applies.  

#### **Check D (Platform Payment Authorization)**  
- **Applicability**: Required when `settlement_channel` is `platform`.  
- **Observations**:  
  - Applied in trajectory `R10` (step 2).  
  - **Finding**: `consistent`.  
  - **Evidence**: `V2`.  
  - **Attributes**: `settlement_channel` is `platform`.  
  - **Rule**: `settlement_channel = "platform"` → Check D applies.  

#### **Check E (Data Processing Terms)**  
- **Applicability**: Required when `data_access` is `personal` **and** `supplier_tier` is `premium`.  
- **Observations**:  
  - Applied in trajectory `R10` (step 3).  
  - **Finding**: `consistent`.  
  - **Evidence**: `V3`.  
  - **Attributes**: `data_access` is `personal`, `supplier_tier` is `premium`.  
  - **Rule**: `data_access = "personal" AND supplier_tier = "premium"` → Check E applies.  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability**: Untested.  
- **Observations**:  
  - Not inspected in trajectory `R10`.  
  - **Attributes**: `onsite_service` is `false` (suggests off-site services, but no rule for Check F).  
  - **Unresolved**: No evidence to determine applicability.  

---

### **Key Distinctions**  
- **Tested**: Checks B, D, E are explicitly tied to attributes (`data_access`, `settlement_channel`, `data_access + supplier_tier`).  
- **Untested**: Check A is applied regardless of attributes, and Check F is unobserved.  
- **Alternative Explanations**:  
  - Check A may depend on `onsite_service` or `supplier_tier`, but the trajectory does not confirm this.  
  - Check F’s applicability could depend on `onsite_service`, but this remains unverified.  

### **Procedure for Applying Rules**  
1. **Check A**: Always apply.  
2. **Check B**: Apply if `data_access = "personal"`.  
3. **Check D**: Apply if `settlement_channel = "platform"`.  
4. **Check E**: Apply if `data_access = "personal" AND supplier_tier = "premium"`.  
5. **Check F**: Apply only if `onsite_service = true` (unconfirmed in this trajectory).  

### **Report Submission**  
- Include all applicable checks (A, B, D, E) with findings and evidence IDs.  
- Use `request_changes` if any check is defective (e.g., Check A’s mismatch).  
- Complete all checks even if defects are found.  

**Cited Trajectory**: `R10` (steps 1–5).  
**Unresolved Cases**: Check F’s applicability and Check A’s dependency on attributes.
