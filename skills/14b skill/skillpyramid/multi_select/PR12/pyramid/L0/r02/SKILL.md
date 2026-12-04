---
name: multi-select-pr12-r02
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Observed Trajectory R02)**

1. **Check A (Entity identity):**  
   - **Observation:** Applied (reward=1) when `supplier_name` matches credential name.  
   - **Rule:** Always required (no attribute dependency observed).  
   - **Unresolved:** No evidence for exceptions; depends on name matching, which is not tied to the five public attributes.  

2. **Check B (Account ownership):**  
   - **Observation:** Applied (reward=1) when `applicant_entity_id` matches `account_owner_entity_id`.  
   - **Rule:** Always required (no attribute dependency observed).  
   - **Unresolved:** No evidence for exceptions; depends on entity ID matching, unrelated to the five public attributes.  

3. **Check C (Direct settlement documents):**  
   - **Observation:** Applied (reward=1) when `settlement_channel` is **direct**.  
   - **Rule:** Required if `settlement_channel` is **direct**.  
   - **Unresolved:** Untested for `settlement_channel` = **platform**.  

4. **Check D (Platform payment authorization):**  
   - **Observation:** Not applied (reward=0) when `settlement_channel` is **direct**.  
   - **Rule:** **Not required** if `settlement_channel` is **direct**.  
   - **Unresolved:** Untested for `settlement_channel` = **platform** (could apply there).  

5. **Check E (Data processing terms):**  
   - **Observation:** Applied (reward=1) when `data_access` is **anonymous**.  
   - **Rule:** Required if `data_access` is **anonymous** or **personal** (not tested for **none**).  
   - **Unresolved:** Untested for `data_access` = **none** (could be excluded).  

6. **Check F (Onsite staff credentials):**  
   - **Observation:** Applied (reward=1) when `onsite_service` is **true**.  
   - **Rule:** Required if `onsite_service` is **true**.  
   - **Unresolved:** Untested for `onsite_service` = **false**.  

---

#### **Procedure for Applying Rules**

1. **Use the five public attributes** (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine check applicability.  
2. **Inspect checks** based on the following conditions:  
   - **Check C:** Only if `settlement_channel` = **direct**.  
   - **Check D:** Only if `settlement_channel` = **platform** (untested).  
   - **Check E:** Only if `data_access` = **anonymous** or **personal** (untested for **none**).  
   - **Check F:** Only if `onsite_service` = **true**.  
   - **Checks A/B:** Always inspect, as no attribute dependency is observed.  
3. **Submit a report** with findings for all applicable checks. If any finding is **defective** (e.g., `onsite_qualification_invalid`), set `decision` to **request_changes**.  

---

#### **Key Inferences from Trajectory R02**

- **Confirmed Rules:**  
  - `settlement_channel` = **direct** → Check C applies, Check D does not.  
  - `data_access` = **anonymous** → Check E applies.  
  - `onsite_service` = **true** → Check F applies.  

- **Unresolved Cases:**  
  - Check D’s applicability for `settlement_channel` = **platform**.  
  - Check E’s applicability for `data_access` = **none**.  
  - Check F’s applicability for `onsite_service` = **false**.  

- **No attribute dependencies** observed for Checks A and B (always required).  

---

#### **Final Notes**
- **Do not assume** always/never rules for untested cases (e.g., Check D on platform, Check E on none).  
- **Preserve alternative explanations** (e.g., Check A/B might depend on unobserved factors like name/ID matching).  
- **Use the observed conditions** as a provisional guide, but validate with new data.  

**Cited Trajectory:** R02 (steps 1–7).
