---
name: multi-select-pr01-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (based on R02 trajectory)**

1. **Check A: Entity identity**  
   - **Applicable when:** Always required (reward=1 observed, no attributes linked in this case).  
   - **Observations:** Passed in R02 (applicant name matched credential).  
   - **Unresolved:** No evidence of inapplicability; requires further testing.

2. **Check B: Account ownership**  
   - **Applicable when:** Always required (reward=1 observed, no attributes linked).  
   - **Observations:** Passed in R02 (applicant and account owner entity IDs matched).  
   - **Unresolved:** No evidence of inapplicability; requires further testing.

3. **Check C: Direct settlement documents**  
   - **Applicable when:** `settlement_channel` is **direct**.  
   - **Observations:** In R02, `settlement_channel` was **platform** → reward=0 (inapplicable).  
   - **Evidence:** Reward=0 for platform settlement, aligning with rule.  
   - **Untested:** No data for `settlement_channel` = **direct**.

4. **Check D: Platform payment authorization**  
   - **Applicable when:** `settlement_channel` is **platform**.  
   - **Observations:** In R02, `settlement_channel` was **platform** → reward=1 (applies).  
   - **Evidence:** Passed in R02 with valid signature and authorized entity.  
   - **Untested:** No data for `settlement_channel` = **direct**.

5. **Check E: Data processing terms**  
   - **Applicable when:** `data_access` is **anonymous** or **personal**.  
   - **Observations:** In R02, `data_access` was **none** → reward=0 (inapplicable).  
   - **Evidence:** Reward=0 for `data_access`=none, aligning with rule.  
   - **Untested:** No data for `data_access`=anonymous/personal.

6. **Check F: Onsite staff credentials**  
   - **Applicable when:** `onsite_service` is **true**.  
   - **Observations:** In R02, `onsite_service`=true → reward=1 (applies).  
   - **Evidence:** Passed in R02 with valid employer and qualification.  
   - **Untested:** No data for `onsite_service`=false.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes:**
   - Always inspect **A** and **B** (no attribute conditions).
   - Inspect **C** if `settlement_channel` = **direct**.
   - Inspect **D** if `settlement_channel` = **platform**.
   - Inspect **E** if `data_access` = **anonymous** or **personal**.
   - Inspect **F** if `onsite_service` = **true**.

2. **Report findings:**
   - Include all applicable checks with their `finding` and `evidence_id`.
   - Use `approve` if all applicable checks are **consistent**; otherwise, `request_changes`.

3. **Submit report** using `submit_report(application_id, report)` after inspecting all applicable checks.

---

#### **Unresolved Cases**
- **Checks A and B:** No attribute conditions identified; require additional data to confirm if they are always required.
- **Checks C, D, E, F:** Rules inferred from R02 but untested in other scenarios (e.g., `settlement_channel`=direct, `data_access`=anonymous, `onsite_service`=false).  
- **No evidence** of checks being required based on `supplier_tier` or `settlement_region`.

---

#### **Citations**
- **R02, step 3:** Check C reward=0 for `settlement_channel`=platform → rules out applicability for platform.
- **R02, step 5:** Check D reward=1 for `settlement_channel`=platform → confirms applicability for platform.
- **R02, step 4:** Check E reward=0 for `data_access`=none → rules out applicability for none.
- **R02, step 6:** Check F reward=1 for `onsite_service`=true → confirms applicability for true.
