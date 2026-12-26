<trajectory_skill id="R01">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Inferred from Trajectory R01**
1. **Check A (Entity identity):**  
   - **Applies** when `supplier_tier` is **premium**.  
   - **Observation:** In R01, `supplier_tier: premium` and the first inspection of A returned `reward: 1` (applies).  
   - **Unresolved:** No evidence for `supplier_tier: standard` or other attributes (e.g., `data_access`, `settlement_region`).

2. **Check B (Account ownership):**  
   - **Applies** when `supplier_tier` is **premium**.  
   - **Observation:** In R01, `supplier_tier: premium` and the first inspection of B returned `reward: 1` (applies).  
   - **Unresolved:** No evidence for `supplier_tier: standard` or other attributes.

3. **Check E (Data processing terms):**  
   - **Does not apply** when `data_access` is **anonymous**.  
   - **Observation:** In R01, `data_access: anonymous` and the first inspection of E returned `reward: 0` (inapplicable).  
   - **Unresolved:** No evidence for `data_access: personal` or `none`.

4. **Checks C, D, F:**  
   - **Unresolved conditions.**  
   - **No inspections** were performed for these checks in R01.  
   - **Possible dependencies:**  
     - **C (Direct settlement documents):** May depend on `settlement_channel: direct` (observed in R01).  
     - **D (Platform payment authorization):** May depend on `settlement_channel: platform`.  
     - **F (Onsite staff credentials):** May depend on `onsite_service: true` (observed as `false` in R01).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks A and B** if `supplier_tier: premium`.  
   - Use `inspect(application_id, "A")` and `inspect(application_id, "B")`.  
   - Include findings in the report if applicable.  

2. **Inspect check E** only if `data_access: personal`.  
   - Skip if `data_access: anonymous` or `none`.  

3. **For checks C, D, F:**  
   - **Do not inspect** unless evidence links them to specific attributes (e.g., `settlement_channel: direct` for C, `onsite_service: true` for F).  
   - **Unresolved:** No rules confirmed for these checks in the given data.  

---

#### **Report Submission**
- **Decision:**  
  - **Approve** if all applicable checks pass (e.g., A and B in R01).  
  - **Request changes** if any applicable check fails (e.g., E in R01 failed due to missing terms).  

- **Example Report (from R01):**  
  ```json
  {
    "checks": [
      {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
      {"check_id": "B", "finding": "consistent", "evidence_id": "V1"}
    ],
    "decision": "approve"
  }
  ```

---

#### **Unresolved Cases**
- **Checks C, D, F:** No evidence links them to attributes in R01.  
- **Check E:** Only tested for `data_access: anonymous` (inapplicable). Need data for `data_access: personal` to confirm applicability.  
- **Supplier_tier: standard:** No checks were tested for this tier.  

---

**Citations:**  
- Trajectory R01, steps 1–3 (inspections of A, B, E).  
- Reward logic: First valid inspection reward = 1 (applies) or 0 (inapplicable).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Each Check**  
Based on the observations from trajectory **R02** (application **P1**), the following rules are inferred for each check. These rules are grounded in the attributes of the application and the first successful inspection outcomes. Unresolved cases are explicitly noted.

---

#### **Check A: Entity identity**  
- **Observation**: Reward = 1 (applies).  
- **Attributes**: No clear dependency on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). The check passed due to matching names (material fact), but the policy specifies checks depend **only on public attributes**.  
- **Conclusion**: **Unresolved**. Cannot determine applicability rules from this data alone. Requires further examples to identify attribute dependencies.

---

#### **Check B: Account ownership**  
- **Observation**: Reward = 1 (applies).  
- **Attributes**: `supplier_tier` = **premium**.  
- **Conclusion**: **Required when `supplier_tier` is premium**.  
- **Evidence**: Trajectory R02, step 3.

---

#### **Check C: Direct settlement documents**  
- **Observation**: Reward = 0 (does not apply).  
- **Attributes**: `settlement_channel` = **direct**.  
- **Conclusion**: **Not required when `settlement_channel` is direct**.  
- **Evidence**: Trajectory R02, step 2.  
- **Untested Possibility**: May be required if `settlement_channel` is **platform** (not confirmed here).

---

#### **Check D: Platform payment authorization**  
- **Observation**: Reward = 0 (does not apply).  
- **Attributes**: `settlement_channel` = **direct**.  
- **Conclusion**: **Not required when `settlement_channel` is direct**.  
- **Evidence**: Trajectory R02, step 4.  
- **Untested Possibility**: May be required if `settlement_channel` is **platform** (not confirmed here).

---

#### **Check E: Data processing terms**  
- **Observation**: Reward = 1 (applies).  
- **Attributes**: `data_access` = **personal**.  
- **Conclusion**: **Required when `data_access` is personal**.  
- **Evidence**: Trajectory R02, step 1.

---

#### **Check F: Onsite staff credentials**  
- **Observation**: Reward = 0 (does not apply).  
- **Attributes**: `onsite_service` = **false**.  
- **Conclusion**: **Not required when `onsite_service` is false**.  
- **Evidence**: Trajectory R02, step 6.  
- **Untested Possibility**: May be required if `onsite_service` is **true** (not confirmed here).

---

### **Procedure for Applying Rules**  
1. **Review Application Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Apply Rules**:  
   - **Check B**: Include if `supplier_tier` is **premium**.  
   - **Check C**: Include if `settlement_channel` is **platform**.  
   - **Check D**: Include if `settlement_channel` is **platform**.  
   - **Check E**: Include if `data_access` is **personal**.  
   - **Check F**: Include if `onsite_service` is **true**.  
   - **Check A**: **Unresolved**; defer to further examples or default inclusion.  
3. **Inspect and Report**: For each applicable check, call `inspect` to gather findings and evidence. Submit a report with only applicable checks, their findings, and evidence IDs.  
4. **Decision**: Use `approve` if all applicable checks are **consistent**; use `request_changes` if any finding is **defective**.

---

### **Unresolved Cases**  
- **Check A**: No attribute dependency identified. Requires additional data to resolve.  
- **Check C and D**: Untested for `settlement_channel` = **platform**.  
- **Check F**: Untested for `onsite_service` = **true**.  

This skill is provisional and must be validated with further examples.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R03)**

1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: In R03, `data_access: personal` triggered a successful inspection (reward 1) with consistent findings.  
   - **Unresolved**: No counterexamples yet.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In R03, `onsite_service: true` triggered a successful inspection (reward 1) with consistent findings.  
   - **Unresolved**: No counterexamples yet.  

3. **Check B (Account ownership)**  
   - **Possibly applies when**: `data_access` is **personal** and/or `supplier_tier` is **premium**.  
   - **Evidence**: In R03, `data_access: personal` and `supplier_tier: premium` triggered a successful inspection (reward 1).  
   - **Unresolved**: Need more data to confirm dependency on `supplier_tier` or `data_access` alone.  

4. **Check A (Entity identity)**  
   - **Unresolved**: No clear attribute dependency. Inspected in R03 but no attributes directly link to its applicability.  
   - **Observation**: Applied in R03 regardless of `supplier_tier` or other attributes.  

5. **Check C (Direct settlement documents)**  
   - **Unresolved**: Not inspected in R03.  
   - **Hypothesis**: May apply when `settlement_channel` is **direct**, but unconfirmed.  

6. **Check D (Platform payment authorization)**  
   - **Unresolved**: Not inspected in R03.  
   - **Hypothesis**: May apply when `settlement_channel` is **platform**, but unconfirmed.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - **Always inspect** `E` if `data_access: personal`.  
   - **Always inspect** `F` if `onsite_service: true`.  
   - **Inspect** `B` if `data_access: personal` (and possibly `supplier_tier: premium`).  
   - **Inspect** `A` if no other rules override it (unresolved).  
   - **Do not inspect** `C` or `D` unless `settlement_channel` is **direct** or **platform**, respectively (unconfirmed).  

2. **Report findings**:  
   - Include only checks with confirmed applicability (e.g., `E`, `F`).  
   - If `A` or `B` are inspected, include their findings and evidence IDs.  
   - Use `request_changes` if any applicable check has a defective finding (e.g., `A` in R03).  

3. **Unresolved cases**:  
   - **Check C/D**: No evidence yet; avoid assumptions.  
   - **Check A/B**: Need more data to confirm attribute dependencies.  

---

#### **Citations**  
- **Check E**: Trajectory R03, step 3 (reward 1).  
- **Check F**: Trajectory R03, step 4 (reward 1).  
- **Check B**: Trajectory R03, step 2 (reward 1).  
- **Check A**: Trajectory R03, step 2 (reward 1, but no attribute link).  

**Note**: This skill is provisional. Additional trajectories are needed to confirm rules for checks A, B, C, and D.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Review Policy

#### **Applicability Rules Inferred from Trajectory R04**
1. **Check D (Platform payment authorization)**  
   - **Observation**: In the application with `settlement_channel: direct`, the first inspection of Check D returned a **reward of 0**, indicating the check was **not applicable**.  
   - **Rule**: Check D is **not required** when `settlement_channel` is **direct**.  
   - **Unresolved Possibility**: Check D may be required when `settlement_channel` is **platform**, but this is untested in the provided data.

2. **Other Checks (A, B, C, E, F)**  
   - **Observation**: No inspections or rewards were recorded for Checks A, B, C, E, or F in this trajectory.  
   - **Unresolved Conditions**: The applicability of these checks cannot be determined from this single example. They may depend on attributes like `supplier_tier`, `data_access`, or `onsite_service`, but no evidence is available to confirm this.

---

#### **Procedure for Applying Rules**
1. **Inspect Check D** first if `settlement_channel` is **direct** (as in this case). If the reward is 0, skip it.  
2. **For other checks**, no rules can be applied based on this trajectory. Further inspections or data from additional trajectories are required to determine their conditions.  

---

#### **Report Submission**
- Include **only applicable checks** (e.g., A, B, and D in this case, but D was found inapplicable).  
- Use findings and evidence IDs from successful inspections (e.g., `V1`, `V2`, `V3`).  
- **Decision**: Approve if all applicable checks are consistent; otherwise, request changes.  

---

#### **Caveats**
- **Single Example Limitation**: This trajectory provides no evidence for Checks A, B, C, E, or F. Rules for these checks remain **unresolved**.  
- **No Conflicts Observed**: No contradictory findings or rewards were recorded in this episode.  

**Trajectory Reference**: R04, Steps 1–4.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed from Trajectory R05)**

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R05, `onsite_service: true` triggered inspection of Check F, which found "consistent" evidence (`evidence_id: V1`).  
   - **Unresolved**: No data on whether `supplier_tier` (premium) affects this check.  

2. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R05, `settlement_channel: platform` likely requires this check, though it was **not inspected** in this trajectory.  
   - **Unresolved**: No evidence of inspection or reward for Check D in R05.  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: Not inspected in R05 (`settlement_channel: platform`), so no evidence of applicability here.  

4. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: Not inspected in R05 (`data_access: anonymous`), so no evidence of applicability here.  

5. **Check A (Entity Identity)**  
   - **Observation**: Applied in R05 with `supplier_name` matching `credential_name` (`S1`).  
   - **Unresolved**: No attributes (e.g., `data_access`, `supplier_tier`) explicitly tied to this check. May be **always required** or depend on unobserved conditions.  

6. **Check B (Account Ownership)**  
   - **Observation**: Applied in R05 with `applicant_entity_id` mismatched to `account_owner_entity_id` (`U1` vs. `U2`).  
   - **Unresolved**: No attributes (e.g., `supplier_tier`, `settlement_region`) explicitly tied to this check. May be **always required** or depend on unobserved conditions.  

---

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes**:  
   - Use `inspect` for:  
     - **Check F** if `onsite_service: true`.  
     - **Check D** if `settlement_channel: platform`.  
     - **Check C** if `settlement_channel: direct`.  
     - **Check E** if `data_access: personal`.  
   - **Checks A and B** are applied **always** (based on R05), but this may require further validation.  

2. **Report Findings**:  
   - Include only checks with `reward: 1` or `reward: 0` (defective material).  
   - Use `submit_report` with:  
     - `decision: request_changes` if any check has a defective finding (e.g., `account_owner_mismatch`).  
     - `decision: approve` if all applicable checks are consistent.  

3. **Unresolved Cases**:  
   - **Checks A and B**: No attribute-based rule inferred. May require additional data to confirm if they are always required or depend on other attributes.  
   - **Check D**: Not inspected in R05, but inferred to apply when `settlement_channel: platform`.  

---

#### **Citations**
- **Check F**: R05, step 1 (`onsite_service: true`, reward: 1).  
- **Check A**: R05, step 2 (`supplier_name: S1`, reward: 1).  
- **Check B**: R05, step 3 (`applicant_entity_id: U1` vs. `account_owner_entity_id: U2`, reward: 1).  
- **Check D**: Not inspected in R05, but inferred from `settlement_channel: platform`.  

**Note**: A single trajectory cannot confirm always/never rules. Repeated inspections or additional data are needed for Checks A, B, C, and E.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R06)**

1. **Check A (Entity identity)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R06, `onsite_service: true` triggered Check A (reward = 1). The finding was a mismatch, but applicability depends only on the attribute, not the material validity.  

2. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R06, `settlement_channel: direct` triggered Check C (reward = 1).  

3. **Check D (Platform payment authorization)**  
   - **Does not apply when**: `settlement_channel` is **direct**.  
   - **Observation**: In R06, `settlement_channel: direct` resulted in reward = 0 for Check D, indicating inapplicability.  

#### **Unresolved Cases**  
- **Checks B, E, F**: No observations in R06 provide evidence for their applicability rules.  
- **Check A vs. Check F**: Both may relate to `onsite_service: true`, but Check F (Onsite staff credentials) was not inspected in R06. Further data is needed to distinguish their conditions.  

#### **Procedure for Applying Rules**  
1. **Inspect Check A** if `onsite_service: true`.  
2. **Inspect Check C** if `settlement_channel: direct`.  
3. **Skip Check D** if `settlement_channel: direct`.  
4. **For other checks (B, E, F)**: No rules inferred; require additional observations.  

#### **Report Submission**  
- Include findings from applicable checks (e.g., Check A and C in R06).  
- Use `request_changes` if any finding is defective (e.g., Check A’s `subject_identity_mismatch`).  
- Do not include checks with no evidence of applicability (e.g., Check D in R06).  

**Cited Trajectory**: R06 (steps 1–4).  
**Unresolved**: Conditions for Checks B, E, F and interactions beyond observed attributes.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Application Review

#### **Observed Applicability Rules (from Trajectory R07)**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R07, `settlement_channel` was `direct`, and the check was applied successfully.  
   - **Evidence**: `observation.reward == 1` for the first inspection of C.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R07, `onsite_service` was `true`, and the check was applied successfully.  
   - **Evidence**: `observation.reward == 1` for the first inspection of F.  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R07, `data_access` was `personal`, and the check was applied successfully.  
   - **Evidence**: `observation.reward == 1` for the first inspection of E.  

4. **Check A (Entity identity)**  
   - **Unresolved condition**: No clear attribute dependency inferred from this trajectory.  
   - **Observation**: Applied in R07, but no attribute (e.g., `supplier_tier`, `data_access`) was explicitly tied to its applicability.  
   - **Possibility**: May apply universally or depend on unobserved attributes (e.g., `supplier_tier == "premium"`).  

---

#### **Untested Possibilities vs. Ruled-Out Cases**

- **Untested Possibilities**:  
  - Check B (Account ownership) and D (Platform payment authorization) were **not inspected** in R07.  
  - Check A’s dependency on attributes remains **unresolved** (e.g., could depend on `supplier_tier` or `data_access`).  

- **Ruled-Out Cases**:  
  - **Check D** does not apply when `settlement_channel == "direct"` (R07’s context).  
  - **Check B** was not triggered in this scenario, but its conditions (e.g., `supplier_tier`, `data_access`) are untested.  

---

#### **Procedure for Future Applications**

1. **Inspect checks based on attributes**:  
   - If `settlement_channel == "direct"`, inspect **C**.  
   - If `onsite_service == true`, inspect **F**.  
   - If `data_access == "personal"`, inspect **E**.  
   - If `supplier_tier == "premium"` or `data_access == "personal"`, consider inspecting **A** (tentative).  

2. **Submit report**:  
   - Include findings for applicable checks (e.g., C, E, F in R07).  
   - Use `decision: "approve"` if all findings are consistent; otherwise, `request_changes`.  

3. **Reserve calls**:  
   - Use remaining calls to inspect untested checks (e.g., B, D) if attributes suggest applicability.  

---

#### **Limitations**  
- A single trajectory cannot confirm universal rules (e.g., Check A’s conditions).  
- Uninspected checks (B, D) may apply under unobserved attribute combinations.  

**Cite**: Trajectory R07 (steps 1–5) for observed conditions.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Established from Observations)**
1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Observation:** In trajectory R08, `settlement_channel` was `"direct"`, and the check was applicable (reward 1).  
   - **Evidence:** `{"certificate_number":"C1","issuer_verified":true,"valid_on_application_date":true}` (evidence ID `V3`).  

2. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Observation:** In trajectory R08, `settlement_channel` was `"direct"`, and the check was **not** applicable (reward 0).  
   - **Evidence:** `{"applicant_entity_id":"U1","authorized_entity_id":"U1","signature_verified":true}` (evidence ID `V6`).  

3. **Check E (Data processing terms)**  
   - **Applies when:** `data_access != "none"`  
   - **Observation:** In trajectory R08, `data_access` was `"none"`, and the check was **not** applicable (reward 0).  
   - **Evidence:** `{"terms_present":["purpose_limitation","access_control","deletion"]}` (evidence ID `V5`).  

4. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service == true`  
   - **Observation:** In trajectory R08, `onsite_service` was `false`, and the check was **not** applicable (reward 0).  
   - **Evidence:** `{"applicant_entity_id":"U1","employer_entity_id":"U1","qualification_valid":true}` (evidence ID `V1`).  

---

#### **Unresolved Cases (Need More Data)**
- **Check A (Entity identity):**  
  - **Observation:** Applicable (reward 1) in trajectory R08, but no attributes (e.g., `supplier_tier`, `settlement_region`) were explicitly tied to this outcome.  
  - **Untested Possibility:** May always apply or depend on other attributes (e.g., `supplier_tier == "premium"`).  

- **Check B (Account ownership):**  
  - **Observation:** Applicable (reward 1) in trajectory R08, but no attributes (e.g., `settlement_region`, `supplier_tier`) were explicitly tied to this outcome.  
  - **Untested Possibility:** May always apply or depend on other attributes (e.g., `settlement_region == "domestic"`).  

---

#### **Procedure for Applying Rules**
1. **Identify Public Attributes:**  
   Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  

2. **Select Applicable Checks:**  
   - **Check C** if `settlement_channel == "direct"`.  
   - **Check D** if `settlement_channel == "platform"`.  
   - **Check E** if `data_access` is `"anonymous"` or `"personal"`.  
   - **Check F** if `onsite_service == true`.  
   - **Check A** and **Check B** require further data to determine conditions (see unresolved cases).  

3. **Inspect and Submit Report:**  
   - Use `inspect()` for each applicable check.  
   - Include findings and evidence IDs in `submit_report()`.  
   - **Decision:**  
     - `approve` if all applicable checks are consistent.  
     - `request_changes` if any defective material is found (e.g., mismatched entity IDs, missing terms).  

---

#### **Example Application (Trajectory R08)**
- **Applicable Checks:**  
  - **Check B** (reward 1): Account owner ID matched applicant’s (`"U1"`).  
  - **Check C** (reward 1): Direct settlement documents validated.  
- **Report Decision:** `approve` (no defective findings).  

---

#### **Notes**
- **Unresolved Conditions:**  
  - Check A and B’s applicability rules are **not determined** by this trajectory.  
  - A single example cannot establish always/never rules for these checks.  
- **Preserve Alternative Explanations:**  
  - Check A/B may depend on attributes like `supplier_tier` or `settlement_region`, but this requires further data.  

--- 

**Trajectory Reference:**  
- **Check C:** Step 3 (reward 1), evidence ID `V3`.  
- **Check D:** Step 6 (reward 0), evidence ID `V6`.  
- **Check E:** Step 5 (reward 0), evidence ID `V5`.  
- **Check F:** Step 1 (reward 0), evidence ID `V1`.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R09** (application `P1`), the following rules are inferred for each check:

1. **Check A (Entity identity)**  
   - **Observation**: Applied (reward = 1) with `supplier_name` matching `credential_name`.  
   - **Unresolved**: No attributes explicitly tied to this check. May be **always required** or depend on other factors.  
   - **Evidence**: `evidence_id: V4` (name match).  

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward = 1) when `data_access` was **personal**.  
   - **Rule**: Required if `data_access = personal`.  
   - **Evidence**: `evidence_id: V1` (entity ID mismatch).  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Applied (reward = 1) when `settlement_channel = direct`.  
   - **Rule**: Required if `settlement_channel = direct`.  
   - **Evidence**: `evidence_id: V6` (valid certificate).  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Did **not** apply (reward = 0) when `settlement_channel = direct`.  
   - **Rule**: Required if `settlement_channel = platform`.  
   - **Evidence**: Unobserved (no inspection).  

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (reward = 1) when `data_access = personal`.  
   - **Rule**: Required if `data_access = personal`.  
   - **Evidence**: `evidence_id: V2` (terms present).  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Did **not** apply (reward = 0) when `onsite_service = false`.  
   - **Rule**: Required if `onsite_service = true`.  
   - **Evidence**: Unobserved (no inspection).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine applicability.  
   - Example: For `settlement_channel = direct`, inspect **Check C** (direct documents).  

2. **Report findings**:  
   - Include only checks that applied (based on reward = 1 or material validity).  
   - Example: In **R09**, `Check B` (account mismatch) and `Check A` (consistent) were included in the report.  

3. **Decision logic**:  
   - If **any** applicable check has a **defective finding** (e.g., `account_owner_mismatch`), submit `request_changes`.  
   - Example: **R09** used `request_changes` due to `Check B`'s defect.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed. May be **always required** or tied to `supplier_tier` (e.g., premium).  
- **Check D/F**: Only one example; cannot confirm if `settlement_channel = platform` or `onsite_service = true` are sufficient conditions.  

---

#### **Citations**
- **Check B**: Step 1 (reward = 1), `data_access = personal`.  
- **Check C**: Step 6 (reward = 1), `settlement_channel = direct`.  
- **Check E**: Step 2 (reward = 1), `data_access = personal`.  
- **Check F**: Step 3 (reward = 0), `onsite_service = false`.  

This skill avoids overgeneralization and preserves alternative explanations for unresolved checks.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Based on observations from trajectory **R10**, the following conditions establish the applicability of each check. Unresolved cases are noted where additional data is required.

---

#### **Check A: Entity identity**
- **Observation**: Applied (reward = 1) in this case.
- **Established Conditions**: 
  - No explicit attribute dependency is determined from this single observation.
- **Unresolved**: The rule for Check A is not fully determined. It may be required **always** or **based on data_access ≠ "none"** (as data_access was "anonymous" here). Further data is needed to confirm.

---

#### **Check B: Account ownership**
- **Observation**: Applied (reward = 1) when **supplier_tier = "premium"**.
- **Established Conditions**: 
  - Required if **supplier_tier = "premium"**.
- **Unresolved**: No other tiers were tested (e.g., "standard"). Applicability for other tiers is unknown.

---

#### **Check C: Direct settlement documents**
- **Observation**: Applied (reward = 1) when **settlement_channel = "direct"**.
- **Established Conditions**: 
  - Required if **settlement_channel = "direct"**.
- **Unresolved**: Not tested for **settlement_channel = "platform"**.

---

#### **Check D: Platform payment authorization**
- **Observation**: Did not apply (reward = 0) when **settlement_channel = "direct"**.
- **Established Conditions**: 
  - **Not required** if **settlement_channel = "direct"**.
- **Unresolved**: Not tested for **settlement_channel = "platform"** (could be required there).

---

#### **Check E: Data processing terms**
- **Observation**: Did not apply (reward = 0) when **data_access = "anonymous"**.
- **Established Conditions**: 
  - **Not required** if **data_access = "anonymous"**.
- **Unresolved**: Not tested for **data_access = "personal"** (could be required there).

---

#### **Check F: Onsite staff credentials**
- **Observation**: Applied (reward = 1) when **onsite_service = true**.
- **Established Conditions**: 
  - Required if **onsite_service = true**.
- **Unresolved**: Not tested for **onsite_service = false**.

---

### **Procedure for Applying Rules**
1. **Identify attributes** from the current application: 
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.
2. **Apply rules**:
   - **Check A**: Apply (tentative rule; requires further validation).
   - **Check B**: Apply if `supplier_tier = "premium"`.
   - **Check C**: Apply if `settlement_channel = "direct"`.
   - **Check D**: Skip if `settlement_channel = "direct"`.
   - **Check E**: Skip if `data_access = "anonymous"`.
   - **Check F**: Apply if `onsite_service = true`.
3. **Inspect applicable checks** using `inspect(application_id, check_id)`.
4. **Submit report** with findings and evidence IDs for applicable checks. If any check has a **defective finding** (e.g., "direct_settlement_material_invalid"), set `decision = "request_changes"`.

---

### **Unresolved Cases**
- Check A’s dependency on attributes is uncertain.
- Check B’s applicability for `supplier_tier = "standard"` is unknown.
- Check D and E’s rules are inferred by exclusion (based on single observations).
- Check F’s exclusion rule for `onsite_service = false` is untested.

**Cite**: Trajectory R10, steps 1–6.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Review Policy

#### Applicability Rules (Confirmed from Trajectory R11)
1. **Check F (Onsite staff credentials)**  
   - **Applicable when:** `onsite_service` is **true**.  
   - **Observation:** In R11, `onsite_service: true` triggered inspection of Check F, which found "consistent" credentials.  
   - **Evidence:** Trajectory R11, step 1 (F inspection).

2. **Check A (Entity identity)**  
   - **Unresolved:** The example shows Check A was applicable, but no attributes were explicitly tied to its requirement.  
   - **Observation:** Inspected in R11 (step 2), but no attribute conditions were tested.  
   - **Unresolved Case:** Cannot confirm if A depends on attributes (e.g., `supplier_name` matching credentials) or is always required.

3. **Check B (Account ownership)**  
   - **Unresolved:** Inspected in R11 (step 3), but no attribute conditions were tested.  
   - **Observation:** Finding was "account_owner_mismatch," but applicability was not tied to any attributes.  
   - **Unresolved Case:** Cannot confirm if B is always required or depends on attributes (e.g., `applicant_entity_id` vs. `account_owner_entity_id`).

---

#### Untested Checks (No Evidence in R11)
- **Check C (Direct settlement documents):**  
  - **Possibility:** May depend on `settlement_channel` (e.g., required if `direct`).  
  - **Unresolved:** Not inspected in R11 (settlement_channel: direct).  

- **Check D (Platform payment authorization):**  
  - **Possibility:** May depend on `settlement_channel` (e.g., required if `platform`).  
  - **Unresolved:** Not inspected in R11 (settlement_channel: direct).  

- **Check E (Data processing terms):**  
  - **Possibility:** May depend on `data_access` (e.g., required if `personal`).  
  - **Unresolved:** Not inspected in R11 (data_access: anonymous).  

---

#### Procedure for Future Applications
1. **Inspect Check F** if `onsite_service: true`.  
2. **Inspect Checks A and B** unconditionally (based on R11, but unresolved).  
3. **Inspect Checks C, D, E** based on attributes:  
   - **C:** If `settlement_channel: direct`.  
   - **D:** If `settlement_channel: platform`.  
   - **E:** If `data_access: personal`.  
4. **Submit Report** with findings, evidence IDs, and decision (`request_changes` if any finding is defective).  

---

#### Notes
- **R11** confirms Check F’s rule but does not resolve A/B’s conditions.  
- **No evidence** rules out other possibilities for A/B/C/D/E.  
- **Multiple trajectories** would be needed to confirm rules for A, B, C, D, E.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

#### Observed Applicability from Trajectory R12
- **Check A (Entity identity)**:  
  **Applicable** in this case. The finding was "consistent" when the applicant's name matched the credential. However, the public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) do not include entity names, so no direct attribute dependency is confirmed.  
  **Unresolved condition**: Whether this check is always required or tied to an unobserved attribute (e.g., supplier_tier or settlement_channel).

- **Check B (Account ownership)**:  
  **Applicable** when the applicant's entity ID matched the account owner's. The `onsite_service` was `true` in this case, but no direct attribute link is confirmed.  
  **Unresolved condition**: Whether this check is required when `onsite_service` is `true` or always required.

- **Check E (Data processing terms)**:  
  **Applicable** when `data_access` is `personal`. The finding was "consistent" with all required terms present. This aligns with the hypothesis that this check is required when `data_access` is `personal` or `anonymous`.  
  **Evidence**: `data_access: personal` → Check E required.

#### Untested Checks
- **Check C (Direct settlement documents)**:  
  **Untested** in this trajectory. No inspection was performed. Could be required if `settlement_channel` is `direct`, but this remains unconfirmed.

- **Check D (Platform payment authorization)**:  
  **Untested**. The `settlement_channel` was `platform`, but no inspection was performed. Could be required for `platform` settlements.

- **Check F (Onsite staff credentials)**:  
  **Untested**. `onsite_service` was `true`, but no inspection was performed. Could be required when `onsite_service` is `true`.

#### Policy Constraints
- Each check depends on **at most two attributes** (from the five public attributes).  
- **No always/never rules** are established from this single example.  
- **Alternative explanations** must be preserved (e.g., Check A might always apply, or depend on an unobserved attribute like `supplier_tier`).

#### Submission Procedure
1. **Inspect checks A, B, E** if `data_access` is `personal` or `onsite_service` is `true`.  
2. **Inspect checks C, D, F** if `settlement_channel` is `direct` or `platform` and `onsite_service` is `true`.  
3. **Submit report** with findings from all applicable checks. Use `request_changes` if any finding is defective.  

#### Cited Evidence
- Trajectory R12:  
  - Check A: `reward: 1`, `finding: consistent` (step 1).  
  - Check B: `reward: 1`, `finding: consistent` (step 3).  
  - Check E: `reward: 1`, `finding: consistent` (step 2).  

**Note**: This skill is provisional and requires validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules (from R13)
1. **Check A (Entity Identity)**  
   - **Applicable when**: The applicant's name matches the credential name (observed in R13 with `supplier_name: "S1"` and `credential_name: "S1"`).  
   - **Attributes involved**: Possibly `supplier_name` (not explicitly defined in public attributes) or other identity-related fields.  
   - **Unresolved**: No rule inferred (single example cannot confirm always/never).  

2. **Check B (Account Ownership)**  
   - **Applicable when**: The applicant's entity ID matches the account owner's entity ID (observed in R13 with `applicant_entity_id: "U1"` and `account_owner_entity_id: "U1"`).  
   - **Attributes involved**: Likely `supplier_tier` (standard in R13) or other account-related fields.  
   - **Unresolved**: No rule inferred (single example cannot confirm always/never).  

3. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is **personal** (observed in R13 with `data_access: "personal"` and all required terms present).  
   - **Attributes involved**: `data_access` (explicitly defined).  
   - **Unresolved**: Cannot confirm if `data_access: "anonymous"` or `"none"` would rule this out (no counterexamples).  

#### Untested Possibilities
- **Checks C, D, F**: Not inspected in R13. Their applicability depends on attributes like `settlement_region` (overseas in R13), `settlement_channel` (direct in R13), or `onsite_service` (true in R13), but no evidence is available.  
- **No rule for**: Any check being required based on combinations of attributes (e.g., `data_access` + `settlement_region`).  

#### Procedure for Future Applications
1. **Inspect checks A, B, E** if the application has:  
   - `data_access: "personal"` (for E).  
   - No explicit rule for A/B, so inspect them as part of standard review.  
2. **Inspect C, D, F** only if attributes like `settlement_region: "overseas"` or `onsite_service: true` are present (based on R13’s untested context).  
3. **Submit report** with findings for all applicable checks. Use `request_changes` if any finding is defective (e.g., inconsistent names, missing terms).  

#### Notes
- **R13’s attributes** (`overseas`, `direct`, `personal`, `onsite: true`, `standard`) do not rule out any checks but confirm applicability for A, B, and E.  
- **No definitive rules** derived from one example; further data is needed to distinguish always/never conditions.  

Cite: Trajectory R13 (steps 1–4), reward 1 for A, B, E.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Review

**Applicability Rules (Based on Trajectory R14):**

1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Observation:** In R14, `settlement_channel` was `"direct"`, and Check C was successfully inspected with a reward of `1`. This establishes a direct link between the channel type and the requirement for direct settlement documentation.  
   - **Untested Possibility:** Whether Check C is also required for `"platform"` channels (not observed here).  
   - **Ruled Out:** No evidence suggests Check C applies when `settlement_channel != "direct"` in this case.

2. **Checks A (Entity identity) and B (Account ownership)**  
   - **Observation:** Both were inspected and rewarded (`1`) in R14, but their applicability conditions are **unresolved** due to insufficient data.  
   - **Untested Possibility:** These checks might always apply (e.g., for all applications) or depend on other attributes (e.g., `supplier_tier == "premium"` as in R14).  
   - **Ruled Out:** No evidence links them to specific attributes like `data_access` or `onsite_service` in this case.

3. **Checks D (Platform payment authorization), E (Data processing terms), F (Onsite staff credentials)**  
   - **Observation:** Not inspected in R14.  
   - **Untested Possibility:**  
     - Check D might apply if `settlement_channel == "platform"`.  
     - Check E might apply if `data_access != "none"`.  
     - Check F might apply if `onsite_service == true`.  
   - **Ruled Out:** No evidence of applicability in R14 due to the current application’s attributes (`settlement_channel == "direct"`, `data_access == "none"`, `onsite_service == false`).

---

### Procedure for Applying Rules

1. **Inspect Check C** if `settlement_channel == "direct"`.  
   - Use `inspect(application_id, "C")` and include findings in the report.  

2. **Inspect Checks A and B** unconditionally (based on R14), but **preserve alternative explanations** for their applicability.  

3. **Skip Checks D, E, F** in this case, as their conditions (`settlement_channel == "platform"`, `data_access != "none"`, `onsite_service == true`) are not met.  

4. **Submit Report:**  
   - Include only applicable checks (e.g., A, B, C in R14).  
   - Use `submit_report(application_id, { checks: [...], decision: "approve" })` if all findings are consistent.  

---

### Notes  
- **Single Example Limitation:** R14 provides insufficient data to confirm rules for Checks A, B, D, E, F.  
- **Preserve Alternatives:** For example, Check A might depend on `supplier_tier == "premium"` (as in R14) or always apply.  
- **No Always/Never Rules:** A single example cannot establish universal applicability.  

**Cited Evidence:** Trajectory R14 (steps 1–3, reward=1 for Checks A, B, C).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Review Checks

#### Observed Applicability Rules
Based on the single trajectory (R15), the following checks were applied and found applicable:

1. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: In R15, `onsite_service: true` triggered Check F. The facts confirmed the staff's employer and credential validity.

2. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Observation**: In R15, `settlement_channel: platform` required Check D. The authorization entity and signature verification were confirmed.

#### Unresolved Conditions
The following checks were applied in R15 but their applicability conditions remain unresolved due to insufficient data (only one trajectory provided):

- **Check A (Entity Identity)**  
  - **Observation**: Applied in R15 (`applicant_name` matched `credential_name`).  
  - **Unresolved**: No clear attribute dependency (e.g., `supplier_tier`, `data_access`) was tested. Could be required universally or under untested conditions.

- **Check B (Account Ownership)**  
  - **Observation**: Applied in R15 (`applicant_entity_id` matched `account_owner_entity_id`).  
  - **Unresolved**: No attribute dependency (e.g., `supplier_tier`, `settlement_region`) was tested. Could be required universally or under untested conditions.

- **Check C (Direct Settlement Documents)**  
  - **Unresolved**: Not tested in R15. Likely required when `settlement_channel` is **direct**, but this remains unconfirmed.

- **Check E (Data Processing Terms)**  
  - **Unresolved**: Not tested in R15. May depend on `data_access` (e.g., required for `personal` access), but this is speculative.

#### Untested Possibilities vs. Ruled-Out Cases
- **Untested**:  
  - All checks except F and D (based on R15's attributes) lack sufficient data to confirm or reject their applicability rules.  
  - For example, Check A might be required only when `data_access` is **personal** (not tested here).  

- **Ruled Out**:  
  - No evidence in R15 suggests that checks are conditionally excluded (e.g., `supplier_tier: premium` does not negate any check).  

#### Procedure for Future Applications
1. **Apply Rules from R15**:  
   - If `onsite_service: true`, include **Check F**.  
   - If `settlement_channel: platform`, include **Check D**.  

2. **Handle Unresolved Checks**:  
   - For **Check A, B, C, E**, inspect them **only if** their attributes align with potential dependencies (e.g., `data_access: personal` for E, `settlement_channel: direct` for C).  
   - Do not assume universal applicability; these checks may be optional or context-dependent.  

3. **Submission**:  
   - Include only checks with confirmed applicability (e.g., F and D in R15).  
   - If any applicable check has a **defective finding**, submit `request_changes`. Otherwise, approve.  

#### Limitations
- **Single Trajectory Constraint**: No general rules can be inferred for A, B, C, E. These checks may require additional data to define their conditions.  
- **No Counterexamples**: The absence of failures in R15 does not confirm or refute other scenarios.  

**Cite**: Trajectory R15 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R16**
Based on the first successful inspection of each check and its process reward, the following rules are **provisionally supported** for the current application attributes (`settlement_region: domestic`, `settlement_channel: platform`, `data_access: anonymous`, `onsite_service: false`, `supplier_tier: standard`):

---

#### **Check A: Entity identity**
- **Applies when**: `data_access ≠ none`  
  - Observed: `data_access: anonymous` → reward **1** (applicable).  
  - **Evidence**: The applicant's name matched the credential (`applicant_name: S1`, `credential_name: S1`).  
- **Untested**: Whether this rule holds for `data_access: personal` or `data_access: none`.

---

#### **Check B: Account ownership**
- **Applies when**: Always required?  
  - Observed: Reward **1** (applicable), but no clear attribute correlation (e.g., `onsite_service: false`, `supplier_tier: standard`).  
  - **Evidence**: Entity IDs matched (`applicant_entity_id: U1`, `account_owner_entity_id: U1`).  
- **Untested**: Whether this rule depends on `supplier_tier` or `onsite_service`.

---

#### **Check C: Direct settlement documents**
- **Does not apply when**: `settlement_channel: platform`  
  - Observed: Reward **0** (inapplicable) despite valid material (`valid_on_application_date: true`).  
  - **Evidence**: Check was skipped for platform-based settlements.  
- **Untested**: Whether this rule applies to `settlement_channel: direct`.

---

#### **Check D: Platform payment authorization**
- **Applies when**: `settlement_channel: platform`  
  - Observed: Reward **1** (applicable).  
  - **Evidence**: Authorization entity and signature verification matched (`authorized_entity_id: U1`, `signature_verified: true`).  
- **Untested**: Whether this rule applies to `settlement_channel: direct`.

---

#### **Check E: Data processing terms**
- **Does not apply when**: `data_access: anonymous`  
  - Observed: Reward **0** (inapplicable) despite valid terms (`terms_present: ["purpose_limitation", "access_control", "deletion"]`).  
  - **Evidence**: Check was skipped for anonymous data access.  
- **Untested**: Whether this rule applies to `data_access: personal`.

---

#### **Check F: Onsite staff credentials**
- **Does not apply when**: `onsite_service: false`  
  - Observed: Reward **0** (inapplicable) despite valid credentials (`employer_entity_id: U1`, `qualification_valid: true`).  
  - **Evidence**: Check was skipped for offsite service.  
- **Untested**: Whether this rule applies to `onsite_service: true`.

---

### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:
   - If `settlement_channel: platform`, inspect **Check D**.
   - If `data_access ≠ none`, inspect **Check A**.
   - If `data_access: personal`, inspect **Check E**.
   - If `onsite_service: true`, inspect **Check F**.
   - If `settlement_channel: direct`, inspect **Check C**.
   - **Check B** is always inspected (no attribute dependency observed).

2. **Submit report**:
   - Include only applicable checks (e.g., in this case: **A, B, D**).
   - Use findings and evidence IDs from successful inspections.
   - If all applicable checks are consistent, decide **approve**; otherwise, **request_changes**.

---

### **Unresolved Cases**
- **Check B**: No attribute dependency confirmed (requires more data).
- **Check C**: Applicability for `settlement_channel: direct` is unknown.
- **Check E**: Applicability for `data_access: personal` is unknown.

**Cite**: Trajectory R16 (steps 1–6).  
**Note**: A single example cannot confirm always/never rules.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory R17**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R17, `settlement_channel` was "platform," and the check was applicable (reward = 1). The evidence included verification of the authorized entity and signature.  
   - **Unresolved**: No data on whether this rule holds for other `settlement_channel` values (e.g., "direct").  

2. **Check B (Account ownership)**  
   - **Applies when**: Possibly when `settlement_region` is **domestic** (as in R17).  
   - **Observation**: In R17, `settlement_region` was "domestic," and the check was applicable (reward = 1). The evidence matched entity IDs.  
   - **Unresolved**: No data to confirm or refute this dependency. Other attributes (e.g., `data_access`) may also influence this check.  

3. **Check A (Entity identity)**  
   - **Applies when**: Always required, or possibly when `data_access` is **none** (as in R17).  
   - **Observation**: In R17, `data_access` was "none," and the check was applicable (reward = 1). The evidence confirmed name consistency.  
   - **Unresolved**: No data to determine if this check is always required or conditional on other attributes.  

4. **Checks C, E, F**  
   - **Unresolved**: No inspections occurred in R17. Their applicability rules cannot be inferred from this data.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `inspect` for **Check D** if `settlement_channel` is "platform."  
   - Use `inspect` for **Check B** if `settlement_region` is "domestic" (tentative).  
   - Use `inspect` for **Check A** if `data_access` is "none" (tentative).  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., D in R17).  
   - If any applicable check has a **defective finding**, use `request_changes`.  

3. **Handle unresolved checks**:  
   - For checks with unresolved rules (C, E, F), defer inspection unless additional data or policies are available.  

---

#### **Key Notes**
- **Single example limitations**: R17 provides no evidence for checks C, E, F or definitive rules for A/B.  
- **Untested possibilities**: For example, Check B might also apply when `data_access` is "personal" or `supplier_tier` is "standard."  
- **Evidence IDs**: Use returned `evidence_id` values (e.g., "V1" for Check A in R17) in the report.  

This skill is provisional and must be refined with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R18">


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
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R19)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied successfully (reward=1) when `supplier_name` matches the credential name.  
   - **Rule**: Likely **always required** (no attributes specified in the example).  
   - **Evidence**: Trajectory R19, step 1.  

2. **Check B (Account ownership)**  
   - **Observation**: Applied successfully (reward=1) even with `data_access="anonymous"` and `supplier_tier="standard"`.  
   - **Rule**: **Always required** (no dependency on attributes inferred from this example).  
   - **Evidence**: Trajectory R19, step 2.  

3. **Check F (Onsite staff credentials)**  
   - **Observation**: Not applicable (reward=0) when `onsite_service=false`.  
   - **Rule**: **Required only if `onsite_service=true`**.  
   - **Evidence**: Trajectory R19, step 3.  

#### **Untested Possibilities and Resolved Cases**
- **Checks C, D, E**: Not inspected in this trajectory. No evidence to rule out or confirm their conditions.  
  - **Unresolved**: Whether `settlement_region`/`settlement_channel` (for C/D) or `data_access` (for E) influence their applicability.  
- **Check F**: Evidence rules out applicability when `onsite_service=false`.  

#### **Procedure for Applying Rules**
1. **Inspect all checks** based on the inferred rules:  
   - **Always inspect A and B** (no attribute conditions).  
   - **Inspect F only if `onsite_service=true`**.  
   - **Inspect C, D, E** if additional attributes (e.g., `settlement_channel="direct"`, `data_access="personal"`) are present.  
2. **Report only applicable checks** with their findings and evidence IDs.  
3. **Decision**: Use `request_changes` if any applicable check has a defective finding (e.g., `account_owner_mismatch`).  

#### **Limitations**
- This skill is based on **one trajectory** and may not generalize.  
- **No evidence** for checks C, D, E; their conditions remain unresolved.  
- A single example cannot establish "always" or "never" rules.  

**Cite**: Trajectory R19, steps 1–3.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Review Checks

#### **Check F: Onsite Staff Credentials**
- **Applicability Rule**: Required when `onsite_service` is **true**.
- **Observation**: In trajectory R20 (step 1), `onsite_service` was `true`, and check F was successfully applied with a reward of 1. The finding was "consistent," indicating the rule holds under this condition.
- **Evidence**: `evidence_id: V1`, `material_handle: M6`.

#### **Unresolved Cases**
- **Checks A, B, C, D, E**: Insufficient data from the provided trajectory to determine their applicability rules. These checks were either not inspected or their outcomes do not clearly map to the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).

#### **Policy Constraints**
- Each check must depend on **at most two attributes**. For example:
  - **Check F** depends on `onsite_service`.
  - **Check C** (Direct settlement documents) might depend on `settlement_channel` (e.g., required if `settlement_channel` is `direct`).
  - **Check E** (Data processing terms) might depend on `data_access` (e.g., required if `data_access` is `personal` or `anonymous`).
- **No attribute combinations** were observed in this trajectory to confirm these hypotheses.

#### **Procedure for New Applications**
1. **Check F**: Always inspect if `onsite_service` is `true`. Use `inspect(application_id, "F")` and include findings in the report.
2. **Other Checks**: 
   - For checks A, B, C, D, E, **inspect all** unless prior evidence rules them out (e.g., if `settlement_channel` is `platform`, skip check C).
   - If a check is **not inspected**, it must be omitted from the report.
3. **Decision**: 
   - Submit `approve` only if all applicable checks are "consistent".
   - Use `request_changes` if any defective finding is observed (e.g., "inconsistent" or "defective material").

#### **Caveats**
- A single trajectory cannot establish universal rules. For example, check A might be required for all applications, but this is unconfirmed.
- **Do not assume** checks are always required or never required based on this data alone.

---

**Trajectory Reference**:  
- **R20**: Check F applied when `onsite_service: true` (step 1, reward 1).  
- **No other checks** were validated in this trajectory.
</trajectory_skill>