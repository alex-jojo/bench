

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**
Each check is evaluated based on the public attributes of the application. The rules are derived from historical trajectories and validated against counterexamples.

---

**A. Entity identity**  
- **Always required** regardless of attributes.  
  - *Observation*: Done in all trajectories where it was inspected (e.g., R02, R08, R15), even when `data_access` was `none` or `anonymous`.  
  - *Counterexample*: Not done in R01 (but this may reflect a reviewer omission, not a rule exception).  

**B. Account ownership**  
- **Always required** regardless of attributes.  
  - *Observation*: Performed in all trajectories where it was inspected (e.g., R01, R02, R05, R06).  
  - *Counterexample*: None observed.  

**C. Direct settlement documents**  
- **Required if** `settlement_channel` is `direct`.  
  - *Observation*: Done in R03, R14, R20 (all with `settlement_channel: direct`).  
  - *Counterexample*: Not done in R02 (where `settlement_channel: platform`).  

**D. Platform payment authorization**  
- **Required if** `settlement_channel` is `platform`.  
  - *Observation*: Done in R04, R09, R12 (all with `settlement_channel: platform`).  
  - *Counterexample*: Not done in R03 (where `settlement_channel: direct`).  

**E. Data processing terms**  
- **Required if** `data_access` is `personal`.  
  - *Observation*: Done in R01, R07, R16 (all with `data_access: personal`).  
  - *Counterexample*: Not done in R02 (where `data_access: anonymous`) or R05 (where `data_access: none`).  

**F. Onsite staff credentials**  
- **Required if** `onsite_service` is `true`.  
  - *Observation*: Done in R01, R04, R08 (all with `onsite_service: true`).  
  - *Counterexample*: Not done in R05 (where `onsite_service: false`).  

---

#### **Procedure for Applying Rules and Submitting the Report**
1. **Inspect all checks A and B** (always required).  
   - Use `inspect(application_id, "A")` and `inspect(application_id, "B")`.  

2. **Conditionally inspect other checks**:  
   - **Check C**: If `settlement_channel: direct`, call `inspect(application_id, "C")`.  
   - **Check D**: If `settlement_channel: platform`, call `inspect(application_id, "D")`.  
   - **Check E**: If `data_access: personal`, call `inspect(application_id, "E")`.  
   - **Check F**: If `onsite_service: true`, call `inspect(application_id, "F")`.  

3. **Compile findings**:  
   - Include all checks that were inspected (regardless of their reward status).  
   - Use the `finding` and `evidence_id` from each inspection.  

4. **Submit the report**:  
   - If **any check has a defective finding** (e.g., `"account_owner_mismatch"`, `"onsite_qualification_invalid"`), set `decision: "request_changes"`.  
   - If **all checks are consistent**, set `decision: "approve"`.  

---

#### **Example Trajectory Analysis**
- **R01**:  
  - `settlement_channel: direct`, `onsite_service: true`, `data_access: personal` → Checks A, B, C, E, F required.  
  - *Note*: Check A was not done in the recorded steps, but the rule mandates it.  

- **R02**:  
  - `settlement_channel: platform`, `data_access: anonymous`, `onsite_service: false` → Checks A, B, D required.  

- **R04**:  
  - `settlement_channel: platform`, `onsite_service: true` → Checks A, B, D, F required.  

---

#### **Unresolved Cases**
- **Check A and B**: The policy explicitly requires them always, but historical records show they were sometimes skipped. This may reflect reviewer behavior, not a rule exception.  
- **Check E**: No evidence of requirement when `data_access: anonymous` (only `personal`), but this aligns with the rule.  

---

#### **Final Skill Summary**
- **Always inspect checks A and B**.  
- **Conditionally inspect** C, D, E, F based on `settlement_channel`, `data_access`, and `onsite_service`.  
- **Submit a report** with all applicable checks and their findings, using `approve` or `request_changes` based on defects.  

This skill is grounded in the observed patterns across all trajectories and adheres to the fixed policy described in the task.