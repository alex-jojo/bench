<trajectory_skill id="R01">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**  
Based on the observed trajectory **R01** (application `P1`), the following rules are inferred for each check:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: Reward `1` in R01 (application has `settlement_channel: direct`).  
   - **Observation**: Direct settlement requires verification of document validity and issuer records.  

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: Reward `0` in R01 (application has `settlement_channel: direct`).  
   - **Observation**: Platform-specific checks are irrelevant for direct settlements.  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Evidence**: Reward `1` in R01 (application has `data_access: personal`).  
   - **Observation**: Personal data access mandates purpose limitations, access controls, and deletion terms.  

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: Reward `1` in R01 (application has `onsite_service: true`).  
   - **Observation**: Onsite service requires staff employer verification and credential validity.  

#### **Unresolved Conditions**  
- **Check A (Entity identity)** and **Check B (Account ownership)**:  
  - **Observation**: Both were inspected in R01 with reward `1`, but their applicability is not tied to any of the five public attributes (e.g., `supplier_tier`, `settlement_region`).  
  - **Unresolved**: No attribute conditions are evident from this trajectory. Further data is required to determine their dependency.  

#### **Procedure for Application**  
1. **Evaluate attributes** of the current application:  
   - `settlement_channel`, `data_access`, `onsite_service`.  
2. **Apply checks** based on the above rules:  
   - **Check C**: If `settlement_channel == "direct"`.  
   - **Check D**: If `settlement_channel == "platform"`.  
   - **Check E**: If `data_access == "personal"`.  
   - **Check F**: If `onsite_service == true`.  
3. **Handle unresolved checks (A/B)**:  
   - Inspect them if required by organizational policy, but no attribute-based rule is currently known.  

#### **Report Submission**  
- Include only checks with confirmed applicability (C, D, E, F) and their findings.  
- If any applicable check has a **defective finding**, submit `request_changes`.  
- For unresolved checks (A/B), defer to organizational policy or additional data.  

#### **Caveats**  
- A single trajectory cannot confirm universal rules.  
- **Check A/B**: No attribute-based rule is inferred; further inspection is needed.  
- **Check D**: Reward `0` in R01 confirms it is not required for `settlement_channel: direct`.  

**Trajectory Reference**: R01 (steps 1–6, submit_report step 7).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Applicable if**: `settlement_channel` is **direct**.  
   - **Ruled out**: When `settlement_channel` is **platform** (as in trajectory R02, reward=0).  

2. **Check D (Platform payment authorization)**  
   - **Applicable if**: `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory R02 (reward=1) with `settlement_channel` = "platform".  

3. **Check E (Data processing terms)**  
   - **Applicable if**: `data_access` is **anonymous** or **personal**.  
   - **Ruled out**: When `data_access` is **none** (as in trajectory R02, reward=0).  

4. **Check F (Onsite staff credentials)**  
   - **Applicable if**: `onsite_service` is **true**.  
   - **Evidence**: Trajectory R02 (reward=1) with `onsite_service` = "true".  

---

#### **Unresolved Applicability**
- **Check A (Entity identity)**:  
  - **Observation**: Applicable in trajectory R02 (reward=1), but no attribute correlation is evident.  
  - **Untested possibilities**: May depend on `supplier_tier` (premium in R02), `onsite_service`, or other attributes.  

- **Check B (Account ownership)**:  
  - **Observation**: Applicable in trajectory R02 (reward=1), but no attribute correlation is evident.  
  - **Untested possibilities**: May depend on `supplier_tier` (premium in R02) or other attributes.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use **Check C** only if `settlement_channel` = "direct".  
   - Use **Check D** only if `settlement_channel` = "platform".  
   - Use **Check E** only if `data_access` ≠ "none".  
   - Use **Check F** only if `onsite_service` = "true".  
   - **Check A and B**: Inspect unconditionally (no attribute-based rule derived from this data).  

2. **Submit report**:  
   - Include all checks with `finding` and `evidence_id` from successful inspections.  
   - Use `decision` = "approve" if all applicable checks are "consistent"; otherwise, "request_changes".  

---

#### **Unresolved Cases**
- **Check A and B**: No attribute-based rule can be inferred from trajectory R02 alone. Further data is required to determine their dependencies.  
- **Check C and E**: Ruled out for specific attribute values (e.g., `settlement_channel` = "platform", `data_access` = "none"), but other combinations remain untested.  

**Cite**: Trajectory R02 (steps 1–6), reward values, and attributes (`settlement_channel`, `data_access`, `onsite_service`).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Review Checks

#### **Check Applicability Rules (Based on Trajectory R03)**

1. **Check C: Direct settlement documents**  
   - **Applicable when**: `settlement_channel` is **direct**.  
   - **Observation**: In R03, `settlement_channel` was **platform**, so the check was **inapplicable** (reward 0).  
   - **Unresolved**: No evidence for other conditions (e.g., `settlement_region` or `supplier_tier`).

2. **Check B: Account ownership**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Observation**: In R03, `settlement_channel` was **platform**, and the check was **applicable** (reward 1).  
   - **Unresolved**: No evidence for other conditions (e.g., `data_access` or `onsite_service`).

3. **Check A: Entity identity**  
   - **Applicable when**: `data_access` is **anonymous** or **personal**.  
   - **Observation**: In R03, `data_access` was **anonymous**, and the check was **applicable** (reward 1).  
   - **Unresolved**: No evidence for `data_access = none` or other attributes.

4. **Checks D, E, F**  
   - **No observations** in this trajectory.  
   - **Unresolved**: Conditions for these checks remain unknown.

---

#### **Procedure for Applying Rules**
- **Step 1**: Use the application’s public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine applicable checks.  
- **Step 2**: For each check:  
  - **Check C**: Inspect only if `settlement_channel` is **direct**.  
  - **Check B**: Inspect only if `settlement_channel` is **platform**.  
  - **Check A**: Inspect if `data_access` is **anonymous** or **personal**.  
  - **Other checks (D, E, F)**: No conditions inferred from this trajectory.  
- **Step 3**: Submit a report with findings for all applicable checks.  
  - Use `submit_report` with `decision = approve` if all findings are **consistent**.  
  - Use `decision = request_changes` if any finding is **defective** (e.g., `inconsistent` or `missing`).  

---

#### **Citations**
- **Trajectory R03**:  
  - Check C: `reward = 0` when `settlement_channel = platform`.  
  - Check B: `reward = 1` when `settlement_channel = platform`.  
  - Check A: `reward = 1` when `data_access = anonymous`.  

---

#### **Unresolved Cases**
- No evidence for conditions involving `supplier_tier`, `onsite_service`, or checks D, E, F.  
- Cannot confirm if checks A/B/C depend on combinations of attributes (e.g., `data_access + supplier_tier`).  
- A single example cannot establish "always" or "never" rules.  

**Note**: This skill is provisional and must be refined with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R04**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R04, `settlement_channel` was `direct`, and the check passed with reward `1`.  
   - **Evidence**: Trajectory R04, step 1.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R04, `onsite_service` was `true`, and the check passed with reward `1`.  
   - **Evidence**: Trajectory R04, step 3.  

3. **Check A (Entity identity)**  
   - **Unresolved**: No clear dependency on the five attributes. The check passed in R04, but `supplier_name` (not an attribute) matched the credential. The policy requires checks to depend on attributes, but this case does not clarify the condition.  
   - **Preserved Alternative**: May be required for all applications, or tied to `supplier_tier` (e.g., premium).  

4. **Checks B, D, E**  
   - **Unresolved**: No observations in R04. No evidence to infer dependencies.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `inspect` for **Check C** if `settlement_channel` is `direct`.  
   - Use `inspect` for **Check F** if `onsite_service` is `true`.  
   - For other checks (A, B, D, E), no rules are confirmed; skip unless further data is available.  

2. **Submit report**:  
   - Include only checks with confirmed applicability (C, F in R04).  
   - Use findings and evidence IDs from successful inspections.  
   - Decide `approve` if all applicable checks are consistent.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed. Requires additional data.  
- **Checks B, D, E**: No observations in this trajectory.  

**Citation**: Trajectory R04, steps 1–4.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Review in PR01_multi_v1

#### **Applicability Rules from Observed Trajectory R05**
1. **Check A (Entity identity)**  
   - **Observations**: Applicable (reward=1) in this case.  
   - **Attributes**: No direct attribute link identified.  
   - **Unresolved**: Cannot confirm if always required or conditional on attributes (e.g., `supplier_tier`). Requires further testing.  

2. **Check B (Account ownership)**  
   - **Observations**: Applicable (reward=1) when `data_access = personal`.  
   - **Rule**: Required if `data_access = personal`.  
   - **Evidence**: Trajectory R05 (step 1, reward=1).  

3. **Check C (Direct settlement documents)**  
   - **Observations**: Not inspected in this trajectory.  
   - **Hypothesis**: Likely required if `settlement_channel = direct`.  
   - **Unresolved**: No evidence to confirm or rule out.  

4. **Check D (Platform payment authorization)**  
   - **Observations**: Not inspected in this trajectory.  
   - **Hypothesis**: Likely required if `settlement_channel = platform`.  
   - **Unresolved**: No evidence to confirm or rule out.  

5. **Check E (Data processing terms)**  
   - **Observations**: Applicable (reward=1) when `data_access = personal`.  
   - **Rule**: Required if `data_access = personal`.  
   - **Evidence**: Trajectory R05 (step 3, reward=1).  

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Not inspected in this trajectory.  
   - **Hypothesis**: Likely required if `onsite_service = true`.  
   - **Unresolved**: No evidence to confirm or rule out.  

---

#### **Procedure for Applying Rules**
1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Check Applicability**:  
   - **Always required**: None confirmed.  
   - **Conditional**:  
     - **Check B & E**: Required if `data_access = personal`.  
     - **Check C**: Likely required if `settlement_channel = direct`.  
     - **Check D**: Likely required if `settlement_channel = platform`.  
     - **Check F**: Likely required if `onsite_service = true`.  
     - **Check A**: Unresolved; inspect if no attribute rule is clear.  
3. **Inspect and Submit**:  
   - Use `inspect` for applicable checks.  
   - Include findings and evidence IDs in the report.  
   - Submit with `submit_report`, using `request_changes` if any finding is defective.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed.  
- **Check C, D, F**: Hypotheses based on attribute patterns but lack direct evidence.  
- **Check A & B/E**: No rule excludes other attributes (e.g., `supplier_tier`).  

**Note**: A single trajectory cannot establish universal rules. Further testing is required to validate hypotheses for untested checks.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules**  
From the observed trajectory **R06**, the following checks were applied and rewarded (reward=1), establishing their dependency on specific attributes:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R06, `settlement_channel` was `"direct"`, and the check passed with evidence `V2`.  
   - **Conclusion**: This check is **required** for applications with direct settlement channels.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R06, `data_access` was `"personal"`, and the check passed with evidence `V3`.  
   - **Conclusion**: This check is **required** when the supplier has access to personal data.  

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R06, `onsite_service` was `false`, and this check was **not inspected** (no step recorded).  
   - **Conclusion**: This check is **not required** when `onsite_service` is false.  

---

#### **Unresolved Conditions**  
The following checks were applied in R06 but lack sufficient evidence to infer their dependency rules:  

1. **Check A (Entity identity)**  
   - **Observed**: Passed (reward=1) in R06.  
   - **Unresolved**: No attribute link is evident (e.g., `supplier_name` is not a public attribute). Could be **always required** or depend on an unobserved attribute.  

2. **Check B (Account ownership)**  
   - **Observed**: Passed (reward=1) in R06.  
   - **Unresolved**: No attribute link is evident (e.g., `applicant_entity_id` is not a public attribute). Could depend on `supplier_tier` (premium in R06) or another unobserved condition.  

3. **Check D (Platform payment authorization)**  
   - **Observed**: Not inspected in R06 (no step recorded).  
   - **Unresolved**: Could depend on `settlement_channel == "platform"` (contrary to R06’s `"direct"`), but no evidence exists to confirm.  

---

#### **Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled out**:  
  - Check F is **not required** when `onsite_service == false` (confirmed by absence in R06).  
  - Check C is **not required** for `settlement_channel == "platform"` (untested but inferred from its application in R06).  

- **Untested possibilities**:  
  - Whether Check A/B applies to non-premium tiers or non-personal data access.  
  - Whether Check D applies to `settlement_channel == "platform"`.  

---

#### **Procedure for Future Applications**  
1. **Inspect checks based on attributes**:  
   - Always inspect **C** if `settlement_channel == "direct"`.  
   - Always inspect **E** if `data_access == "personal"`.  
   - Always inspect **F** if `onsite_service == true`.  

2. **For unresolved checks (A, B, D)**:  
   - Inspect them **only if** new evidence (e.g., attribute values) suggests relevance (e.g., `supplier_tier == "premium"` for B).  

3. **Submit report**:  
   - Include findings for all applicable checks.  
   - Use `approve` if all findings are consistent; `request_changes` if any defective findings are detected.  

---

#### **Caveats**  
- A single trajectory (R06) cannot confirm **always/never** rules for A, B, or D.  
- Repeated inspections or alternative attributes may reveal additional dependencies.  
- Always verify material validity separately from applicability.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Application Review (Instance R07)

#### **Applicability Rules (Confirmed)**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` is **true**  
   - **Observation:** In this episode, `onsite_service` was **false**, and the first inspection of Check F returned **reward 0**, indicating the check does **not** apply. This aligns with the rule that onsite service requirements trigger this check.  
   - **Evidence:** Trajectory R07, step 2 (reward 0 for Check F).

2. **Check A (Entity Identity)**  
   - **Observation:** Check A was applicable (reward 1) in this case. However, the attributes (`settlement_region: domestic`, `supplier_tier: standard`) do not uniquely determine its applicability. Further data is needed to confirm if this check is **always required** or depends on other attributes (e.g., `data_access`).  
   - **Unresolved:** No definitive rule inferred yet.

3. **Check B (Account Ownership)**  
   - **Observation:** Check B was applicable (reward 1). The attributes (`settlement_channel: direct`, `supplier_tier: standard`) do not clearly link to its applicability. Further data is required to determine if this check depends on `settlement_channel` or another attribute.  
   - **Unresolved:** No definitive rule inferred yet.

---

#### **Untested Possibilities vs. Ruled-Out Cases**
- **Ruled Out:**  
  - Check F **does not apply** when `onsite_service` is **false** (confirmed by reward 0 in R07).  
- **Untested:**  
  - Whether Check A/B apply under different attribute combinations (e.g., `data_access: personal`, `supplier_tier: premium`).  
  - Whether checks C/D/E depend on `settlement_channel` (direct/platform) or `data_access` (none/anonymous/personal).  

---

#### **Procedure for Future Applications**
1. **Check F:** Inspect only if `onsite_service` is **true**.  
2. **Check A/B:** Always inspect (tentative), but validate with additional data.  
3. **Other Checks (C/D/E):** Inspect based on attributes:  
   - **Check C:** If `settlement_channel` is **direct**.  
   - **Check D:** If `settlement_channel` is **platform**.  
   - **Check E:** If `data_access` is **anonymous** or **personal**.  

---

#### **Submission Rules**
- Include **only applicable checks** in the report.  
- Use findings and evidence IDs from successful inspections.  
- If any applicable check has a **defective finding**, submit `request_changes`.  

**Note:** This skill is provisional. Resolve unresolved conditions with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R08)**

1. **Check A: Entity identity**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R08, `onsite_service` was `true`, and Check A was applicable (reward 1).  
   - **Unresolved**: No evidence for other conditions (e.g., `onsite_service = false`).  

2. **Check B: Account ownership**  
   - **Unresolved**: No conditions inferred.  
   - **Observation**: Applicable in R08, but attributes (`settlement_region = overseas`, `data_access = anonymous`, `supplier_tier = standard`) do not uniquely determine its applicability.  

3. **Check C: Direct settlement documents**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R08, `settlement_channel` was `direct`, and Check C was applicable (reward 1).  
   - **Unresolved**: No evidence for other conditions (e.g., `settlement_channel = platform`).  

4. **Check D: Platform payment authorization**  
   - **Unresolved**: Not inspected in R08.  
   - **No evidence** for conditions (e.g., `settlement_channel = platform`).  

5. **Check E: Data processing terms**  
   - **Unresolved**: Not inspected in R08.  
   - **No evidence** for conditions (e.g., `data_access = personal`).  

6. **Check F: Onsite staff credentials**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R08, `onsite_service` was `true`, and Check F was applicable (reward 1).  
   - **Unresolved**: No evidence for other conditions (e.g., `onsite_service = false`).  

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attributes**:  
   - If `onsite_service` is **true**, inspect **A** and **F**.  
   - If `settlement_channel` is **direct**, inspect **C**.  

2. **Handle unresolved checks**:  
   - For **B, D, E**, no conditions are known. These may require further data or default inspection if policy allows.  

3. **Report submission**:  
   - Include only checks with confirmed applicability (e.g., A, C, F in R08).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

---

#### **Notes**  
- **R08** confirms rules for A, C, and F but does not rule out other conditions.  
- **B, D, E** require additional data to determine applicability.  
- Avoid assuming always/never rules from single examples.  

**Cited Trajectory**: R08 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Based on the trajectory **R09** (application **P1**), the following rules are inferred for each check. These are provisional and must be validated with additional data.

---

#### **Check A: Entity identity**
- **Applicable if**: Always required (reward `1` observed, but no attributes explicitly tied to this check in the example).
- **Observation**: The check was performed, and the finding was "consistent" (applicant name matched credential name). No attributes directly linked to this check in the example.
- **Unresolved**: Whether this check is always required or depends on attributes (e.g., `supplier_tier`). **Untested**.

---

#### **Check B: Account ownership**
- **Applicable if**: Always required (reward `1` observed, but no attributes explicitly tied to this check in the example).
- **Observation**: The check was performed, and the finding was "account_owner_mismatch" (applicant ID `U1` vs. owner ID `U2`). No attributes directly linked to this check in the example.
- **Unresolved**: Whether this check is always required or depends on attributes (e.g., `supplier_tier`). **Untested**.

---

#### **Check C: Direct settlement documents**
- **Applicable if**: `settlement_channel == "direct"`.
- **Observation**: In this case, `settlement_channel == "platform"`, so the check was **not applicable** (reward `0`). The evidence (`M3`) showed valid documents, but the check was skipped due to inapplicability.
- **Confirmed**: This check is **ruled out** when `settlement_channel` is not "direct".

---

#### **Check D: Platform payment authorization**
- **Applicable if**: `settlement_channel == "platform"`.
- **Observation**: In this case, `settlement_channel == "platform"`, and the check was **applicable** (reward `1`). The evidence (`M4`) showed a valid authorization.
- **Confirmed**: This check is **required** when `settlement_channel` is "platform".

---

#### **Check E: Data processing terms**
- **Applicable if**: `data_access != "none"` (i.e., "anonymous" or "personal").
- **Observation**: In this case, `data_access == "personal"`, and the check was **applicable** (reward `1`). The evidence (`M5`) showed all required terms were present.
- **Confirmed**: This check is **required** when `data_access` is not "none".

---

#### **Check F: Onsite staff credentials**
- **Applicable if**: `onsite_service == true`.
- **Observation**: In this case, `onsite_service == true`, and the check was **applicable** (reward `1`). The evidence (`M6`) showed valid credentials.
- **Confirmed**: This check is **required** when `onsite_service` is "true".

---

### **Procedure for Applying Rules**
1. **Identify attributes** from the application profile: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.
2. **Apply rules**:
   - **Check A and B**: Always perform (provisional, untested).
   - **Check C**: Skip if `settlement_channel == "platform"` (ruled out in this case).
   - **Check D**: Perform if `settlement_channel == "platform"`.
   - **Check E**: Perform if `data_access` is "anonymous" or "personal".
   - **Check F**: Perform if `onsite_service == true`.
3. **Collect findings and evidence IDs** from successful inspections.
4. **Submit report**:
   - Include all applicable checks with findings and evidence IDs.
   - Use `request_changes` if any finding is defective (e.g., Check B in this case).
   - Use `approve` only if all applicable checks are "consistent".

---

### **Unresolved Cases**
- **Check A and B**: No attributes explicitly tied to their applicability in this example. Need more data to confirm if they are always required or depend on other factors (e.g., `supplier_tier`).
- **Check C**: Only ruled out in this case (platform channel). Must be tested in applications with `settlement_channel == "direct"` to confirm applicability.

---

### **Example Report for R09**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V4"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```

This report includes all applicable checks (A, B, D, E, F) and excludes Check C due to inapplicability. The decision is `request_changes` because Check B failed.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Review Checks

#### **Check A: Entity Identity**  
- **Observed Condition**: Applicable in this case (reward 1).  
- **Rule**: No clear dependency on attributes (name is not an application attribute).  
- **Unresolved**: Cannot confirm if always required due to single example.  

#### **Check B: Account Ownership**  
- **Observed Condition**: Required when `account_owner_entity_id == applicant_entity_id` (reward 1).  
- **Rule**: Applicable if the applicant's entity ID matches the account owner's.  
- **Evidence**: Trajectory R10, step 2 (reward 1).  

#### **Check C: Direct Settlement Documents**  
- **Observed Condition**: Not applicable here (reward 0).  
- **Rule**: **Ruled out** for `settlement_channel == direct`.  
- **Untested**: May apply if `settlement_channel == platform`.  

#### **Check D: Platform Payment Authorization**  
- **Observed Condition**: Not applicable here (reward 0).  
- **Rule**: **Ruled out** for `settlement_channel == direct`.  
- **Untested**: May apply if `settlement_channel == platform`.  

#### **Check E: Data Processing Terms**  
- **Observed Condition**: Not applicable here (reward 0).  
- **Rule**: **Ruled out** for `data_access == anonymous`.  
- **Untested**: May apply if `data_access == personal`.  

#### **Check F: Onsite Staff Credentials**  
- **Observed Condition**: Required when `onsite_service == true` (reward 1).  
- **Rule**: Applicable if onsite service is required.  
- **Evidence**: Trajectory R10, step 3 (reward 1).  

---

### **Procedure**  
1. **Identify Attributes**: Extract `settlement_channel`, `data_access`, `onsite_service`, `account_owner_entity_id`, and `applicant_entity_id` from the application.  
2. **Apply Rules**:  
   - **Check B**: Inspect if `account_owner_entity_id == applicant_entity_id`.  
   - **Check C**: Skip if `settlement_channel == direct`.  
   - **Check D**: Skip if `settlement_channel == direct`.  
   - **Check E**: Skip if `data_access == anonymous`.  
   - **Check F**: Inspect if `onsite_service == true`.  
   - **Check A**: Always inspect (provisional, based on single example).  
3. **Submit Report**: Include findings for applicable checks. Use `request_changes` if any finding is defective.  

---

### **Unresolved Cases**  
- **Check A**: Requires further data to confirm if always required.  
- **Check C/D/E**: No evidence to confirm applicability for `platform`, `personal`, or other attribute combinations.  

**Cited Trajectory**: R10 (steps 1–6, reward 0/1).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Review

#### **Applicability Rules**  
Each check applies based on the following conditions derived from the observed trajectory and public attributes:

1. **Check A (Entity identity):**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In trajectory R11, `supplier_tier` was premium, and the check was performed. The mismatch in names (`S1` vs `S2`) resulted in a defective finding.  
   - **Unresolved:** No evidence yet for `supplier_tier` = standard.  

2. **Check B (Account ownership):**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** In R11, `data_access` was personal, and the check was performed with a consistent result.  
   - **Unresolved:** No data on `data_access` = anonymous or none.  

3. **Check C (Direct settlement documents):**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** Not tested in R11 (channel was platform).  
   - **Unresolved:** No evidence yet for `settlement_channel` = direct.  

4. **Check D (Platform payment authorization):**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** Not tested in R11 (channel was platform).  
   - **Unresolved:** No evidence yet for this condition.  

5. **Check E (Data processing terms):**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** In R11, `data_access` was personal, and the check was performed with consistent terms.  
   - **Unresolved:** No data on `data_access` = anonymous or none.  

6. **Check F (Onsite staff credentials):**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** Not tested in R11 (onsite_service was false).  
   - **Unresolved:** No evidence yet for `onsite_service` = true.  

---

#### **Procedure for Applying Rules**  
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** using the rules above.  
   - Example: If `data_access` = personal, perform **B** and **E**.  
   - If `supplier_tier` = premium, perform **A**.  

3. **Inspect each selected check** using `inspect(application_id, check_id)`.  
   - Record `finding` and `evidence_id` from the tool response.  

4. **Submit report** with:  
   - All applicable checks (even if defective).  
   - `decision`:  
     - `approve` if all findings are consistent.  
     - `request_changes` if any finding is defective (e.g., `subject_identity_mismatch`, `terms_missing`).  

---

#### **Key Notes**  
- **Unresolved conditions:** Rules for `data_access` ≠ personal, `settlement_channel` = direct, `onsite_service` = true, and `supplier_tier` = standard are untested.  
- **Material defects** (e.g., mismatched names) may still earn a reward if inspected correctly.  
- **Do not assume** rules beyond the observed conditions; preserve alternative explanations.  

**Citations:**  
- Trajectory R11 (steps 1–4): Confirmed applicability of A (premium tier), B, and E (personal data access).  
- No other trajectories provided for broader validation.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

#### Applicability Rules Derived from Trajectory R12 (Application P1)

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R12, `settlement_channel` was `"direct"`, and the check was required (reward=1). This aligns with the check's focus on direct payment documentation.  
   - **Evidence**: Step 4, reward=1 for check C.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R12, `data_access` was `"personal"`, and the check was required (reward=1). This matches the requirement for strict terms when handling personal data.  
   - **Evidence**: Step 2, reward=1 for check E.

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R12, `onsite_service` was `true`, and the check was required (reward=1). This reflects the need to verify credentials for onsite staff.  
   - **Evidence**: Step 1, reward=1 for check F.

4. **Check A (Entity identity)**  
   - **Unresolved condition**: No clear attribute dependency identified.  
   - **Observation**: The check was required (reward=1) in R12, but no public attribute directly links to this check.  
   - **Note**: Requires further data to determine if it is always required or tied to attributes like `supplier_tier` or `settlement_region`.

5. **Check B (Account ownership)**  
   - **Unresolved condition**: No clear attribute dependency identified.  
   - **Observation**: The check was required (reward=1) in R12, but no public attribute directly links to this check.  
   - **Note**: Requires further data to determine if it is always required or tied to attributes like `supplier_tier` or `data_access`.

6. **Check D (Platform payment authorization)**  
   - **Unresolved condition**: Not inspected in R12.  
   - **Observation**: In R12, `settlement_channel` was `"direct"`, and the check was not performed.  
   - **Hypothesis**: May apply when `settlement_channel == "platform"`, but this remains untested.  
   - **Note**: Requires further data to confirm.

---

#### Procedure for Applying Rules and Submitting the Report

1. **Inspect checks based on public attributes**:  
   - For each check, determine if its conditions are met using the application's attributes.  
   - Example:  
     - If `settlement_channel == "direct"`, inspect Check C.  
     - If `data_access == "personal"`, inspect Check E.  
     - If `onsite_service == true`, inspect Check F.  

2. **Handle unresolved checks**:  
   - For checks with unresolved conditions (A, B, D), inspect them if there is no clear rule to exclude them.  
   - Example: In R12, Check A was inspected despite no attribute link.  

3. **Submit report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., Check F in R12 had `onsite_qualification_invalid`).  
   - Example: In R12, the report included checks A, B, C, E, F with `request_changes` due to Check F's defect.

---

#### Key Notes  
- **Unresolved cases**: A, B, and D require additional data to establish their conditions.  
- **Single example limitation**: R12 provides no basis for universal rules (e.g., Check A may be required for all applications, but this cannot be confirmed).  
- **Evidence preservation**: Use exact evidence IDs (e.g., `V1`, `V2`) from inspections in the report.  

This skill is provisional and must be refined with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R13)**

1. **Check F (Onsite Staff Credentials)**  
   - **Observation**: Inspected with reward `0` (inapplicable).  
   - **Attribute Condition**: `onsite_service = false` (supplier does not provide onsite services).  
   - **Conclusion**: Check F is **not required** when `onsite_service` is `false`.  
   - **Unresolved**: No evidence yet for cases where `onsite_service = true`.

2. **Check B (Account Ownership)**  
   - **Observation**: Inspected with reward `1` (applicable).  
   - **Attribute Condition**: `supplier_tier = premium`.  
   - **Conclusion**: Check B may be **required** for premium-tier suppliers.  
   - **Unresolved**: No data on standard-tier suppliers or other attributes (e.g., `data_access`).

3. **Check A (Entity Identity)**  
   - **Observation**: Inspected with reward `1` (applicable).  
   - **Attribute Condition**: `data_access = anonymous`.  
   - **Conclusion**: Check A may be **required** when `data_access` is `anonymous`.  
   - **Unresolved**: No data on `data_access = personal` or `none`.

4. **Checks C, D, E**  
   - **Observation**: Not inspected in this trajectory.  
   - **Conclusion**: No evidence to determine applicability rules.  
   - **Unresolved**: Requires further inspection across different attribute combinations.

---

#### **Procedure for Applying Rules**

1. **Inspect Attributes**:  
   - Use the application’s public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Apply Applicability Rules**:  
   - **Check F**: Skip if `onsite_service = false`.  
   - **Check B**: Include if `supplier_tier = premium`.  
   - **Check A**: Include if `data_access = anonymous`.  
   - **Checks C, D, E**: Inspect based on other attributes (e.g., `settlement_channel = platform` for Check D?).

3. **Submit Report**:  
   - Include only checks with confirmed applicability (via reward `1` or inferred rules).  
   - Use findings and evidence IDs from successful inspections.  
   - Decision: `approve` if all applicable checks are `consistent`; `request_changes` if any finding is defective.

---

#### **Unresolved Cases**  
- **Check B**: No data on `supplier_tier = standard`.  
- **Check A**: No data on `data_access = personal` or `none`.  
- **Checks C, D, E**: No observations to infer rules.  

**Cite**: Trajectory R13 (steps 1–4).  
**Note**: This skill is provisional and requires validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

#### **Observed Conditions and Applicability Rules**
From trajectory **R14** (application `P1`), the following observations establish initial conditions for check applicability:

1. **Check A (Entity identity)**  
   - **Applicable** (reward = 1).  
   - **Observation**: The applicant's name matched the credential name (`"S1"`).  
   - **Unresolved**: The rule for Check A is unclear. The public attributes (e.g., `supplier_tier: premium`) may correlate, but this single example does not confirm a dependency. Alternative explanations exist (e.g., always required).

2. **Check F (Onsite staff credentials)**  
   - **Applicable** (reward = 1).  
   - **Observation**: `onsite_service: true` and staff credentials were valid.  
   - **Inferred Rule**: Likely required when `onsite_service: true`.  
   - **Untested Possibility**: Could also depend on `supplier_tier` or `data_access`.

3. **Check D (Platform payment authorization)**  
   - **Inapplicable** (reward = 0).  
   - **Observation**: `settlement_channel: direct` (not platform).  
   - **Inferred Rule**: Likely not required when `settlement_channel: direct`.  
   - **Untested Possibility**: May be required if `settlement_channel: platform` or `data_access: personal`.

---

#### **Key Deductions**
- **Confirmed Dependencies**:  
  - **Check F** applies when `onsite_service: true`.  
  - **Check D** does **not** apply when `settlement_channel: direct`.

- **Unresolved Cases**:  
  - **Check A** and **Check E** (data processing terms) lack sufficient data to define rules.  
  - **Check C** (direct settlement documents) and **Check B** (account ownership) were not inspected in this trajectory.

---

#### **Procedure for Future Applications**
1. **Inspect checks based on public attributes**:  
   - If `onsite_service: true`, inspect **Check F**.  
   - If `settlement_channel: platform`, inspect **Check D**.  
   - For other checks (A, B, C, E), use additional evidence or repeat inspections to confirm rules.  

2. **Report only applicable checks**:  
   - Use findings and evidence IDs from successful inspections.  
   - Submit `approve` if all applicable checks are consistent; `request_changes` if any defect is found.  

3. **Preserve alternatives**:  
   - Do not assume rules based on single examples.  
   - Document unresolved dependencies (e.g., Check A’s condition) for further testing.  

---

#### **Citations**
- **Trajectory R14**:  
  - Check A: `reward = 1` (step 1), `finding: consistent`.  
  - Check F: `reward = 1` (step 2), `finding: consistent`.  
  - Check D: `reward = 0` (step 3), `finding: consistent` (but inapplicable).  

This skill is provisional and requires validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R15)**

1. **Check D: Platform payment authorization**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Evidence**: In trajectory R15, `settlement_channel` was "platform" and the check was applicable (reward=1).  
   - **Unresolved**: No other checks for this rule (e.g., `settlement_channel` = "direct") are observed.  

2. **Check B: Account ownership**  
   - **Observation**: Applicable in R15 (reward=1).  
   - **Unresolved**: No attributes directly correlate to this check (e.g., `account_owner_entity_id` is not a public attribute). No evidence links this check to any of the five public attributes.  

3. **Check A: Entity identity**  
   - **Observation**: Applicable in R15 (reward=1).  
   - **Unresolved**: No attributes directly correlate to this check (e.g., `applicant_name` vs. `credential_name` is not a public attribute). No evidence links this check to any of the five public attributes.  

---

#### **Unobserved Checks (No Evidence in R15)**

- **Check C: Direct settlement documents**  
  - **Unresolved**: No inspection or reward recorded. Cannot determine conditions.  

- **Check E: Data processing terms**  
  - **Unresolved**: No inspection or reward recorded. Cannot determine conditions.  

- **Check F: Onsite staff credentials**  
  - **Unresolved**: No inspection or reward recorded. Cannot determine conditions.  

---

#### **Policy Constraints**  
- Each check depends on **at most two public attributes** (e.g., `settlement_region`, `data_access`, etc.).  
- **No definitive rules** can be derived from a single trajectory.  
- **Check D** is the only observed rule with a clear attribute link (`settlement_channel` = "platform").  

---

#### **Procedure for Future Applications**  
1. **Inspect Check D** if `settlement_channel` is "platform".  
2. **Inspect Checks A and B** if no attributes clearly disqualify them (no evidence yet).  
3. **Inspect all other checks (C, E, F)** unless ruled out by future data.  
4. **Submit report** with findings for applicable checks. Use `request_changes` if any finding is defective.  

**Note**: This skill is provisional and requires additional trajectories to confirm or refine rules for checks A, B, C, E, and F.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R16**
1. **Check A (Entity Identity)**  
   - **Observation**: Applied and rewarded `1` in this case.  
   - **Conditions**: No direct attributes tied to this check in this example.  
   - **Unresolved**: Requires further data to determine if it depends on attributes like `supplier_tier` or `settlement_region`.  

2. **Check B (Account Ownership)**  
   - **Observation**: Applied and rewarded `1` (finding: `account_owner_mismatch`).  
   - **Conditions**: Likely always required, as no attributes in this example (e.g., `data_access`, `supplier_tier`) directly influenced its applicability.  
   - **Unresolved**: No evidence of conditional applicability; requires confirmation across other trajectories.  

3. **Check C (Direct Settlement Documents)**  
   - **Observation**: Not inspected in this episode.  
   - **Unresolved**: No evidence of conditions or applicability.  

4. **Check D (Platform Payment Authorization)**  
   - **Observation**: Applied and rewarded `1`.  
   - **Conditions**: Likely required when `settlement_channel` is `platform` (as in this case).  
   - **Evidence**: Trajectory R16: `settlement_channel: platform` → Check D applied.  

5. **Check E (Data Processing Terms)**  
   - **Observation**: Not inspected in this episode.  
   - **Unresolved**: No evidence of conditions or applicability.  

6. **Check F (Onsite Staff Credentials)**  
   - **Observation**: Applied but rewarded `0` (finding: `consistent`).  
   - **Conditions**: Likely required only when `onsite_service` is `true`.  
   - **Evidence**: Trajectory R16: `onsite_service: false` → Check F applied but ruled inapplicable.  

---

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes**:  
   - **Check D**: Always inspect if `settlement_channel` is `platform`.  
   - **Check F**: Skip if `onsite_service` is `false`.  
   - **Check B**: Always inspect (no attribute dependency observed).  

2. **Report Only Applicable Checks**:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `request_changes` if any applicable check has a defective finding (e.g., `account_owner_mismatch`).  

3. **Preserve Alternatives**:  
   - **Check A**: Re-evaluate if tied to `supplier_tier` or other attributes in future cases.  
   - **Check C/E**: Inspect in new applications to determine conditions.  

---

#### **Key Constraints**
- **No attribute-based rules** are confirmed for **Check A**, **B**, **C**, or **E** without further data.  
- **Check D** and **F** show clear ties to `settlement_channel` and `onsite_service`, respectively.  
- **Zero rewards** (e.g., Check F) indicate inapplicability for the current application but do not rule out conditional requirements.  

**Cite**: Trajectory R16, steps 1–5.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Observed Conditions)**
Based on the trajectory **R17**, the following checks were **successfully inspected** and their findings correlate with specific attributes:

---

**Check E: Data processing terms**  
- **Applies when**: `data_access` is **personal**  
- **Observation**: In this case, `data_access` was **personal**, and the check was required to verify purpose limitations, access controls, and deletion terms.  
- **Evidence**: `evidence_id: V2` confirmed all terms were present, resulting in a **consistent** finding.  

---

**Check F: Onsite staff credentials**  
- **Applies when**: `onsite_service` is **true**  
- **Observation**: `onsite_service` was **true**, requiring verification of staff qualifications.  
- **Evidence**: `evidence_id: V3` revealed an **invalid qualification**, leading to a finding of `onsite_qualification_invalid`.  

---

#### **Unobserved Checks (Unresolved Conditions)**  
The following checks were **not inspected** in this trajectory. Their applicability rules remain **unresolved** due to insufficient evidence:  

- **Check A (Entity identity)**: Performed in this case, but no attribute dependency is evident. Could be always required or tied to `data_access` or `supplier_tier`.  
- **Check B (Account ownership)**: Performed, but no clear attribute dependency (e.g., `supplier_tier` or `settlement_region`).  
- **Check C (Direct settlement documents)**: Not inspected despite `settlement_channel` being **direct**. May depend on `settlement_region` (e.g., **overseas**) or other attributes.  
- **Check D (Platform payment authorization)**: Not inspected despite `settlement_channel` being **direct**. Likely depends on `settlement_channel` being **platform** (not applicable here).  

---

#### **Procedure for Applying Rules**  
1. **Inspect Check E** if `data_access` is **personal**.  
2. **Inspect Check F** if `onsite_service` is **true**.  
3. **Inspect Check A and B** if required by organizational policy (no attribute dependency observed).  
4. **Inspect Check C** if `settlement_channel` is **platform** or `settlement_region` is **overseas** (unconfirmed).  
5. **Inspect Check D** if `settlement_channel` is **platform** (not applicable here).  

---

#### **Report Submission**  
Include only checks with confirmed applicability (e.g., **E** and **F** in this case). If any applicable check has a **defective finding** (e.g., `onsite_qualification_invalid`), submit `request_changes`.  

**Example from R17**:  
- Checks **A, B, E, F** were included in the report.  
- Decision: `request_changes` due to **F**'s defective finding.  

---

#### **Limitations**  
- **No definitive rules** for Checks A, B, C, D due to **single-trajectory data**.  
- **Unconfirmed** whether Check C applies to `settlement_channel: direct` (not inspected here).  
- **No evidence** of attribute dependencies for Checks A and B.  

**Cite**: Trajectory R17, steps 1–5.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**  
Each check applies based on the following attributes:  
- **settlement_region** (domestic/overseas)  
- **settlement_channel** (direct/platform)  
- **data_access** (none/anonymous/personal)  
- **onsite_service** (true/false)  
- **supplier_tier** (standard/premium)  

---

#### **Check-Specific Conditions**  
1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (`onsite_service: true`).  
   - **Rule**: Likely applicable when `onsite_service: true` (staff credentials required).  
   - **Unresolved**: No explicit attribute link confirmed; further data needed.  

2. **Check B (Account ownership)**  
   - **Observation**: Applied (`reward: 1`) despite `supplier_tier: standard`.  
   - **Rule**: **Unresolved**. No clear attribute dependency identified.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Inapplicable (`reward: 0`) when `settlement_channel: platform`.  
   - **Rule**: Applies only when `settlement_channel: direct`.  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (`reward: 1`) when `settlement_channel: platform`.  
   - **Rule**: Applies when `settlement_channel: platform`.  

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (`reward: 1`) when `data_access: personal`.  
   - **Rule**: Applies when `data_access: personal` or `anonymous`.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (`reward: 1`) when `onsite_service: true`.  
   - **Rule**: Applies when `onsite_service: true`.  

---

#### **Procedure**  
1. **Inspect Checks**:  
   - For **Check C**: Only if `settlement_channel: direct`.  
   - For **Check D**: Only if `settlement_channel: platform`.  
   - For **Check E**: Only if `data_access: personal` or `anonymous`.  
   - For **Check F**: Only if `onsite_service: true`.  
   - For **Check A**: Tentatively inspect if `onsite_service: true`.  
   - For **Check B**: No rule confirmed; inspect if no other constraints apply.  

2. **Report**:  
   - Include findings for all applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch`).  
   - Use `approve` only if all applicable checks are consistent.  

---

#### **Unresolved Cases**  
- **Check B**: No attribute dependency confirmed.  
- **Check A**: Tentative rule (`onsite_service: true`) requires validation with additional data.  

#### **Citations**  
- Trajectory **R18** (Steps 1–7):  
  - Check C: `settlement_channel: platform` → inapplicable.  
  - Check D: `settlement_channel: platform` → applicable.  
  - Check E: `data_access: personal` → applicable.  
  - Check F: `onsite_service: true` → applicable.  

--- 

**Note**: This skill is provisional and must be refined with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R19)**

1. **Check D: Platform Payment Authorization**  
   - **Required when**: `settlement_channel == "platform"`  
   - **Observation**: In trajectory R19, `settlement_channel` was `"platform"`, and the check was applicable (reward 1).  
   - **Evidence**: `inspect(D)` returned a valid finding (`"consistent"`) with evidence `V2`.  
   - **Unresolved**: No other conditions tested. This rule is inferred from one example but may require further validation.

2. **Check B: Account Ownership**  
   - **Required when**: `data_access != "none"`  
   - **Observation**: In trajectory R19, `data_access` was `"anonymous"`, and the check was applicable (reward 1).  
   - **Evidence**: `inspect(B)` returned `"consistent"` with evidence `V1`.  
   - **Unresolved**: No data on `data_access == "none"` to confirm exclusion.

3. **Check A: Entity Identity**  
   - **Required when**: Always? (No attribute correlation observed)  
   - **Observation**: Applied in R19 regardless of `onsite_service` (which was `false`).  
   - **Evidence**: `inspect(A)` returned `"subject_identity_mismatch"` with evidence `V3`.  
   - **Unresolved**: Cannot confirm if this check is universally required or conditional.

4. **Check C: Direct Settlement Documents**  
   - **Untested**: Not inspected in R19.  
   - **Possibility**: May depend on `settlement_region == "domestic"` or `settlement_channel == "direct"`.  
   - **Unresolved**: No evidence to confirm or rule out conditions.

5. **Check E: Data Processing Terms**  
   - **Untested**: Not inspected in R19.  
   - **Possibility**: May depend on `data_access == "personal"` or `data_access == "anonymous"`.  
   - **Unresolved**: No evidence to confirm or rule out conditions.

6. **Check F: Onsite Staff Credentials**  
   - **Untested**: Not inspected in R19.  
   - **Possibility**: May depend on `onsite_service == true`.  
   - **Unresolved**: No evidence to confirm or rule out conditions.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:
   - If `settlement_channel == "platform"`, inspect **D**.
   - If `data_access != "none"`, inspect **B**.
   - Always inspect **A** (tentative rule, requires validation).
2. **Submit report**:
   - Include findings for applicable checks (e.g., `A`, `B`, `D` in R19).
   - Use `request_changes` if any finding is defective (e.g., `A` in R19 had `"subject_identity_mismatch"`).
3. **Reserve calls** for untested checks (e.g., `C`, `E`, `F`) if budget permits.

---

#### **Unresolved Cases**
- **Check A**: Cannot confirm if universally required or conditional on attributes.
- **Checks C, E, F**: No evidence to determine applicability rules.
- **Check B**: No data on `data_access == "none"` to confirm exclusion.

> **Citation**: Trajectory R19 (steps 1–4). Observations confirm checks **B** and **D** are applicable under specific conditions, while others remain untested.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Review Checks

#### **Established Applicability Rules**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory **R20**, `onsite_service` was `true`, and the check was applicable (reward = 1). The finding was `onsite_qualification_invalid`, indicating the check is required for onsite services.  
   - **Evidence**: Step 3 (inspect F) returned reward 1 for this application.

2. **Check A (Entity Identity)**  
   - **Unresolved**: No clear attribute dependency. The check was applicable (reward = 1) in this case, but the public attributes (`supplier_name` is not a public attribute) do not directly explain this.  
   - **Observation**: Step 2 (inspect A) returned reward 1.  
   - **Unresolved Condition**: Cannot confirm if this check is always required or depends on other attributes (e.g., `supplier_tier`).

3. **Check B (Account Ownership)**  
   - **Unresolved**: No clear attribute dependency. The check was applicable (reward = 1) in this case, but the public attributes do not directly explain this.  
   - **Observation**: Step 1 (inspect B) returned reward 1.  
   - **Unresolved Condition**: Cannot confirm if this check is always required or depends on other attributes (e.g., `supplier_tier`).

---

#### **Untested Possibilities**
- **Checks C, D, E**: Not inspected in this trajectory.  
  - **Check C (Direct Settlement Documents)**: May depend on `settlement_channel` (e.g., required if `direct`).  
  - **Check D (Platform Payment Authorization)**: May depend on `settlement_channel` (e.g., required if `platform`).  
  - **Check E (Data Processing Terms)**: May depend on `data_access` (e.g., required if `personal`).  
  - **Observation**: These checks remain untested and their applicability is unknown based on this data.

---

#### **Rules Ruled Out**
- **No checks are ruled out** by this trajectory. All checks (A–F) were either inspected (A, B, F) or untested (C, D, E). No evidence contradicts the possibility of any check being required under other conditions.

---

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service` is **true**.  
   - Use `inspect(application_id, "F")`.  
   - Include in the report if applicable.  

2. **Inspect Checks A and B** if required by the policy (no attribute dependency identified here).  
   - Use `inspect(application_id, "A")` and `inspect(application_id, "B")`.  

3. **Inspect Checks C, D, E** only if their attributes (`settlement_channel`, `data_access`) suggest applicability.  
   - Example:  
     - If `settlement_channel` is `direct`, inspect C.  
     - If `settlement_channel` is `platform`, inspect D.  
     - If `data_access` is `personal`, inspect E.  

4. **Submit Report**:  
   - Include only checks with applicable findings (reward = 1 or defective material).  
   - Use `submit_report(application_id, report)` with findings and evidence IDs from successful inspections.  
   - Decision: `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid`).  

---

#### **Unresolved Cases**
- **Check A and B**: No attribute dependency identified. Need more data to confirm if they are always required or depend on `supplier_tier` or other attributes.  
- **Checks C, D, E**: No evidence of applicability in this trajectory. Their conditions remain untested.  

---

#### **Citations**
- Trajectory **R20**, steps 1–4: Observations for checks A, B, F.  
- Reward = 1 for first valid inspection of checks A, B, F.  
- No evidence of inapplicability for checks A, B, C, D, E.
</trajectory_skill>