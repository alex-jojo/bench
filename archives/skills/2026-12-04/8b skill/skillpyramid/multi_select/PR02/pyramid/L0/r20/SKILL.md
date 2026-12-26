---
name: multi-select-pr02-r20
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
1. **Check C (Direct settlement documents):**  
   - **Applicable if** `settlement_channel` is **direct**.  
   - *Observation:* Trajectory R20 (step 3) rewarded check C with `reward=1` for `settlement_channel=direct`.  

2. **Check D (Platform payment authorization):**  
   - **Applicable if** `settlement_channel` is **platform**.  
   - *Observation:* Trajectory R20 (step 5) had `reward=0` for check D, indicating inapplicability when `settlement_channel=direct`.  

3. **Check E (Data processing terms):**  
   - **Applicable if** `data_access` is **personal**.  
   - *Observation:* Trajectory R20 (step 4) rewarded check E with `reward=1` for `data_access=personal`.  

4. **Check F (Onsite staff credentials):**  
   - **Applicable if** `onsite_service` is **true**.  
   - *Observation:* Trajectory R20 (step 2) rewarded check F with `reward=1` for `onsite_service=true`.  

5. **Check A (Entity identity):**  
   - **Applicable** in this case, but **conditions not determined** from this single example.  
   - *Observation:* Trajectory R20 (step 1) rewarded check A with `reward=1`, but no attribute dependency is explicitly observed.  

6. **Check B (Account ownership):**  
   - **Applicable** in this case, but **conditions not determined** from this single example.  
   - *Observation:* Trajectory R20 (step 6) rewarded check B with `reward=1`, but no attribute dependency is explicitly observed.  

---

#### **Unresolved Cases**
- **Checks A and B:**  
  - No clear dependency on attributes (e.g., `supplier_tier`, `settlement_region`) is observed in this example.  
  - May require further data to determine their applicability rules.  

---

#### **Procedure for New Applications**
1. **Inspect checks based on attributes:**  
   - Use `settlement_channel` to determine applicability of **C** (direct) or **D** (platform).  
   - Use `data_access` to determine applicability of **E** (personal).  
   - Use `onsite_service` to determine applicability of **F** (true).  
   - **A** and **B** require additional data to confirm their conditions.  

2. **Submit report:**  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any check has a defective finding (e.g., check F’s `onsite_qualification_invalid`).  

3. **Handle untested possibilities:**  
   - **A** and **B** may depend on other attributes (e.g., `supplier_tier` or `settlement_region`), but this requires further validation.  

---

#### **Evidence from Trajectory R20**
- **Check A (step 1):** `reward=1` (applicable), but no attribute dependency observed.  
- **Check F (step 2):** `reward=1` (applicable), with `onsite_service=true`.  
- **Check C (step 3):** `reward=1` (applicable), with `settlement_channel=direct`.  
- **Check E (step 4):** `reward=1` (applicable), with `data_access=personal`.  
- **Check B (step 6):** `reward=1` (applicable), but no attribute dependency observed.  
- **Check D (step 5):** `reward=0` (inapplicable), with `settlement_channel=direct`.  

---

#### **Key Takeaways**
- **Settlement channel** (`direct`/`platform`) determines **C** and **D**.  
- **Data access** (`personal`) determines **E**.  
- **Onsite service** (`true`) determines **F**.  
- **A** and **B** require further analysis for their rules.  

This skill is provisional and must be validated with additional data to resolve unresolved cases.
