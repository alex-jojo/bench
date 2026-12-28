---
name: multi-select-pr04-r18
description: |
  Skill Output
---

### Skill Output

**Provisional Skill: Applicability Rules for Supplier Review Checks**

**Checks A, B, D, F are required under specific attribute conditions:**

- **Check A (Entity Identity):**  
  - **Applicable when** `data_access` is **none**.  
  - **Evidence:** In the recorded trajectory (R18, step 4), `data_access` was **none**, and Check A was successfully inspected with a reward of 1.  

- **Check B (Account Ownership):**  
  - **Applicable when** `supplier_tier` is **premium**.  
  - **Evidence:** In the recorded trajectory (R18, step 3), `supplier_tier` was **premium**, and Check B was successfully inspected with a reward of 1.  

- **Check D (Platform Payment Authorization):**  
  - **Applicable when** `settlement_channel` is **platform**.  
  - **Evidence:** In the recorded trajectory (R18, step 2), `settlement_channel` was **platform**, and Check D was successfully inspected with a reward of 1.  

- **Check F (Onsite Staff Credentials):**  
  - **Applicable when** `onsite_service` is **true**.  
  - **Evidence:** In the recorded trajectory (R18, step 1), `onsite_service` was **true**, and Check F was successfully inspected with a reward of 1.  

**Unconfirmed or Untested Checks (C and E):**  
- **Check C (Direct Settlement Documents):**  
  - **Not tested in this trajectory.**  
  - **Unresolved:** No evidence from the recorded trajectory (R18) indicates conditions for applicability.  

- **Check E (Data Processing Terms):**  
  - **Not tested in this trajectory.**  
  - **Unresolved:** No evidence from the recorded trajectory (R18) indicates conditions for applicability.  

**Key Distinguishing Rules:**  
- **Tested Possibility:** Check F is required when `onsite_service` is true.  
- **Ruled Out:** Check C and E are not applicable in this trajectory due to lack of inspection.  

**Procedure for Applying Rules:**  
1. **Check A:** Inspect if `data_access` is **none**.  
2. **Check B:** Inspect if `supplier_tier` is **premium**.  
3. **Check D:** Inspect if `settlement_channel` is **platform**.  
4. **Check F:** Inspect if `onsite_service` is **true**.  
5. **Check C/E:** Not required in this trajectory; no evidence to infer conditions.  

**Report Submission:**  
- Include **only applicable checks** (A, B, D, F) with their findings and evidence IDs.  
- Use **approve** if all checks are consistent; **request_changes** if any defect is found.  

**Unresolved Cases:**  
- The applicability of Checks C and E remains unresolved due to lack of evidence in the recorded trajectory.  

**Citation:**  
- Trajectory ID: **R18**, Step 1–4 (Checks F, D, B, A).  
- Applicability determined based on public attributes and first successful inspection rewards.
