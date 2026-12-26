---
name: multi-select-pr10-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R09** (application `P1`), the following rules are inferred for each check:

1. **Check A (Entity identity)**  
   - **Observation**: Applied (reward = 1) with `supplier_name` matching `credential_name`.  
   - **Unresolved**: No attributes explicitly tied to this check. May be **always required** or depend on other factors.  
   - **Evidence**: `evidence_id: V4` (name match).  

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward = 1) when `data_access` was **personal**.  
   - **Rule**: Required if `data_access = personal`.  
   - **Evidence**: `evidence_id: V1` (entity ID mismatch).  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Applied (reward = 1) when `settlement_channel = direct`.  
   - **Rule**: Required if `settlement_channel = direct`.  
   - **Evidence**: `evidence_id: V6` (valid certificate).  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Did **not** apply (reward = 0) when `settlement_channel = direct`.  
   - **Rule**: Required if `settlement_channel = platform`.  
   - **Evidence**: Unobserved (no inspection).  

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (reward = 1) when `data_access = personal`.  
   - **Rule**: Required if `data_access = personal`.  
   - **Evidence**: `evidence_id: V2` (terms present).  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Did **not** apply (reward = 0) when `onsite_service = false`.  
   - **Rule**: Required if `onsite_service = true`.  
   - **Evidence**: Unobserved (no inspection).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine applicability.  
   - Example: For `settlement_channel = direct`, inspect **Check C** (direct documents).  

2. **Report findings**:  
   - Include only checks that applied (based on reward = 1 or material validity).  
   - Example: In **R09**, `Check B` (account mismatch) and `Check A` (consistent) were included in the report.  

3. **Decision logic**:  
   - If **any** applicable check has a **defective finding** (e.g., `account_owner_mismatch`), submit `request_changes`.  
   - Example: **R09** used `request_changes` due to `Check B`'s defect.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed. May be **always required** or tied to `supplier_tier` (e.g., premium).  
- **Check D/F**: Only one example; cannot confirm if `settlement_channel = platform` or `onsite_service = true` are sufficient conditions.  

---

#### **Citations**
- **Check B**: Step 1 (reward = 1), `data_access = personal`.  
- **Check C**: Step 6 (reward = 1), `settlement_channel = direct`.  
- **Check E**: Step 2 (reward = 1), `data_access = personal`.  
- **Check F**: Step 3 (reward = 0), `onsite_service = false`.  

This skill avoids overgeneralization and preserves alternative explanations for unresolved checks.
