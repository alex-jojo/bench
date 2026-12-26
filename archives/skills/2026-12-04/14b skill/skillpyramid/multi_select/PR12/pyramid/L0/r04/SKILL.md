---
name: multi-select-pr12-r04
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Based on Trajectory R04**
Each check's applicability is determined by **at most two public attributes**. Below are the inferred conditions and evidence from the provided trajectory.

---

#### **Check A: Entity identity**
- **Observations**:  
  - **Applicable** (reward = 1).  
  - Finding: `consistent` (applicant name matched credential).  
- **Attributes**: No direct dependency on attributes in this case.  
- **Unresolved**: Single example cannot confirm if this check is always required or conditional. Further data needed.  

---

#### **Check B: Account ownership**
- **Observations**:  
  - **Applicable** (reward = 1).  
  - Finding: `account_owner_mismatch` (applicant and owner IDs differ).  
- **Attributes**:  
  - `data_access = personal` (supplier has access to personal data).  
  - Possibly tied to **data_access** (personal) or **supplier_tier** (premium), but only one example exists.  
- **Unresolved**: Need more examples to confirm if this check is required only for `data_access = personal` or other combinations.  

---

#### **Check C: Direct settlement documents**
- **Observations**:  
  - **Applicable** (reward = 1).  
  - Finding: `consistent` (valid documents for direct settlement).  
- **Attributes**:  
  - `settlement_channel = direct`.  
- **Rule**:  
  - **Applicable if `settlement_channel = direct`**.  

---

#### **Check D: Platform payment authorization**
- **Observations**:  
  - **Inapplicable** (reward = 0).  
  - Finding: `consistent` (signature verified).  
- **Attributes**:  
  - `settlement_channel = direct`.  
- **Rule**:  
  - **Applicable if `settlement_channel = platform`**.  

---

#### **Check E: Data processing terms**
- **Observations**:  
  - **Applicable** (reward = 1).  
  - Finding: `consistent` (all required terms present).  
- **Attributes**:  
  - `data_access = personal`.  
- **Rule**:  
  - **Applicable if `data_access = personal`**.  

---

#### **Check F: Onsite staff credentials**
- **Observations**:  
  - **Inapplicable** (reward = 0).  
  - Finding: `consistent` (valid credential).  
- **Attributes**:  
  - `onsite_service = false`.  
- **Rule**:  
  - **Applicable if `onsite_service = true`**.  

---

### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use the rules above to determine which checks are required for the current application.  
   - Example: If `settlement_channel = direct`, inspect **Check C**. If `data_access = personal`, inspect **Check B** and **Check E**.  

2. **Submit Report**:  
   - Include only checks that are **applicable** (based on the rules).  
   - If any **defective finding** (e.g., `account_owner_mismatch`) is found, submit `request_changes`.  
   - Use the `evidence_id` from the inspection for each check.  

3. **Handle Uncertainties**:  
   - For **Check A**, inspect it in all cases unless evidence rules it out.  
   - For **Check B**, re-evaluate if `data_access = personal` and `supplier_tier` is involved.  

---

### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed.  
- **Check B**: Potential dependency on `data_access` and/or `supplier_tier` needs more data.  

**Cite**: Trajectory `R04`, steps 1–7.
