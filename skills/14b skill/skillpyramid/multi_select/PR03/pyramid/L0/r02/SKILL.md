---
name: multi-select-pr03-r02
description: |
  Provisional Skill: Supplier Application Review Policy
---

### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules**
Based on the trajectory **R02**, the following rules are inferred for each check:

1. **Check A (Entity identity)**  
   - **Applicable always** (reward = 1).  
   - **Observation**: Applied regardless of other attributes (e.g., `supplier_tier` = "standard", `data_access` = "anonymous").  
   - **Unresolved**: No evidence of inapplicability (single example).

2. **Check B (Account ownership)**  
   - **Applicable always** (reward = 1).  
   - **Observation**: Applied even with a mismatch (`account_owner_entity_id` ≠ `applicant_entity_id`).  
   - **Unresolved**: No evidence of inapplicability (single example).

3. **Check C (Direct settlement documents)**  
   - **Applicable only if** `settlement_channel` = **direct** (reward = 0 in this case, where `settlement_channel` = "platform").  
   - **Observation**: Not required for platform settlements.  
   - **Unresolved**: No other examples to confirm this rule.

4. **Check D (Platform payment authorization)**  
   - **Applicable only if** `settlement_channel` = **platform** (reward = 1).  
   - **Observation**: Required for platform settlements (e.g., `settlement_channel` = "platform").  

5. **Check E (Data processing terms)**  
   - **Applicable if** `data_access` is **not "none"** (reward = 1, `data_access` = "anonymous").  
   - **Observation**: Required for anonymous or personal data access.  

6. **Check F (Onsite staff credentials)**  
   - **Applicable only if** `onsite_service` = **true** (reward = 0 in this case, where `onsite_service` = "false").  
   - **Observation**: Not required for offsite services.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - **Always inspect**: A, B (no attribute dependencies).  
   - **Conditional checks**:  
     - C if `settlement_channel` = "direct".  
     - D if `settlement_channel` = "platform".  
     - E if `data_access` ≠ "none".  
     - F if `onsite_service` = "true".  

2. **Report only applicable checks**:  
   - Include findings and evidence IDs from valid inspections (e.g., `evidence_id` = "V1" for E).  
   - Exclude checks with reward = 0 (e.g., F in this case, though the report in R02 included it—this may indicate an inconsistency in the data).  

3. **Decision**:  
   - Use `request_changes` if any applicable check has a defective finding (e.g., B in R02 had "account_owner_mismatch").  
   - Use `approve` if all applicable checks are "consistent".  

---

#### **Unresolved Cases**
- **Check B and A**: No evidence of inapplicability (single example).  
- **Check C and F**: Only one example; need more data to confirm rules.  
- **Check F in R02**: Report included it despite reward = 0—conflict with policy (report should include only applicable checks).  

---

#### **Citations**
- **Trajectory R02**:  
  - Step 1 (E): `data_access` = "anonymous" → reward = 1.  
  - Step 2 (F): `onsite_service` = "false" → reward = 0.  
  - Step 5 (B): `account_owner_entity_id` ≠ `applicant_entity_id` → reward = 1.  
  - Step 4 (D): `settlement_channel` = "platform" → reward = 1.  
  - Step 6 (C): `settlement_channel` = "platform" → reward = 0.  

--- 

**Note**: This skill is provisional and requires validation with additional examples to confirm rules for checks B, A, C, and F.
