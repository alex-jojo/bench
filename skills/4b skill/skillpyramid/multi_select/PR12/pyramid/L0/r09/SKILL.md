---
name: multi-select-pr12-r09
description: |
  Skill: Supplier Application Review Policy Inference
---

### Skill: Supplier Application Review Policy Inference  
**Applicability Rules for Checks A–F**  
Based on the trajectory **R09** (application ID: `P1`), the checks **A, B, D, E** were applied and found consistent. The following rules govern their applicability, derived from the public attributes and inspection outcomes:  

---

#### **Check A: Entity Identity**  
- **Applicability**: Not directly tied to public attributes (supplier name not a public attribute).  
- **Evidence**: Consistent finding (`applicant_name` == `credential_name`).  
- **Unresolved**: The policy states checks depend on public attributes, but this check may involve non-public data (e.g., name).  

---

#### **Check B: Account Ownership**  
- **Applicability**: Requires `onsite_service` (true) and `supplier_tier` (premium).  
- **Evidence**: Consistent finding (`applicant_entity_id` == `account_owner_entity_id`).  
- **Rule**: If `onsite_service` is true and `supplier_tier` is premium, check B applies.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Requires `settlement_channel` (platform) and `data_access` (anonymous).  
- **Evidence**: Consistent finding (`authorized_entity_id` matches, `signature_verified` true).  
- **Rule**: If `settlement_channel` is platform and `data_access` is anonymous, check D applies.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Requires `data_access` (anonymous).  
- **Evidence**: Consistent finding (`terms_present` includes purpose limitation, access control, deletion).  
- **Rule**: If `data_access` is anonymous, check E applies.  

---

### **Untested Possibilities**  
- **Check A**: May depend on non-public attributes (e.g., supplier name), conflicting with the policy that checks depend on public attributes.  
- **Check F: Onsite Staff Credentials** (not inspected): Could depend on `onsite_service` (true) and `data_access` (anonymous), but no evidence.  

---

### **Reservations**  
- **Check A**: The policy mandates checks depend on public attributes, but this check’s applicability may involve non-public data (e.g., name).  
- **Check F**: No evidence in the trajectory to infer its applicability.  

---

### **Procedure for New Applications**  
1. **Inspect** all checks (A–F) in any order.  
2. **Apply** checks based on the above rules:  
   - **A**: If name matches (non-public data).  
   - **B**: If `onsite_service` is true and `supplier_tier` is premium.  
   - **D**: If `settlement_channel` is platform and `data_access` is anonymous.  
   - **E**: If `data_access` is anonymous.  
3. **Submit** a report with findings and evidence IDs, using `approve` if all checks are consistent.  

**Note**: This skill is grounded in the trajectory R09 and may require further validation with additional data.
