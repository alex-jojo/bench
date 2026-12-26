---
name: multi-select-pr04-r03
description: |
  Provisional Skill for Supplier Review (Instance R03)
---

### Provisional Skill for Supplier Review (Instance R03)

#### **Applicability Rules from Observed Trajectory**
1. **Check E (Data processing terms):**  
   - **Applies when** `data_access` is **personal**.  
   - **Observation:** In trajectory R03, `data_access` was **personal**, and the first inspection of check E received a **reward of 1**, confirming applicability. The check validated presence of purpose limitations, access controls, and deletion terms.  
   - **Unresolved:** No counterexamples yet. Requires testing with `data_access = anonymous` or `none` to confirm exclusivity.

2. **Check A (Entity identity):**  
   - **Applies unconditionally** (no attributes tested).  
   - **Observation:** Check A was applicable in R03 (`reward = 1`), but no attributes (e.g., `supplier_name`, `credential_name`) are part of the public schema. This may indicate a **fixed requirement** or a dependency on unrecorded attributes.  
   - **Unresolved:** No evidence of conditional applicability. Further testing needed to confirm if it is always required.

3. **Check C (Direct settlement documents):**  
   - **Does not apply when** `settlement_channel` is **platform**.  
   - **Observation:** In R03, `settlement_channel = platform`, and the first inspection of check C received **reward = 0**, indicating inapplicability. The check’s material was valid but irrelevant.  
   - **Unresolved:** No data on whether it applies for `settlement_channel = direct`.

---

#### **Untested Checks (No Observations in R03)**
- **Check B (Account ownership):** No inspection.  
- **Check D (Platform payment authorization):** No inspection.  
- **Check F (Onsite staff credentials):** No inspection.  
  - **Possibility:** May depend on `onsite_service = true` (as in R03), but this is unconfirmed. Requires testing with `onsite_service = false`.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes:**  
   - Always inspect **E** if `data_access = personal`.  
   - Always inspect **A** (no attribute dependency observed).  
   - Skip **C** if `settlement_channel = platform`.  
   - For untested checks (B, D, F), inspect only if attributes suggest relevance (e.g., `onsite_service = true` for F).  

2. **Report findings:**  
   - Include only checks with **reward = 1** or **defective findings** (e.g., `finding = inconsistent`).  
   - Use `request_changes` if any applicable check has a defective finding.  

3. **Submit report:**  
   - After inspecting all applicable checks, call `submit_report` with findings and evidence IDs.  

---

#### **Citations**
- **Check E applicability:** Trajectory R03, step 1 (reward = 1).  
- **Check A applicability:** Trajectory R03, step 2 (reward = 1).  
- **Check C inapplicability:** Trajectory R03, step 3 (reward = 0).  

**Note:** This skill is provisional. Further data is needed to confirm rules for checks B, D, F and to resolve ambiguities in A and E.
