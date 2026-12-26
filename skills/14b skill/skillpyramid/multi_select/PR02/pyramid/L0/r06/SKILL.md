---
name: multi-select-pr02-r06
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R06)**

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R06, `onsite_service: true` triggered Check F (evidence `V3`).  
   - **Unresolved:** No data on `onsite_service: false` cases.  

2. **Check B (Account Ownership)**  
   - **Applies when:** `data_access` is **anonymous** or **personal**.  
   - **Observation:** In R06, `data_access: anonymous` triggered Check B (evidence `V2`).  
   - **Unresolved:** No data on `data_access: none` cases.  

3. **Check A (Entity Identity)**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In R06, `supplier_tier: premium` triggered Check A (evidence `V1`).  
   - **Unresolved:** No data on `supplier_tier: standard` cases.  

4. **Check C (Direct Settlement Documents)**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** Not inspected in R06, but `settlement_channel: direct` may imply relevance.  
   - **Unresolved:** No direct evidence.  

5. **Check D (Platform Payment Authorization)**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** Not inspected in R06 (`settlement_channel: direct`).  
   - **Unresolved:** No evidence.  

6. **Check E (Data Processing Terms)**  
   - **Applies when:** `data_access` is **personal** or **anonymous**.  
   - **Observation:** Not inspected in R06 (`data_access: anonymous`).  
   - **Unresolved:** No evidence.  

---

#### **Procedure for Applying Rules**
1. **Identify Public Attributes:**  
   - Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application profile.  

2. **Select Applicable Checks:**  
   - **Check F:** Always required if `onsite_service: true`.  
   - **Check B:** Required if `data_access ≠ none`.  
   - **Check A:** Required if `supplier_tier: premium`.  
   - **Check C:** Required if `settlement_channel: direct` (tentative).  
   - **Check D:** Required if `settlement_channel: platform` (tentative).  
   - **Check E:** Required if `data_access ≠ none` (tentative).  

3. **Inspect and Report:**  
   - Call `inspect` for each applicable check, using the returned `evidence_id` and `finding`.  
   - Submit a report with only applicable checks. If any finding is defective (e.g., `account_owner_mismatch`), decide `request_changes`.  

---

#### **Unresolved Cases**
- **Check A:** Unclear if applicable for `supplier_tier: standard`.  
- **Check C/D/E:** No evidence for `settlement_channel: platform` or `data_access: none`.  
- **Check B/E:** Ambiguity in whether `data_access: anonymous` alone is sufficient.  

**Note:** These rules are provisional and require validation with additional trajectories. Do not assume exclusivity; preserve alternative explanations.
