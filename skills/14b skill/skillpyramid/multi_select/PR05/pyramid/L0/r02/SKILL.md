---
name: multi-select-pr05-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Environment:** PR01_multi_v1  
**Applicable Checks and Conditions (Based on Trajectory R02):**

#### **Check A: Entity identity**  
- **Observations:**  
  - Applied when applicant's name matched the credential (`"applicant_name":"S1" == "credential_name":"S1"`).  
  - **Reward:** 1 (applies).  
- **Rule:**  
  - **Always required** (no attributes tested; assumes identity verification is mandatory for all applications).  
  - **Unresolved:** No counterexamples in this trajectory.  

#### **Check B: Account ownership**  
- **Observations:**  
  - Applied when `account_owner_entity_id == applicant_entity_id` (`"U1" == "U1"`).  
  - **Reward:** 1 (applies).  
- **Rule:**  
  - **Always required** (no attributes tested; assumes ownership verification is mandatory).  
  - **Unresolved:** No counterexamples in this trajectory.  

#### **Check C: Direct settlement documents**  
- **Observations:**  
  - Applied when `settlement_channel == "direct"` (trajectory attribute: `settlement_channel: direct`).  
  - **Reward:** 1 (applies).  
- **Rule:**  
  - **Required if** `settlement_channel == "direct"`.  
  - **Untested:** Whether it applies for `settlement_channel == "platform"`.  

#### **Check D: Platform payment authorization**  
- **Observations:**  
  - Applied but **reward 0** (inapplicable).  
  - `settlement_channel == "direct"` (trajectory attribute).  
- **Rule:**  
  - **Never required** if `settlement_channel == "direct"`.  
  - **Untested:** Whether it applies for `settlement_channel == "platform"`.  

#### **Check E: Data processing terms**  
- **Observations:**  
  - Applied when `data_access == "personal"` (trajectory attribute: `data_access: personal`).  
  - **Reward:** 1 (applies).  
- **Rule:**  
  - **Required if** `data_access == "personal"`.  
  - **Untested:** Whether it applies for `data_access == "anonymous"` or `"none"`.  

#### **Check F: Onsite staff credentials**  
- **Observations:**  
  - Applied but **reward 0** (inapplicable).  
  - `onsite_service == false` (trajectory attribute).  
- **Rule:**  
  - **Never required** if `onsite_service == false`.  
  - **Untested:** Whether it applies for `onsite_service == true`.  

---

### **Procedure for Applying Rules**  
1. **Extract attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on rules:  
   - **Always required:** A, B.  
   - **Conditional:**  
     - C if `settlement_channel == "direct"`.  
     - E if `data_access == "personal"`.  
     - F if `onsite_service == true`.  
     - D if `settlement_channel == "platform"` (untested).  

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Compile findings** and `evidence_id` from successful inspections.  
5. **Submit report:**  
   - Use `submit_report(application_id, report)` with:  
     - `checks`: Only applicable checks (with findings and evidence IDs).  
     - `decision`: `"approve"` if all findings are `"consistent"`; else `"request_changes"`.  

---

### **Unresolved Cases**  
- **Check D:** No evidence for `settlement_channel == "platform"`.  
- **Check F:** No evidence for `onsite_service == true`.  
- **Check B and A:** No evidence for inapplicability (always required? Unconfirmed).  

**Citations:**  
- Trajectory R02, steps 1–6 (observations for checks A–E).  
- Trajectory R02, step 3 (check F reward 0).  

**Note:** A single trajectory cannot confirm universal rules. Repeated inspections or additional data are needed to validate assumptions.
