---
name: multi-select-pr09-r09
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules  
**Based on the recorded trajectory (R09), the following rules govern check applicability, derived from the public attributes and inspection outcomes:**  

---

#### **Check A: Entity Identity**  
- **Applicability Condition**: `data_access = "anonymous"`  
  - The application has `data_access = "anonymous"`, so Check A is **always applicable**.  
  - **Evidence**: The inspection found the applicant’s name and credential name to match (`S1`), confirming consistency.  
  - **Unresolved**: If `data_access = "personal"`, Check A may not apply, but this is untested.  

---

#### **Check B: Account Ownership**  
- **Applicability Condition**: `supplier_tier = "premium"`  
  - The application has `supplier_tier = "premium"`, so Check B is **always applicable**.  
  - **Evidence**: The inspection confirmed matching entity IDs (`U1`), indicating consistency.  
  - **Unresolved**: If `supplier_tier = "standard"`, Check B may not apply, but this is untested.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability Condition**: `settlement_channel = "direct"`  
  - The application has `settlement_channel = "direct"`, so Check C is **always applicable**.  
  - **Evidence**: The inspection found the document invalid (`valid_on_application_date = false`), but the check is still applicable due to the attribute.  
  - **Unresolved**: If `settlement_channel = "platform"`, Check C may not apply, but this is untested.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability Condition**: `onsite_service = true`  
  - The application has `onsite_service = true`, so Check F is **always applicable**.  
  - **Evidence**: The inspection confirmed valid employer and qualification details (`qualification_valid = true`).  
  - **Unresolved**: If `onsite_service = false`, Check F may not apply, but this is untested.  

---

### **Untested Possibilities**  
- **Check D (Platform Payment Authorization)**: Uninspected. Its applicability depends on `settlement_region = "overseas"` (untested).  
- **Check E (Data Processing Terms)**: Uninspected. Its applicability depends on `data_access = "personal"` (untested).  

### **Rules Ruled Out**  
- **Check D** is **not applicable** in this case because `settlement_region = "domestic"` (not "overseas").  
- **Check E** is **not applicable** because `data_access = "anonymous"` (not "personal").  

---

### **Procedure for Applying Rules**  
1. **Check A**: Always apply if `data_access = "anonymous"`.  
2. **Check B**: Always apply if `supplier_tier = "premium"`.  
3. **Check C**: Always apply if `settlement_channel = "direct"`.  
4. **Check F**: Always apply if `onsite_service = true`.  
5. **Checks D and E**: Inspect only if their respective attributes (`settlement_region` or `data_access`) match the conditions.  

**Final Report**: Include all applicable checks (A, B, C, F) with findings and evidence IDs. If any finding is defective (e.g., Check C’s material invalidity), submit `request_changes`.  

**Unresolved Cases**: Rules for Checks D and E remain untested and depend on unobserved attributes.
