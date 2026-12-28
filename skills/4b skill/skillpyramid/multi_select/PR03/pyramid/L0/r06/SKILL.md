---
name: multi-select-pr03-r06
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applies always**: The check is always required, regardless of attributes.  
   - **Observation**: Found consistent results (applicant name matches credential).  
   - **Rule**: Always applicable.  

2. **Check B (Account Ownership)**  
   - **Applies always**: The check is always required.  
   - **Observation**: Found consistent results (entity IDs match).  
   - **Rule**: Always applicable.  

3. **Check E (Data Processing Terms)**  
   - **Applies when `data_access` is not "personal"**:  
     - **Observation**: Applied (data_access = "anonymous") and found "data_terms_missing" (deletion terms absent).  
     - **Rule**: Required if `data_access` is "anonymous" or "none".  

4. **Check F (Onsite Staff Credentials)**  
   - **Applies when `onsite_service` is true**:  
     - **Observation**: Applied (onsite_service = true) and found consistent results.  
     - **Rule**: Required if `onsite_service` is true.  

5. **Check C (Direct Settlement Documents)**  
   - **Unresolved**: Not inspected in this trajectory.  
   - **Possibility**: May depend on `settlement_channel` (direct) or `settlement_region` (overseas).  
   - **Untested**: No evidence in this case to determine applicability.  

6. **Check D (Platform Payment Authorization)**  
   - **Unresolved**: Not inspected in this trajectory.  
   - **Possibility**: May depend on `settlement_channel` (direct vs. platform).  
   - **Untested**: No evidence in this case to determine applicability.  

---

#### **Key Distinctions**  
- **Tested**:  
  - Check E is **required** when `data_access` is not "personal" (e.g., "anonymous").  
  - Check F is **required** when `onsite_service` is true.  

- **Ruled Out**:  
  - Check C and D are **not applicable** in this case (not inspected).  
  - Check E is **not inapplicable** despite "data_terms_missing" (the check is still applicable, but the finding is defective).  

---

#### **Unresolved Cases**  
- **Check C**: May depend on `settlement_channel` (direct) or `settlement_region` (overseas). Requires further evidence.  
- **Check D**: May depend on `settlement_channel` (direct vs. platform). Requires further evidence.  

---

#### **Procedure for Applying Rules**  
1. **Check A**: Always apply.  
2. **Check B**: Always apply.  
3. **Check E**: Apply if `data_access` is "anonymous" or "none".  
4. **Check F**: Apply if `onsite_service` is true.  
5. **Check C/D**: Inspect only if attributes suggest applicability (e.g., `settlement_channel` for C, `settlement_channel` for D).  
6. **Submit Report**: Include all applicable checks, their findings, and decisions. Use `request_changes` if any finding is defective (e.g., "data_terms_missing" in Check E).  

---

#### **Citation**  
- **Trajectory R06**:  
  - Check A: Step 1, reward 1 (applies).  
  - Check B: Step 3, reward 1 (applies).  
  - Check E: Step 2, reward 1 (applies, but finding is defective).  
  - Check F: Step 4, reward 1 (applies).  
  - Check C/D: Not inspected.  

**Unresolved**: Check C and D require further evidence to determine applicability.
