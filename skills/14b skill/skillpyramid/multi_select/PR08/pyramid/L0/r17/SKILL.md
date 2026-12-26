---
name: multi-select-pr08-r17
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R17)**
1. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Evidence:** In R17, the application had `settlement_channel: "platform"`, and the inspection for Check D was rewarded (`reward: 1`). The finding was "consistent," indicating the check was required and valid.  
   - **Untested possibilities:** No evidence for other `settlement_channel` values (e.g., "direct").  

2. **Check A (Entity identity)**  
   - **Applies when:** `onsite_service == true`  
   - **Evidence:** In R17, `onsite_service: true`, and Check A was inspected with `reward: 1`. The finding was "consistent," suggesting the check was required.  
   - **Untested possibilities:** No evidence for `onsite_service == false`.  

3. **Check B (Account ownership)**  
   - **Applies when:** `data_access == "none"`  
   - **Evidence:** In R17, `data_access: "none"`, and Check B was inspected with `reward: 1`. The finding was "consistent," implying the check was required.  
   - **Untested possibilities:** No evidence for `data_access: "anonymous"` or `"personal"`.  

4. **Checks C, E, F**  
   - **No evidence of applicability** in R17. These checks were not inspected, so their conditions remain unresolved.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes:**  
   - For `settlement_channel: "platform"`, inspect Check D.  
   - For `onsite_service: true`, inspect Check A.  
   - For `data_access: "none"`, inspect Check B.  
2. **Submit report with findings:**  
   - Include only applicable checks (A, B, D in R17).  
   - Use `decision: approve` if all findings are "consistent."  
   - Use `decision: request_changes` if any finding is "defective."  

---

#### **Unresolved Cases**
- **Check C (Direct settlement documents):** No evidence for applicability. Could depend on `settlement_region` or `settlement_channel: "direct"`, but untested.  
- **Check E (Data processing terms):** No evidence. May depend on `data_access` (e.g., "personal") or `supplier_tier`.  
- **Check F (Onsite staff credentials):** No evidence. May depend on `onsite_service: true` (but Check A already covers entity identity).  

---

#### **Caveats**
- **Single-episode limitations:** Rules are provisional and require validation across multiple applications.  
- **No conflicts observed:** All inspected checks in R17 were applicable and valid.  
- **Material validity vs. applicability:** A defective material (e.g., invalid signature) does not negate applicability (reward still 1 for valid inspection).  

**Cite:** Trajectory R17 (steps 1–4).
