---
name: multi-select-pr03-r05
description: |
  Skill Output
---

### Skill Output

**Provisional Skill: Supplier Review Applicability Rules**  
Based on the trajectory `R05` (steps 1–6), the following rules govern the applicability of checks for the current supplier application (application_id: `P1`). These rules are derived from the observed checks, their findings, and the attributes of the application.

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Observation**: Inspected and found consistent (reward: 1).  
- **Evidence**: The supplier’s name (`S1`) matches the credential (`S1`).  
- **Unresolved**: The policy states checks depend on at most two attributes, but no attribute (e.g., `supplier_tier`, `settlement_region`, etc.) directly influences this check in the trajectory.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Observation**: Inspected and found a mismatch (reward: 1).  
- **Evidence**: Account owner entity ID (`U2`) does not match the applicant’s (`U1`).  
- **Unresolved**: No attribute (e.g., `supplier_tier`, `settlement_region`) is explicitly tied to this check in the trajectory.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Not applicable in this case.  
- **Observation**: Not inspected.  
- **Reason**: The application’s `settlement_channel` is `platform`, which may exclude this check (as it is for direct payments).  
- **Unresolved**: The policy requires checks to depend on at most two attributes, but this check’s applicability is not confirmed in the trajectory.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when `settlement_channel` is `platform`.  
- **Observation**: Inspected and found consistent (reward: 1).  
- **Evidence**: Authorized entity ID (`U1`) matches the applicant’s, and signature is verified.  
- **Rule**: `settlement_channel == "platform"` → check applies.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when `data_access` is `personal`.  
- **Observation**: Inspected and found consistent (reward: 1).  
- **Evidence**: Terms like `purpose_limitation`, `access_control`, and `deletion` are present.  
- **Rule**: `data_access == "personal"` → check applies.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when `onsite_service` is `true`.  
- **Observation**: Inspected and found consistent (reward: 1).  
- **Evidence**: Employer entity ID matches, and qualification is valid.  
- **Rule**: `onsite_service == "true"` → check applies.  

---

### **Unresolved Cases**  
- **Check A**: No attribute in the trajectory directly determines its applicability.  
- **Check B**: No attribute in the trajectory directly determines its applicability.  
- **Check C**: The applicability depends on `settlement_channel`, but the trajectory does not confirm this rule.  

### **Procedure for Applying Rules**  
1. **For Check A**: Always include in the report.  
2. **For Check B**: Always include in the report.  
3. **For Check C**: Skip if `settlement_channel` is `platform`.  
4. **For Check D**: Include if `settlement_channel` is `platform`.  
5. **For Check E**: Include if `data_access` is `personal`.  
6. **For Check F**: Include if `onsite_service` is `true`.  

### **Final Report**  
If any check finds a defect (e.g., Check B), submit `request_changes`. Otherwise, approve. Ensure all applicable checks are included, with findings and evidence IDs from the trajectory.  

**Cited Trajectory**: `R05` (steps 1–6).  
**Unresolved**: Rules for Check A and B may depend on attributes not observed in this episode.
