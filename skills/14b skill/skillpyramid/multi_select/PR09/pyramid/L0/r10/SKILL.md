---
name: multi-select-pr09-r10
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**  
From the trajectory **R10**, the following patterns are observed for check applicability based on public attributes:

---

**A. Entity identity**  
- **Observation**: Applied in this case (finding: *consistent*).  
- **Attribute correlation**: No direct attribute link is evident (applicant name vs. credential name is not tied to the five attributes).  
- **Unresolved**: Cannot determine dependency on attributes; may be universally required or tied to unobserved conditions.  

---

**B. Account ownership**  
- **Observation**: Applied (finding: *account_owner_mismatch*).  
- **Attribute correlation**: The application had `data_access: personal`.  
- **Possibility**: May apply when `data_access` is *personal* (but this is untested—no other examples exist).  
- **Unresolved**: No evidence to confirm or rule out dependency on other attributes (e.g., `supplier_tier`).  

---

**C. Direct settlement documents**  
- **Observation**: Applied (finding: *consistent*).  
- **Attribute correlation**: The application had `settlement_channel: direct`.  
- **Rule**: **Applies when `settlement_channel` is *direct***.  

---

**D. Platform payment authorization**  
- **Observation**: Not inspected in this trajectory.  
- **Unresolved**: No evidence to determine dependency. Likely applies when `settlement_channel` is *platform* (by analogy to C), but this is speculative.  

---

**E. Data processing terms**  
- **Observation**: Applied (finding: *consistent*).  
- **Attribute correlation**: The application had `data_access: personal`.  
- **Rule**: **Applies when `data_access` is *personal* or *anonymous*** (purpose limitations, access controls, and deletion terms are required for non-*none* data access).  

---

**F. Onsite staff credentials**  
- **Observation**: Applied (finding: *consistent*).  
- **Attribute correlation**: The application had `onsite_service: true`.  
- **Rule**: **Applies when `onsite_service` is *true***.  

---

### **Procedure for Applying Rules**  
1. **Check C**: If `settlement_channel` is *direct*, inspect **C**.  
2. **Check E**: If `data_access` is *personal* or *anonymous*, inspect **E**.  
3. **Check F**: If `onsite_service` is *true*, inspect **F**.  
4. **Check B**: If `data_access` is *personal* (tentative), inspect **B**.  
5. **Check A**: Always inspect (unresolved dependency, but applied in this case).  
6. **Check D**: Only inspect if `settlement_channel` is *platform* (untested).  

---

### **Reporting**  
- Include all applicable checks (e.g., **A, C, E, F** in this case).  
- If any finding is *defective* (e.g., **B** here), submit **request_changes**.  
- Use findings and evidence IDs from inspections.  

---

### **Unresolved Cases**  
- **A** and **B** require more data to confirm attribute dependencies.  
- **D** is untested and speculative.  
- No evidence of interaction between attributes (e.g., `supplier_tier` or `settlement_region` influencing checks).  

**Cited Trajectory**: R10 (steps 1–5, submit_report at step 6).
