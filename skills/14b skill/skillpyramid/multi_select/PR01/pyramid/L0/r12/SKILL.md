---
name: multi-select-pr01-r12
description: |
  Provisional Skill: Supplier Application Review Policy
---

### Provisional Skill: Supplier Application Review Policy

#### **Established Applicability Rules**  
From the trajectory **R12** (application `P1`, supplier tier `premium`), the following conditions are **established** for check applicability:  

1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
   - Observed in R12: `settlement_channel` = `direct` → Check C was inspected and marked *consistent*.  
   - **Evidence**: Step 4, reward = 1.  

2. **Check F (Onsite staff credentials)** applies when `onsite_service` is **true**.  
   - Observed in R12: `onsite_service` = `true` → Check F was inspected but found *defective* (`onsite_qualification_invalid`).  
   - **Evidence**: Step 1, reward = 1.  

3. **Check A (Entity identity)** applies when the applicant’s name matches the credential name.  
   - Observed in R12: `supplier_name` = `S1`, `credential_name` = `S1` → Check A was inspected and marked *consistent*.  
   - **Note**: This is a single example; cannot confirm if this is a universal rule.  

4. **Check B (Account ownership)** applies when the applicant’s entity ID matches the account owner’s.  
   - Observed in R12: `applicant_entity_id` = `U1`, `account_owner_entity_id` = `U1` → Check B was inspected and marked *consistent*.  
   - **Note**: Single example; rule not confirmed.  

5. **Check E (Data processing terms)** applies when `data_access` is **personal**.  
   - Observed in R12: `data_access` = `personal` → Check E was inspected and marked *consistent*.  
   - **Note**: Single example; cannot confirm if this applies to `anonymous` or `none`.  

---

#### **Untested Possibilities**  
- **Check D (Platform payment authorization)**: Not inspected in R12.  
  - **Hypothesis**: May apply when `settlement_channel` is **platform** (not `direct`).  
  - **Unresolved**: No evidence in R12 to confirm or rule out this condition.  

- **Check E (Data processing terms)**: Unclear if applicable for `data_access` = `anonymous` or `none`.  
  - **Unresolved**: Requires additional examples.  

- **Check A/B**: Rules depend on entity ID/name matching, but cannot confirm if these checks are always required or conditional on other attributes (e.g., `supplier_tier`).  

---

#### **Procedure for Future Applications**  
1. **Inspect checks based on attributes**:  
   - **C** if `settlement_channel` = `direct`.  
   - **F** if `onsite_service` = `true`.  
   - **A/B/E** if entity/name/ID matches or `data_access` = `personal`.  
   - **D** if `settlement_channel` = `platform`.  

2. **Report findings**:  
   - Include all applicable checks (with evidence IDs and findings).  
   - Use **`request_changes`** if any finding is defective (e.g., `onsite_qualification_invalid`).  

3. **Preserve alternatives**:  
   - If a check is untested (e.g., D), defer to policy unless new evidence emerges.  

---

#### **Unresolved Cases**  
- **Check D**: No trajectory data confirms its applicability.  
- **Check E**: Unclear if `data_access` = `anonymous` or `none` triggers the check.  
- **Check A/B**: No evidence of mismatched names/IDs; cannot confirm if these checks are always required.  

**Cite**: Trajectory R12, steps 1–6.
