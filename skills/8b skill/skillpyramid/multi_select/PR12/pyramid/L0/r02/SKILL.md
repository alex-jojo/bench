---
name: multi-select-pr12-r02
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Derived from Trajectory R02**
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Observations**:  
     - Step 6: Inspected and rewarded (reward=1).  
     - The applicant's name matched the credential, but the rule is independent of attributes (no attribute dependency inferred).  
   - **Unresolved**: No conflicting evidence; assumes always required.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Required when `supplier_tier = premium`.  
   - **Observations**:  
     - Step 1: Inspected and rewarded (reward=1).  
     - The applicant's entity ID matched the account owner.  
   - **Unresolved**: Could depend on other attributes (e.g., `onsite_service`), but trajectory R02 only confirms `supplier_tier = premium`.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Required when `settlement_channel = direct`.  
   - **Observations**:  
     - Step 5: Inspected and rewarded (reward=1).  
     - Valid certificate with issuer verification.  
   - **Ruled Out**: Not applicable when `settlement_channel = platform` (Check D in R02).  

4. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required when `settlement_channel = platform`.  
   - **Observations**:  
     - Step 4: Inspected but unrewarded (reward=0).  
     - The application’s `settlement_channel = direct`, so this check is **not applicable** here.  
   - **Unresolved**: No evidence of dependency on other attributes (e.g., `data_access`).  

5. **Check E (Data Processing Terms)**  
   - **Applicability**: Required when `data_access ≠ none` **or** `supplier_tier = premium`.  
   - **Observations**:  
     - Step 2: Inspected and rewarded (reward=1).  
     - Terms included purpose limitation and access control (aligned with `data_access = anonymous`).  
   - **Unresolved**: Could depend on `data_access = personal` or `supplier_tier = premium`, but trajectory R02 only confirms `data_access = anonymous`.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required when `onsite_service = true`.  
   - **Observations**:  
     - Step 3: Inspected and rewarded (reward=1).  
     - Found invalid onsite qualification (`qualification_valid = false`).  
   - **Ruled Out**: Not applicable when `onsite_service = false` (no evidence in R02).  

---

#### **Key Distinguishing Observations**
- **Ruled Out**:  
  - Check D is **not applicable** when `settlement_channel = direct` (Step 4, reward=0).  
  - Check F is **not applicable** when `onsite_service = false` (no evidence in R02).  
- **Untested Possibilities**:  
  - Check B may depend on `supplier_tier` or `onsite_service` (no evidence in R02).  
  - Check E may depend on `data_access = personal` or `supplier_tier = premium` (no evidence in R02).  

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Apply Check C if `settlement_channel = direct`.  
   - Apply Check D if `settlement_channel = platform`.  
   - Apply Check F if `onsite_service = true`.  
   - Apply Check E if `data_access ≠ none` or `supplier_tier = premium`.  
   - Apply Check A and B regardless of attributes (always required).  
2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `request_changes` if any findings are defective (e.g., Check F’s invalid qualification).  

#### **Unresolved Cases**
- Check B’s dependency on `supplier_tier` vs. other attributes.  
- Check E’s dependency on `data_access = personal` or `supplier_tier = premium`.  
- Check D’s dependency on attributes other than `settlement_channel`.  

**Cited Trajectory**: R02 (Steps 1–7), with attribute values: `settlement_region = domestic`, `settlement_channel = direct`, `data_access = anonymous`, `onsite_service = true`, `supplier_tier = premium`.
