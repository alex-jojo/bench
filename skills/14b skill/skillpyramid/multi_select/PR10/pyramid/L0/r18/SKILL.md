---
name: multi-select-pr10-r18
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules from Trajectory R18**
1. **Check A (Entity identity):**  
   - **Applies when** `supplier_tier` is **premium**.  
   - **Observation:** In R18, `supplier_tier` = "premium" and the check was applicable (reward = 1).  
   - **Unresolved:** No evidence of dependency on other attributes (e.g., `settlement_region`).  

2. **Check B (Account ownership):**  
   - **Applies when** `data_access` is **personal**.  
   - **Observation:** In R18, `data_access` = "personal" and the check was applicable (reward = 1).  
   - **Unresolved:** No evidence of dependency on other attributes (e.g., `onsite_service`).  

3. **Check E (Data processing terms):**  
   - **Applies when** `data_access` is **personal**.  
   - **Observation:** In R18, `data_access` = "personal" and the check was applicable (reward = 1).  
   - **Unresolved:** No evidence of dependency on other attributes (e.g., `settlement_channel`).  

4. **Check F (Onsite staff credentials):**  
   - **Applies when** `onsite_service` is **true**.  
   - **Observation:** In R18, `onsite_service` = true and the check was applicable (reward = 1).  
   - **Unresolved:** No evidence of dependency on other attributes (e.g., `supplier_tier`).  

5. **Check C (Direct settlement documents):**  
   - **Untested:** Not inspected in R18.  
   - **Possibility:** May apply when `settlement_channel` is **direct**, but this is unconfirmed.  

6. **Check D (Platform payment authorization):**  
   - **Untested:** Not inspected in R18.  
   - **Possibility:** May apply when `settlement_channel` is **platform**, but this is unconfirmed.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes:**  
   - For `supplier_tier` = "premium", inspect **Check A**.  
   - For `data_access` = "personal", inspect **Checks B and E**.  
   - For `onsite_service` = true, inspect **Check F**.  

2. **Handle untested checks:**  
   - **Check C** may be required for `settlement_channel` = "direct" (not tested here).  
   - **Check D** may be required for `settlement_channel` = "platform" (not tested here).  

3. **Report findings:**  
   - Include only applicable checks with their `finding` and `evidence_id`.  
   - Use `request_changes` if any applicable check has a defective finding (e.g., Check E in R18).  

---

#### **Key Constraints**
- **No evidence** supports dependencies involving more than two attributes per check.  
- **No evidence** rules out checks C or D in this instance.  
- **Single example** (R18) cannot establish universal rules (e.g., Check A may apply to other tiers).  

**Cite:** Trajectory R18 (steps 1–5).
