---
name: multi-select-pr02-r09
description: |
  Provisional Skill for Supplier Review
---

### Provisional Skill for Supplier Review

#### **Applicability Rules**  
Based on the trajectory **R09**, the following checks were performed and their **applicability conditions** are inferred from the observed attributes and first successful inspections:

---

#### **Check A: Entity identity**  
- **Observations**:  
  - Applied to this application (`reward = 1`).  
  - **No public attributes** (e.g., `supplier_tier`, `data_access`, etc.) are explicitly tied to this check in the evidence.  
- **Unresolved**:  
  - No clear dependency on public attributes. Could be **always required** or conditionally required (e.g., `supplier_tier = premium`).  
  - **Cannot confirm** due to insufficient data (only one example).  

---

#### **Check B: Account ownership**  
- **Observations**:  
  - Applied to this application (`reward = 1`).  
  - **No public attributes** are linked to this check in the evidence.  
- **Unresolved**:  
  - No dependency on public attributes identified.  
  - **Cannot confirm** applicability conditions.  

---

#### **Check C: Direct settlement documents**  
- **Observations**:  
  - **Not inspected** in this trajectory.  
  - The application has `settlement_channel = platform`.  
- **Inference**:  
  - Likely **not required** when `settlement_channel = platform`.  
  - **Required if** `settlement_channel = direct` (since this check is for direct payment documents).  

---

#### **Check D: Platform payment authorization**  
- **Observations**:  
  - Applied to this application (`reward = 1`).  
  - The application has `settlement_channel = platform`.  
- **Rule**:  
  - **Required if** `settlement_channel = platform`.  

---

#### **Check E: Data processing terms**  
- **Observations**:  
  - Applied to this application (`reward = 1`).  
  - The application has `data_access = personal`.  
- **Rule**:  
  - **Required if** `data_access = personal`.  

---

#### **Check F: Onsite staff credentials**  
- **Observations**:  
  - Applied to this application (`reward = 1`).  
  - The application has `onsite_service = true`.  
- **Rule**:  
  - **Required if** `onsite_service = true`.  

---

### **Procedure for Applying Rules**  
1. **Identify public attributes** of the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Apply rules**:  
   - **Check D**: If `settlement_channel = platform`, inspect.  
   - **Check E**: If `data_access = personal`, inspect.  
   - **Check F**: If `onsite_service = true`, inspect.  
   - **Check C**: Skip if `settlement_channel = platform`.  
   - **Check A/B**: Inspect (no rule confirmed; may be always required or tier-dependent).  
3. **Submit report**:  
   - Include only checks with confirmed applicability (D, E, F).  
   - For **Check B**, if `account_owner_mismatch` is found, request changes.  

---

### **Unresolved Cases**  
- **Check A/B**: No public attribute dependency confirmed.  
- **Check C**: Only inferred as not required in this case.  

---

### **Example Application**  
For an application with:  
- `settlement_channel = platform`  
- `data_access = personal`  
- `onsite_service = true`  

**Required checks**: D, E, F.  
**Optional checks**: A, B (no rule).  
**Decision**: `request_changes` if any check (e.g., B) has a defect.  

**Cite**: Trajectory R09, steps 1–6.
