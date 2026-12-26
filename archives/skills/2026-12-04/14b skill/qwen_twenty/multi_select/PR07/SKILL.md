<trajectory_skill id="R01">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R01)**  
Each check applies based on the following conditions derived from the observed attributes and inspection outcomes:

1. **Check A (Entity identity)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: In R01, `supplier_tier: premium` and Check A was inspected. No other attributes (e.g., `data_access`, `settlement_region`) directly correlate to this check.  
   - **Unresolved**: Requires additional data to confirm if this rule holds universally.

2. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: In R01, `supplier_tier: premium` and Check B was inspected. No other attributes (e.g., `onsite_service`) are linked to this check.  
   - **Unresolved**: Needs more examples to validate dependency on `supplier_tier`.

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R01, `settlement_channel: direct` and Check C was inspected. This aligns with the check’s focus on direct payment documentation.  
   - **Confirmed**: Strongly supported by the evidence.

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R01, `settlement_channel: direct` and Check D was **not** inspected. This implies the check is conditional on `settlement_channel`.  
   - **Unresolved**: No direct evidence from this trajectory; inferred from the absence of inspection when `settlement_channel: direct`.

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R01, `data_access: personal` and Check E was inspected. This matches the check’s focus on data access terms.  
   - **Confirmed**: Directly supported by the evidence.

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R01, `onsite_service: false` and Check F was **not** inspected. This implies the check is conditional on `onsite_service`.  
   - **Unresolved**: No direct evidence from this trajectory; inferred from the absence of inspection when `onsite_service: false`.

---

#### **Procedure for Applying Rules**  
1. **Identify attributes** from the application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Map checks to attributes**:  
   - Use the above rules to determine which checks are required.  
   - Example: If `data_access: personal`, inspect **Check E**.  
3. **Inspect checks**: Use `inspect(application_id, check_id)` for each required check.  
4. **Submit report**: Include all applicable checks with their findings and evidence IDs.  
   - **Decision**: `approve` if all findings are `consistent`; `request_changes` if any finding is `defective`.  

---

#### **Unresolved Cases**  
- **Check A and B**: Dependency on `supplier_tier: premium` is provisional. Requires additional data to confirm or refute.  
- **Check D and F**: Rules inferred from absence of inspection in R01. Need further validation in other trajectories.  

---

#### **Citations**  
- **Trajectory R01**:  
  - Steps 1–4: Inspections for Checks A, B, C, E with rewards of `1` (indicating applicability).  
  - Step 5: Report submitted with `decision: approve`.  
- **Attributes**: `settlement_channel: direct`, `data_access: personal`, `onsite_service: false`, `supplier_tier: premium`.  

This skill is **provisional** and should be refined with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R02)**

1. **Check C: Direct settlement documents**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R02, the application had `settlement_channel: direct`, and the first inspection of Check C was rewarded with **1** (indicating applicability).  
   - **Untested Possibility**: Whether Check C applies when `settlement_channel == "platform"` (not observed here).  
   - **Ruled Out**: Check C does **not** apply when `settlement_channel != "direct"` (e.g., `platform`).  

2. **Check D: Platform payment authorization**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R02, the application had `settlement_channel: direct`, and the first inspection of Check D was rewarded with **0** (indicating inapplicability).  
   - **Untested Possibility**: Whether Check D applies when `settlement_channel == "platform"` (not observed here).  
   - **Ruled Out**: Check D does **not** apply when `settlement_channel != "platform"` (e.g., `direct`).  

3. **Check E: Data processing terms**  
   - **Applies when**: `data_access == "anonymous" || data_access == "personal"`  
   - **Observation**: In R02, the application had `data_access: "none"`, and the first inspection of Check E was rewarded with **0** (inapplicable).  
   - **Untested Possibility**: Whether Check E applies when `data_access == "anonymous"` or `"personal"` (not observed here).  
   - **Ruled Out**: Check E does **not** apply when `data_access == "none"`.  

4. **Check F: Onsite staff credentials**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R02, the application had `onsite_service: false`, and the first inspection of Check F was rewarded with **0** (inapplicable).  
   - **Untested Possibility**: Whether Check F applies when `onsite_service == true` (not observed here).  
   - **Ruled Out**: Check F does **not** apply when `onsite_service == false`.  

5. **Check A: Entity identity**  
   - **Observation**: In R02, the first inspection of Check A was rewarded with **1** (applicable), but no attributes directly correlate with its applicability (e.g., `supplier_tier`, `settlement_region`).  
   - **Unresolved Condition**: Cannot determine dependency on attributes; may be **always required** or depend on unobserved factors (e.g., `data_access`).  

6. **Check B: Account ownership**  
   - **Observation**: In R02, the first inspection of Check B was rewarded with **1** (applicable), but no attributes clearly link to its applicability.  
   - **Unresolved Condition**: Cannot determine dependency on attributes; may be **always required** or depend on unobserved factors (e.g., `supplier_tier`).  

---

### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:  
   - For **Check C**, inspect if `settlement_channel == "direct"`.  
   - For **Check D**, inspect if `settlement_channel == "platform"`.  
   - For **Check E**, inspect if `data_access != "none"`.  
   - For **Check F**, inspect if `onsite_service == true`.  
   - For **Checks A and B**, inspect unconditionally (no attribute dependency observed).  

2. **Submit Report**:  
   - Include only checks with **reward == 1** (applicable).  
   - If any applicable check has a **defective finding**, submit `request_changes`.  
   - Otherwise, submit `approve`.  

---

### **Unresolved Cases**
- **Checks A and B**: No attribute dependency could be inferred from this trajectory. Further data is needed to determine if they are always required or depend on other attributes.  
- **Check C/D**: Only one example of `settlement_channel` was observed; more data is needed to confirm their conditions.  
- **Check E**: Only one example of `data_access == "none"` was observed; more data is needed to confirm conditions for `anonymous` or `personal`.  

---

### **Citations**
- **Trajectory R02**:  
  - Check C: Step 2, reward 1.  
  - Check D: Step 3, reward 0.  
  - Check E: Step 6, reward 0.  
  - Check F: Step 1, reward 0.  
  - Checks A/B: Steps 4/5, rewards 1/1.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Each check is required based on the following conditions derived from the trajectory **R03**:

1. **Check A (Entity identity)**  
   - **Applicable:** Always required (no attributes identified in this example).  
   - **Observation:** Inspected and rewarded `1` in **R03-step-2**.  
   - **Unresolved:** No attribute dependency was tested; further data needed to confirm if it is always required.

2. **Check B (Account ownership)**  
   - **Applicable:** When `settlement_channel` is **direct**.  
   - **Observation:** Inspected and rewarded `1` in **R03-step-1** (application had `settlement_channel: direct`).  
   - **Evidence:** No counterexamples observed in this trajectory.

3. **Check C (Direct settlement documents)**  
   - **Applicable:** When `settlement_region` is **domestic** *and* `settlement_channel` is **direct**.  
   - **Observation:** Inspected and rewarded `1` in **R03-step-6** (application had `domestic` and `direct`).  
   - **Finding:** Material was invalid (`valid_on_application_date: false`), but the check was still required.

4. **Check D (Platform payment authorization)**  
   - **Applicable:** When `settlement_channel` is **platform**.  
   - **Observation:** Inspected and rewarded `0` in **R03-step-5** (application had `direct`).  
   - **Evidence:** Not required for direct settlements; untested for platform.

5. **Check E (Data processing terms)**  
   - **Applicable:** When `data_access` is **personal** or **anonymous** (not **none**).  
   - **Observation:** Inspected and rewarded `1` in **R03-step-3** (application had `personal`).  
   - **Unresolved:** No data for `data_access: none`; assume required for non-`none` values.

6. **Check F (Onsite staff credentials)**  
   - **Applicable:** When `onsite_service` is **true**.  
   - **Observation:** Inspected and rewarded `0` in **R03-step-4** (application had `false`).  
   - **Evidence:** Not required for offsite services; untested for `true`.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Select checks** based on the above rules:  
   - **Always include Check A** (unresolved but required in this example).  
   - **Check B** if `settlement_channel: direct`.  
   - **Check C** if `settlement_region: domestic` and `settlement_channel: direct`.  
   - **Check D** if `settlement_channel: platform`.  
   - **Check E** if `data_access: personal` or `anonymous`.  
   - **Check F** if `onsite_service: true`.

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., `direct_settlement_material_invalid`).  
   - Use `approve` if all applicable checks are consistent.

---

#### **Unresolved Cases**
- **Check A:** No attribute dependency identified; further data needed to confirm if it is always required.  
- **Check E:** No data for `data_access: none`; assume required for non-`none` values but untested.  
- **Check D and F:** Only one trajectory provided; untested for `platform` and `onsite_service: true`.

---

#### **Example Report (Based on R03)**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "C", "finding": "direct_settlement_material_invalid", "evidence_id": "V6"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```

**Note:** Only checks applicable to the application’s attributes are included.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on R04 Trajectory)**

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R04, `settlement_channel` was "platform", and the check was applicable (reward 1). The check verified platform-specific authorization details (authorized entity and signature).  
   - **Unresolved**: No evidence for other conditions (e.g., `settlement_channel == "direct"`).

2. **Check B (Account ownership)**  
   - **Applies when**: Possibly tied to `settlement_region` (observed as "domestic" in R04).  
   - **Observation**: Check B was applicable in R04, but no explicit attribute link is confirmed. The check compared entity IDs, which are not public attributes.  
   - **Unresolved**: Cannot confirm dependency on attributes due to limited data.

3. **Check A (Entity identity)**  
   - **Applies when**: Always required?  
   - **Observation**: Check A was applicable in R04, but `data_access` was "none" (no personal data access). No attribute dependency is evident.  
   - **Unresolved**: Cannot rule out always-required status or dependency on other attributes.

4. **Check E (Data processing terms)**  
   - **Does not apply when**: `data_access == "none"`  
   - **Observation**: Not inspected in R04, but `data_access` was "none". If required, it would depend on `data_access` being "personal" or "anonymous".  
   - **Unresolved**: No direct evidence for applicability in other conditions.

5. **Check F (Onsite staff credentials)**  
   - **Does not apply when**: `onsite_service == false`  
   - **Observation**: Not inspected in R04, but `onsite_service` was false. If required, it would depend on `onsite_service == true`.  
   - **Unresolved**: No evidence for other conditions.

---

#### **Procedure for Applying Rules**
1. **Inspect checks** based on public attributes:
   - **Check D**: Always inspect if `settlement_channel == "platform"`.
   - **Check B**: Inspect if `settlement_region == "domestic"` (tentative).
   - **Check A**: Inspect unconditionally (tentative).
   - **Check E**: Skip if `data_access == "none"`.
   - **Check F**: Skip if `onsite_service == false`.

2. **Submit report** with:
   - Only applicable checks (based on above rules).
   - Findings and evidence IDs from successful inspections.
   - **Decision**: `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.

---

#### **Limitations**
- **Single-episode data**: R04 provides no evidence for rules beyond `settlement_channel == "platform"` (Check D) and tentative links for other checks.
- **Unresolved dependencies**: Rules for Checks A, B, E, and F require additional data to confirm or refute.
- **No evidence for "always" or "never" rules**: Only conditional applicability inferred where attributes align with observed checks.

**Cite**: R04 trajectory (steps 1–4) for Check D applicability and tentative links for other checks.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Review Policy

#### **Observed Applicability Rules**
1. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is **"platform"**.  
   - **Evidence**: In trajectory **R05**, the check was inspected and rewarded **1** (applicable) when `settlement_channel` was **"platform"**.  
   - **Untested Possibility**: Whether the check also applies for `settlement_channel` = **"direct"** (no data).  

2. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **"anonymous"** or **"personal"** (not **"none"**).  
   - **Evidence**: In trajectory **R05**, the check was inspected and rewarded **1** (applicable) when `data_access` was **"anonymous"**.  
   - **Untested Possibility**: Whether `data_access` = **"none"** excludes this check (no data).  

---

#### **Unobserved Checks**  
- **Checks A, B, C, F**:  
  - **No evidence** from trajectory **R05** about their applicability.  
  - **Untested Possibility**: These checks may depend on attributes like `supplier_tier`, `onsite_service`, or other combinations (but no data to confirm).  

---

#### **Policy Constraints**  
- Each check is a **Boolean function of at most two public attributes** (from: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
- **No always/never rules** are established from this single example.  

---

#### **Procedure for Future Applications**  
1. **Inspect checks D and E** if their conditions are met:  
   - **D**: If `settlement_channel` = **"platform"**, inspect `D`.  
   - **E**: If `data_access` ≠ **"none"**, inspect `E`.  
2. **For other checks (A, B, C, F)**:  
   - **No actionable rule** from this data; defer to further examples or policy clarification.  
3. **Submit report** with findings for applicable checks. If any finding is **defective** (e.g., `B` in R05), set decision to **"request_changes"**.  

---

#### **Unresolved Cases**  
- **Check B** (Account Ownership): No public attribute maps to entity ID mismatches.  
- **Check A** (Entity Identity): No public attribute directly ties to name verification.  
- **Checks C and F**: No inspection data in this trajectory.  

> **Cite**: Trajectory **R05** (steps 1–5) provides evidence for checks D and E; others remain unobserved.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**
From trajectory **R06**, the following check applicability is established:

- **Check C (Direct settlement documents)** applies **if** `settlement_channel` is **direct**.  
  - **Evidence**: In R06, `settlement_channel` was "direct", and the first inspection of check C returned `reward: 1` (indicating applicability). The facts included valid direct settlement documentation (`certificate_number`, `issuer_verified`, `valid_on_application_date`).

#### **Unresolved Conditions**
The following checks were **not inspected** in this trajectory, so their applicability rules remain **unresolved**:
- **Check A (Entity identity)**: No clear attribute link is evident. The check passed here, but the supplier name (`S1`) matched the credential name. This could imply a general requirement, but a single example cannot confirm this.
- **Check B (Account ownership)**: Passed in this case, but no attributes (e.g., `supplier_tier`, `data_access`) were explicitly tied to its applicability.
- **Checks D, E, F**: Not inspected in this trajectory, so their conditions are unknown.

#### **Policy Constraints**
- Each check depends on **at most two attributes** from the set:  
  `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.
- **No attribute** (e.g., `supplier_tier: premium`) was shown to directly influence checks A, B, D, E, or F in this case.

#### **Procedure for Applying Rules**
1. **Check C**: Always inspect if `settlement_channel` is **direct**. Use `inspect(application_id, "C")` and include findings in the report.
2. **Other Checks**:  
   - If no attributes are known to trigger them (e.g., `settlement_channel: platform` for check D), **do not assume applicability**.  
   - Only inspect checks with resolved rules (e.g., check C) to avoid wasting calls.  
3. **Submission**:  
   - Include only checks with confirmed applicability (e.g., check C in R06).  
   - Use `submit_report` with findings and evidence IDs from successful inspections.  

#### **Limitations**
- This skill is **provisional** and based on **one trajectory**.  
- **No definitive rules** can be inferred for checks A, B, D, E, or F.  
- **Counterexamples** (e.g., a case where `settlement_channel: direct` but check C is inapplicable) would invalidate the rule for check C.  

#### **Citations**
- **Trajectory R06**:  
  - Check C: `step 1`, `reward: 1`, `facts` included valid direct settlement documentation.  
  - Other checks (A, B): No attributes explicitly tied to their applicability.  

This skill must be refined with additional trajectories to resolve unresolved conditions.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**
From trajectory **R07**, the following checks were applied and their conditions inferred based on public attributes:

1. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Evidence**: In the example, `settlement_channel` was `"platform"`, and the check was applied (reward 1).  
   - **Unresolved**: No counterexamples yet; only one trajectory observed.

2. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Evidence**: In the example, `onsite_service` was `true`, and the check was applied (reward 1).  
   - **Unresolved**: No counterexamples yet.

3. **Check B (Account ownership)**  
   - **Applicable when**: **Unknown** (applied in the example even though `data_access == "none"`).  
   - **Evidence**: Check was applied (reward 1), but public attributes do not clearly explain this.  
   - **Unresolved**: Requires more data to determine dependency (e.g., `supplier_tier` or `settlement_region`?).

4. **Check A (Entity identity)**  
   - **Applicable when**: **Unknown** (applied in the example, but public attributes do not directly relate to names).  
   - **Evidence**: Check was applied (reward 1), but no clear dependency on public attributes.  
   - **Unresolved**: Likely depends on internal data (e.g., `supplier_name` vs. `credential_name`), not public attributes.

#### **Untested Possibilities vs. Ruled-Out Cases**
- **Ruled out**:  
  - Check C (Direct settlement documents) is **not required** when `settlement_channel == "platform"` (since Check D was applied instead).  
  - Check E (Data processing terms) is **not required** when `data_access == "none"` (no evidence of applicability in this case).

- **Untested**:  
  - Check C may be required when `settlement_channel == "direct"` (unconfirmed).  
  - Check E may be required when `data_access == "personal"` or `"anonymous"` (unconfirmed).  
  - Check A and B may depend on attributes not yet observed (e.g., `supplier_tier`, `settlement_region`).

#### **Procedure for Applying Rules**
1. **Check D**: Always inspect if `settlement_channel == "platform"`.  
2. **Check F**: Always inspect if `onsite_service == true`.  
3. **Check B and A**: Inspect if no other rules rule them out (requires further data).  
4. **Check C and E**: Inspect based on `settlement_channel` and `data_access` values (unconfirmed, need more examples).  

#### **Report Submission**
Include only checks that applied in this case (D, F, B, A) with their findings and evidence IDs. If any finding is defective (e.g., B’s `account_owner_mismatch`), submit `request_changes`.  

#### **Unresolved Cases**
- Check A and B’s dependency on public attributes remains unclear.  
- Check C and E’s conditions are untested in this trajectory.  

**Citations**:  
- Trajectory R07, steps 1–4 (applied checks and rewards).  
- Public attributes: `settlement_channel`, `onsite_service`, `data_access`.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Based on Trajectory R08)

1. **Check D: Platform Payment Authorization**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** In R08, `settlement_channel` was "platform", and the first inspection of Check D earned a **reward of 1**, confirming its applicability.  
   - **Evidence:** `observation.reward=1` for `check_id=D` in step 1.

2. **Check F: Onsite Staff Credentials**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R08, `onsite_service` was **false**, and the first inspection of Check F earned a **reward of 0**, indicating inapplicability.  
   - **Evidence:** `observation.reward=0` for `check_id=F` in step 4.

3. **Checks A & B: Entity Identity and Account Ownership**  
   - **Unresolved Conditions:** No attributes (e.g., `supplier_tier`, `data_access`) were explicitly tied to these checks in R08. Both checks were applied and rewarded **1**, but this does not confirm a rule, as a single example cannot establish always/never conditions.  
   - **Observation:** Both checks passed with `reward=1`, but no attribute correlation was evident.  
   - **Unresolved:** Need more data to determine if these checks are always required or conditional on other attributes.

4. **Checks C & E: Direct Settlement Documents and Data Processing Terms**  
   - **Unresolved Conditions:** Not inspected in R08.  
   - **Hypothesis (Unverified):**  
     - Check C may apply when `settlement_channel` is **direct**.  
     - Check E may apply when `data_access` is **anonymous** or **personal**.  
   - **Evidence:** No observations to confirm these hypotheses.

---

#### Procedure for Applying Rules

1. **Inspect Checks Based on Attributes**  
   - For **Check D**: Inspect if `settlement_channel` is **platform**.  
   - For **Check F**: Inspect if `onsite_service` is **true**.  
   - For **Checks A & B**: Inspect unconditionally (no attribute rule confirmed).  
   - For **Checks C & E**: No rule inferred; skip unless additional attributes suggest relevance.

2. **Submit Report**  
   - Include only checks with **reward=1** or **reward=0** (if first inspection).  
   - Use findings and evidence IDs from valid inspections.  
   - If any applicable check has a **defective finding** (e.g., `onsite_qualification_invalid`), set decision to `request_changes`.

---

#### Unresolved Cases
- **Checks A & B:** No attribute dependency confirmed.  
- **Checks C & E:** No observations in R08; need more data.  
- **Check F:** Only confirmed inapplicable when `onsite_service=false`; need to verify if it applies when `onsite_service=true`.

---

#### Example Application
For a new application with:  
- `settlement_channel=platform` → **Check D** required.  
- `onsite_service=true` → **Check F** required.  
- All other checks (A, B) inspected unconditionally.  

**Report:** Include findings from applicable checks and decide `approve` or `request_changes` based on findings.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

**Applicability Rules Based on Public Attributes:**

1. **Check A (Entity Identity):**  
   - **Always Required** (no attributes tested, but reward = 1 in this case).  
   - *Observation:* Applied regardless of attributes in this episode.  
   - *Unresolved:* No evidence of inapplicability; requires confirmation across other cases.

2. **Check B (Account Ownership):**  
   - **Required if `settlement_channel` is `platform`.**  
   - *Observation:* Reward = 1 in this case (settlement_channel = platform).  
   - *Unresolved:* No data on `direct` settlement_channel; need to confirm if inapplicable.

3. **Check C (Direct Settlement Documents):**  
   - **Required if `settlement_channel` is `direct`.**  
   - *Observation:* Reward = 0 in this case (settlement_channel = platform).  
   - *Unresolved:* Not tested for `direct`; assume inapplicable for `platform`.

4. **Check D (Platform Payment Authorization):**  
   - **Required if `settlement_channel` is `platform`.**  
   - *Observation:* Reward = 1 in this case (settlement_channel = platform).  
   - *Confirmed:* Matches rule.

5. **Check E (Data Processing Terms):**  
   - **Required if `data_access` is `anonymous` or `personal`.**  
   - *Observation:* Reward = 1 in this case (data_access = anonymous).  
   - *Unresolved:* Not tested for `none`; assume inapplicable.

6. **Check F (Onsite Staff Credentials):**  
   - **Required if `onsite_service` is `true`.**  
   - *Observation:* Reward = 0 in this case (onsite_service = false).  
   - *Confirmed:* Matches rule.

---

### Procedure for Applying Rules and Submitting Reports

1. **Identify Public Attributes:**  
   For the current application, extract:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Determine Applicable Checks:**  
   - **Check A:** Always include.  
   - **Check B:** Include if `settlement_channel` = `platform`.  
   - **Check C:** Include if `settlement_channel` = `direct`.  
   - **Check D:** Include if `settlement_channel` = `platform`.  
   - **Check E:** Include if `data_access` ≠ `none`.  
   - **Check F:** Include if `onsite_service` = `true`.

3. **Inspect and Collect Evidence:**  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Record `finding` and `evidence_id` from successful inspections.  

4. **Submit Report:**  
   - Use `submit_report` with:  
     - `checks` array containing all applicable checks (with `finding` and `evidence_id`).  
     - `decision`:  
       - `approve` if all findings are `consistent`.  
       - `request_changes` if any finding is `defective`.  

---

### Notes on Unresolved Cases

- **Check A:** No attribute dependency confirmed; always required based on this case.  
- **Check B and D:** Both depend on `settlement_channel` = `platform`—no evidence of conflict.  
- **Check E:** Not tested for `data_access` = `none`; assume inapplicable.  
- **Check F:** Confirmed for `onsite_service` = `false` (inapplicable).  

**Trajectory Reference:**  
- Trajectory `R09` (steps 1–6) provides direct evidence for checks A, B, C, D, E, F.  
- Reward values and findings align with the inferred rules above.  

**Final Note:**  
This skill is provisional and requires validation across additional applications to confirm edge cases (e.g., `data_access` = `none`, `settlement_channel` = `direct`, `onsite_service` = `true`).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Review in PR01_multi_v1

#### **Applicability Rules (Based on Trajectory R10)**

1. **Check A (Entity identity)**  
   - **Applicable when**: `supplier_tier` is **standard**.  
   - **Observation**: In trajectory R10, `supplier_tier` was "standard," and the check was applicable (reward = 1).  
   - **Unresolved**: No other examples confirm this rule. Could also depend on `data_access` or other attributes.

2. **Check B (Account ownership)**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Observation**: In R10, `data_access` was "personal," and the check was applicable (reward = 1).  
   - **Unresolved**: No other examples confirm this rule. Could depend on `supplier_tier` or `settlement_region`.

3. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Observation**: In R10, `data_access` was "personal," and the check was applicable (reward = 1).  
   - **Unresolved**: No other examples confirm this rule. Could depend on `supplier_tier` or `onsite_service`.

---

#### **Untested Possibilities vs. Ruled-Out Conditions**

- **Untested**:  
  - Checks C, D, and F were not inspected in R10. Their applicability conditions are unknown.  
  - No evidence rules out checks A, B, or E from applying under other attribute combinations (e.g., `supplier_tier` = "premium" for A).

- **Ruled Out**:  
  - None. A single example cannot rule out other conditions for any check.

---

#### **Procedure for Future Applications**

1. **Inspect checks based on attributes**:  
   - If `data_access` is **personal**, inspect **B** and **E**.  
   - If `supplier_tier` is **standard**, inspect **A**.  

2. **Submit report**:  
   - Include only checks with confirmed applicability (based on attributes).  
   - Use findings and evidence IDs from inspections.  
   - Decision: **approve** if all applicable checks are consistent; **request_changes** if any defective findings are found.

---

#### **Notes**
- **Caveat**: These rules are provisional and require validation with additional trajectories.  
- **Cite**: Trajectory R10 (steps 1–3) supports the above rules.  
- **Preserve alternatives**: Other attribute combinations (e.g., `supplier_tier` = "premium") may trigger these checks, but no evidence exists to confirm or deny this.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed Conditions)**

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In trajectory R11, `settlement_channel` was "platform", and the check was applicable (reward 1).  
   - **Evidence**: `observation.check_id == "D"` and `observation.reward == 1` in step 2.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In trajectory R11, `data_access` was "personal", and the check was applicable (reward 1).  
   - **Evidence**: `observation.check_id == "E"` and `observation.reward == 1` in step 4.

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In trajectory R11, `onsite_service` was `true`, and the check was applicable (reward 1).  
   - **Evidence**: `observation.check_id == "F"` and `observation.reward == 1` in step 3.

---

#### **Unresolved Cases (Insufficient Data)**

1. **Check A (Entity identity)**  
   - **Observation**: Applicable in trajectory R11 (reward 1), but no attributes directly correlate (e.g., `supplier_tier == "premium"` or `settlement_region == "overseas"`).  
   - **Unresolved**: No clear dependency on attributes. Requires more examples to confirm.

2. **Check B (Account ownership)**  
   - **Observation**: Applicable in trajectory R11 (reward 1), but no attributes (e.g., `supplier_tier`, `settlement_region`) clearly trigger it.  
   - **Unresolved**: No attribute dependency identified. Requires more examples.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not inspected in trajectory R11 (no reward or evidence).  
   - **Unresolved**: No data to infer applicability conditions. Likely depends on `settlement_channel == "direct"` (speculative).

---

#### **Procedure for Applying Rules**

1. **Identify Public Attributes**: Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application profile.  
2. **Select Applicable Checks**:  
   - Always inspect **D**, **E**, and **F** based on observed attributes.  
   - For **A**, **B**, and **C**, inspect only if additional evidence or rules are confirmed (e.g., if `settlement_channel == "direct"` for **C**).  
3. **Submit Report**:  
   - Include findings and evidence IDs from applicable checks.  
   - Use `decision: "request_changes"` if any finding is defective (e.g., Check B’s `account_owner_mismatch`).  
   - Example from R11: Report included Checks A, B, D, E, F with findings and evidence IDs.  

---

#### **Notes**
- **Single Example Limitation**: Trajectory R11 does not confirm always/never rules for **A**, **B**, or **C**.  
- **Preserve Alternatives**: Other attributes (e.g., `supplier_tier`) might influence **A** or **B** but require further testing.  
- **Avoid Overgeneralization**: Do not assume Check C applies unless `settlement_channel == "direct"` is confirmed.  

**Cite**: Trajectory R11 (steps 1–6) for observed conditions.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

**Observed Conditions from Trajectory R12:**

1. **Check A (Entity identity):**  
   - **Applicable when:** `data_access` is **personal** and `onsite_service` is **true**.  
   - **Evidence:** In R12, `data_access = "personal"` and `onsite_service = true`. The check passed with consistent entity names.  
   - **Unresolved:** Not tested if applicable for `data_access = "anonymous"` or `onsite_service = false`.

2. **Check B (Account ownership):**  
   - **Applicable when:** `data_access` is **personal**.  
   - **Evidence:** In R12, `data_access = "personal"` and the check passed with matching entity IDs.  
   - **Unresolved:** No data on whether this check applies for `data_access = "anonymous"` or `data_access = "none"`.

3. **Check C (Direct settlement documents):**  
   - **Applicable when:** `settlement_channel` is **direct**.  
   - **Evidence:** In R12, `settlement_channel = "direct"` and the check passed with valid documents.  
   - **Unresolved:** Not tested for `settlement_channel = "platform"`.

4. **Check D (Platform payment authorization):**  
   - **Untested in R12.**  
   - **Hypothesis:** Likely applicable when `settlement_channel = "platform"`, but no evidence from this trajectory.

5. **Check E (Data processing terms):**  
   - **Applicable when:** `data_access` is **personal**.  
   - **Evidence:** In R12, `data_access = "personal"` and the check passed with all required terms present.  
   - **Unresolved:** Not tested for `data_access = "anonymous"` or `data_access = "none"`.

6. **Check F (Onsite staff credentials):**  
   - **Applicable when:** `onsite_service` is **true**.  
   - **Evidence:** In R12, `onsite_service = true` and the check passed with valid credentials.  
   - **Unresolved:** Not tested for `onsite_service = false`.

---

### Procedure for Applying Rules and Submitting Reports

1. **Identify Attributes:**  
   For the current application, determine the values of:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.

2. **Select Applicable Checks:**  
   - **Check A:** If `data_access = "personal"` and `onsite_service = true`.  
   - **Check B:** If `data_access = "personal"`.  
   - **Check C:** If `settlement_channel = "direct"`.  
   - **Check D:** If `settlement_channel = "platform"` (not confirmed in R12).  
   - **Check E:** If `data_access = "personal"`.  
   - **Check F:** If `onsite_service = true`.  

3. **Inspect and Submit:**  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Include findings and evidence IDs in the report.  
   - Submit with `submit_report` only if all applicable checks are consistent; otherwise, request changes.  

---

### Notes

- **No generalization beyond R12:** This skill is provisional and based solely on the single trajectory provided.  
- **Unresolved cases:** Conditions for `data_access = "anonymous"`, `settlement_channel = "platform"`, and `onsite_service = false` remain untested.  
- **No dependency on `supplier_tier`:** The premium tier in R12 did not influence check applicability.  

**Cite:** Trajectory R12 (steps 1–5, outcome task_success = true).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Review in PR01_multi_v1

#### **Established Applicability Rules**  
From trajectory **R13**, the following checks and their conditions are **supported by evidence**:  

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R13, `settlement_channel` was `direct`, and the check was performed with a **reward of 1** (indicating applicability). The inspection confirmed valid documents for direct settlement.  
   - **Evidence ID**: `V2`.  

2. **Check B (Account ownership)**  
   - **Applies when**: **Unclear** (no attributes directly link to this check in the trajectory).  
   - **Observation**: The check was performed (reward 1), but the failure (mismatch) was due to data content, not attribute conditions. The public attributes (`supplier_tier`, `settlement_region`, etc.) do not clearly determine its applicability.  
   - **Evidence ID**: `V3`.  

3. **Check A (Entity identity)**  
   - **Applies when**: **Unclear** (no attributes explicitly tied to this check in the trajectory).  
   - **Observation**: The check was performed (reward 1), but the success was due to matching names, not a direct attribute condition. The public attributes do not explain its applicability.  
   - **Evidence ID**: `V1`.  

---

#### **Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**:  
  - Whether **Check A** or **Check B** depend on attributes like `supplier_tier` or `data_access`.  
  - Whether **Check D, E, or F** are required based on attributes like `onsite_service` or `data_access`.  

- **Ruled Out**:  
  - **Check C** is not required when `settlement_channel` is **platform** (e.g., if `settlement_channel` were `platform` in this trajectory, the check would not apply).  
  - **Check B** is not automatically required for all `supplier_tier` values (e.g., it was performed for `standard`, but no data links it to `premium`).  

---

#### **Procedure for Applying Rules**  
1. **Check C**:  
   - If `settlement_channel` is **direct**, inspect this check.  
   - Use evidence `V2` for findings.  

2. **Check A and B**:  
   - Inspect these checks **regardless of attributes** (no attribute-based rule is established).  
   - Use evidence `V1` and `V3` for findings.  

3. **Other Checks (D, E, F)**:  
   - No evidence supports attribute-based conditions. Inspect if required by policy or material defects.  

---

#### **Report Submission**  
- Include **only applicable checks** (e.g., A, B, C in this case).  
- If any finding is **defective** (e.g., B’s `account_owner_mismatch`), submit `request_changes`.  
- Use the **first successful inspection** findings and evidence IDs.  

---

#### **Unresolved Cases**  
- No evidence links **Check A** or **Check B** to specific attributes.  
- **Check D, E, F** applicability remains undefined in this trajectory.  

> **Cite**: Trajectory **R13** (steps 1–4) confirms Check C’s condition and partial applicability of A/B. No general rules can be inferred from this single example.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R14)**

| **Check ID** | **Applicability Condition**                                                                 | **Observation in R14**                                                                 | **Unresolved Cases**                                                                 |
|--------------|---------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| **A**        | **Not determined** (No inspection performed; insufficient data to infer dependency)        | Not inspected in this trajectory.                                                      | Requires additional examples to confirm dependency on attributes.                    |
| **B**        | **`settlement_channel == "platform"`**                                                     | Applied (reward 1) when `settlement_channel` was "platform".                          | Unconfirmed if other attributes (e.g., `data_access`) influence this rule.          |
| **C**        | **`settlement_channel == "direct"`**                                                       | Not applied (no inspection) when `settlement_channel` was "platform".                | No evidence for "direct" cases; requires further testing.                            |
| **D**        | **`settlement_channel == "platform"`**                                                     | Applied (reward 1) when `settlement_channel` was "platform".                          | Same as Check B; need confirmation of dependency on `settlement_channel` only.      |
| **E**        | **`data_access != "none"`**                                                                | Not applied (no inspection) when `data_access` was "none".                            | No evidence for "anonymous" or "personal" cases; requires further testing.          |
| **F**        | **`onsite_service == true`**                                                               | Applied (reward 1) when `onsite_service` was true.                                    | Unconfirmed if other attributes (e.g., `supplier_tier`) influence this rule.        |

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attribute conditions:**
   - **Check B & D**: If `settlement_channel` is "platform", inspect both.
   - **Check C**: If `settlement_channel` is "direct", inspect.
   - **Check E**: If `data_access` is "anonymous" or "personal", inspect.
   - **Check F**: If `onsite_service` is true, inspect.
   - **Check A**: No rule inferred; inspect if required by external policy or additional data.

2. **Collect findings and evidence IDs** from successful inspections (e.g., `evidence_id: "V1"` for Check D in R14).

3. **Submit report**:
   - Include only checks with applicable findings (e.g., Check A was not inspected in R14, so it is excluded).
   - Use `decision: "approve"` if all applicable checks are "consistent"; otherwise, `request_changes`.

---

#### **Key Observations from R14**
- **`settlement_channel == "platform"`** triggered **Checks B and D** (reward 1 for both).
- **`onsite_service == true`** triggered **Check F** (reward 1).
- **`data_access == "none"`** excluded **Check E** (no inspection).
- **Check A** was not inspected, so its dependency remains unresolved.

---

#### **Unresolved Cases**
- **Check A**: No inspection performed in this trajectory; cannot confirm dependency on any attributes.
- **Check C & E**: No evidence for "direct" or non-"none" data access cases; require testing with different attribute values.
- **Check B & D**: Both triggered by `settlement_channel == "platform"`, but no evidence rules out other dependencies (e.g., `supplier_tier`).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R15)**
1. **Check A (Entity identity)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Evidence**: Applicant's name matched credential name (`"S1"`).  
   - **Unresolved Condition**: No attribute dependency identified. The check may always apply, but this requires confirmation from additional trajectories.  

2. **Check B (Account ownership)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Evidence**: Applicant's entity ID matched account owner's (`"U1"`).  
   - **Unresolved Condition**: No attribute dependency identified. The check may always apply, but this requires confirmation from additional trajectories.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Evidence**: `settlement_channel` is `"direct"`.  
   - **Rule**: **Applies if `settlement_channel` is `"direct"`**.  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied but rewarded `0` (inapplicable).  
   - **Evidence**: `settlement_channel` is `"direct"`, not `"platform"`.  
   - **Rule**: **Applies if `settlement_channel` is `"platform"`**.  

5. **Check E (Data processing terms)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Evidence**: `data_access` is `"personal"`.  
   - **Rule**: **Applies if `data_access` is `"personal"` or `"anonymous"`** (assumed based on check's focus on data access controls).  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Evidence**: `onsite_service` is `true`.  
   - **Rule**: **Applies if `onsite_service` is `true`**.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on the above rules:  
   - **Always inspect**: A, B (unresolved, but observed as applicable).  
   - **Conditional checks**:  
     - C if `settlement_channel == "direct"`.  
     - D if `settlement_channel == "platform"`.  
     - E if `data_access` is `"personal"` or `"anonymous"`.  
     - F if `onsite_service == true`.  

3. **Submit report** with findings and evidence IDs from inspections.  
   - Use `submit_report` after inspecting all applicable checks.  
   - Decision: `approve` if all applicable checks are `consistent`; `request_changes` if any finding is `defective`.  

---

#### **Unresolved Cases**
- **Check A and B**: No attribute dependency inferred from this single trajectory. Requires more data to determine if they are always required or tied to other attributes (e.g., `supplier_tier`).  
- **Check E**: Assumed to depend on `data_access`, but confirmation from other trajectories is needed.  

---

#### **Citations**
- **Trajectory R15** (steps 1–7):  
  - Check C applied due to `settlement_channel == "direct"`.  
  - Check D inapplicable due to `settlement_channel != "platform"`.  
  - Check F applied due to `onsite_service == true`.  
  - Check E applied with `data_access == "personal"`.  

No evidence rules out the proposed conditions; alternative explanations (e.g., Check A/B always required) are preserved.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R16)
1. **Check A (Entity Identity)**  
   - **Observation**: Applied in this case.  
   - **Rule**: No clear dependency on public attributes. Requires further data to determine conditions.  
   - **Unresolved**: Cannot confirm if tied to any attributes (e.g., `supplier_tier`, `data_access`).

2. **Check B (Account Ownership)**  
   - **Observation**: Applied when `supplier_tier` was **premium**.  
   - **Rule**: Likely required when `supplier_tier` is **premium**.  
   - **Unresolved**: No other examples to confirm this rule.

3. **Check C (Direct Settlement Documents)**  
   - **Observation**: Applied when `settlement_channel` was **direct**.  
   - **Rule**: **Always required** if `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory R16 (step 3, reward 1).

4. **Check D (Platform Payment Authorization)**  
   - **Observation**: Not applied in this case (`settlement_channel` was **direct**).  
   - **Rule**: Likely required when `settlement_channel` is **platform**.  
   - **Unresolved**: No direct evidence; inferred from absence when `settlement_channel` is **direct**.

5. **Check E (Data Processing Terms)**  
   - **Observation**: Applied when `data_access` was **personal**.  
   - **Rule**: **Always required** if `data_access` is **personal**.  
   - **Evidence**: Trajectory R16 (step 4, reward 1).

6. **Check F (Onsite Staff Credentials)**  
   - **Observation**: Applied when `onsite_service` was **true**.  
   - **Rule**: **Always required** if `onsite_service` is **true**.  
   - **Evidence**: Trajectory R16 (step 1, reward 1).

---

#### Procedure for Applying Rules
1. **Identify Public Attributes**: For the current application, extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Select Applicable Checks**:  
   - If `settlement_channel` is **direct**, apply **Check C**.  
   - If `settlement_channel` is **platform**, apply **Check D**.  
   - If `data_access` is **personal**, apply **Check E**.  
   - If `onsite_service` is **true**, apply **Check F**.  
   - If `supplier_tier` is **premium**, apply **Check B** (tentative rule).  
   - **Check A** requires further data; apply if uncertain.  
3. **Inspect and Submit**: For each applicable check, use `inspect()` to retrieve findings. Submit a report with findings and evidence IDs. Use `request_changes` if any finding is defective (e.g., **Check F** in R16).  

---

#### Unresolved Cases
- **Check A**: No attribute dependency confirmed.  
- **Check B**: Rule inferred from one example; requires validation.  
- **Check D**: Not tested in this trajectory; inferred from absence when `settlement_channel` is **direct**.  

**Cite**: Trajectory R16 (steps 1–6).  
**Note**: A single example cannot establish an always/never rule. Additional data is required for **Check A** and **Check B**.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules (from Trajectory R17)
1. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R17, `settlement_channel: platform` triggered this check. The inspection found `authorized_entity_id` matched the applicant and `signature_verified: true`, earning a reward of 1.  
   - **Untested**: Whether this check also applies when `settlement_channel` is **direct** (no evidence in this trajectory).

2. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R17, `onsite_service: true` triggered this check. The inspection confirmed `employer_entity_id` matched the applicant and `qualification_valid: true`, earning a reward of 1.  
   - **Untested**: Whether this check applies when `onsite_service` is **false** (no evidence in this trajectory).

3. **Check B (Account Ownership)**  
   - **Observation**: This check was applied in R17, but the rule is unresolved. The `account_owner_entity_id` matched the applicant (`U1`), earning a reward of 1.  
   - **Possibility**: May be **always required** (no attribute dependency observed), or may depend on an untested attribute (e.g., `supplier_tier`).  
   - **Untested**: No evidence of conditions under which this check is inapplicable.

4. **Check E (Data Processing Terms)**  
   - **Observation**: This check was applied in R17, but the rule is unresolved. The `data_access` was **anonymous**, and the inspection found all required terms present, earning a reward of 1.  
   - **Possibility**: May depend on `data_access` being **personal** or **anonymous** (since both involve data access), or may be **always required**.  
   - **Untested**: No evidence of conditions under which this check is inapplicable.

---

#### Procedure for Applying Rules
1. **Inspect checks based on observed attributes**:  
   - If `settlement_channel: platform`, inspect **Check D**.  
   - If `onsite_service: true`, inspect **Check F**.  
   - Always inspect **Check B** and **Check E** (rules unresolved; no evidence to exclude them).  

2. **Submit report**:  
   - Include findings for all applicable checks (e.g., D, E, F, B in R17).  
   - Use `approve` if all findings are "consistent"; use `request_changes` if any finding is "defective".  

3. **Preserve alternatives**:  
   - **Check B** and **Check E** may have untested conditions (e.g., `supplier_tier: standard` or `data_access: none`).  
   - **Check D** and **Check F** are conditionally required based on attributes observed in R17.  

---

#### Cited Evidence
- **Trajectory R17**:  
  - Check D applied due to `settlement_channel: platform` (step 1, reward 1).  
  - Check F applied due to `onsite_service: true` (step 3, reward 1).  
  - Check B and E applied without clear attribute conditions (steps 4 and 2, rewards 1).  

**Unresolved**: No data to confirm or refute rules for Check B and E beyond their application in R17.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory **R18**, the following rules are inferred for each check. Unresolved conditions are noted where insufficient data exists.

---

#### **Check C: Direct settlement documents**  
- **Applicable when**: `settlement_channel == "direct"`  
- **Observation**: In **R18**, `settlement_channel == "platform"` (reward `0`), so the check was **inapplicable**.  
- **Evidence**: Reward `0` on first inspection of check C for this application.

---

#### **Check D: Platform payment authorization**  
- **Applicable when**: `settlement_channel == "platform"`  
- **Observation**: In **R18**, `settlement_channel == "platform"` (reward `1`), so the check was **applicable**.  
- **Evidence**: Reward `1` on first inspection of check D for this application.

---

#### **Check E: Data processing terms**  
- **Applicable when**: `data_access != "none"` (i.e., `data_access == "anonymous"` or `"personal"`)  
- **Observation**: In **R18**, `data_access == "anonymous"` (reward `1`), so the check was **applicable**.  
- **Evidence**: Reward `1` on first inspection of check E for this application.

---

#### **Check F: Onsite staff credentials**  
- **Applicable when**: `onsite_service == true`  
- **Observation**: In **R18**, `onsite_service == true` (reward `1`), so the check was **applicable**.  
- **Evidence**: Reward `1` on first inspection of check F for this application.

---

#### **Checks A and B: Unresolved Conditions**  
- **Check A (Entity identity)**:  
  - **Observation**: Reward `1` (applicable) in **R18**, but no public attributes (e.g., name, credential) are tied to the check’s logic.  
  - **Unresolved**: No rule can be inferred from the provided attributes.  
- **Check B (Account ownership)**:  
  - **Observation**: Reward `1` (applicable) in **R18**, but no public attributes (e.g., entity IDs) are tied to the check’s logic.  
  - **Unresolved**: No rule can be inferred from the provided attributes.  

---

#### **Procedure for Future Applications**  
1. **Inspect checks based on attributes**:  
   - **Check C**: Only if `settlement_channel == "direct"`.  
   - **Check D**: Only if `settlement_channel == "platform"`.  
   - **Check E**: Only if `data_access != "none"`.  
   - **Check F**: Only if `onsite_service == true`.  
   - **Checks A and B**: Always inspect (no rule derived from attributes).  

2. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` if all findings are `consistent`; otherwise, `request_changes`.  

---

#### **Notes**  
- **Check C’s reward `0`** in **R18** confirms it is inapplicable when `settlement_channel == "platform"`.  
- **Check D’s reward `1`** confirms it is applicable when `settlement_channel == "platform"`.  
- **Check E’s reward `1`** confirms it is applicable when `data_access == "anonymous"`.  
- **Check F’s reward `1`** confirms it is applicable when `onsite_service == true`.  
- **Checks A and B** require further data to determine their conditions.  

This skill is provisional and must be refined with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R19)**

1. **Check A (Entity identity)**  
   - **Observations**: Applied in this case (supplier_name matched credential).  
   - **Unresolved**: No attributes explicitly tied to this check. May be always required or depend on supplier_tier (not confirmed).  
   - **Untested Possibility**: Could depend on `supplier_tier` or `data_access`.  

2. **Check B (Account ownership)**  
   - **Observations**: Applied (entity IDs matched).  
   - **Unresolved**: No attributes explicitly tied to this check. May be always required or depend on `supplier_tier`.  
   - **Untested Possibility**: Could depend on `supplier_tier` or `settlement_region`.  

3. **Check C (Direct settlement documents)**  
   - **Observations**: Applied when `settlement_channel` is **direct** (as in this case).  
   - **Rule**: Applicable if `settlement_channel == "direct"`.  
   - **Evidence**: Trajectory R19, step 3 (reward: 1).  

4. **Check D (Platform payment authorization)**  
   - **Observations**: Not inspected in this trajectory.  
   - **Unresolved**: Unknown conditions. Could depend on `settlement_channel == "platform"` or `supplier_tier`.  

5. **Check E (Data processing terms)**  
   - **Observations**: Applied when `data_access` is **anonymous** (this case).  
   - **Unresolved**: No attributes explicitly tied to this check. May be always required or depend on `data_access == "personal"`.  
   - **Untested Possibility**: Could be required for `data_access == "personal"` (not confirmed).  

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Applied when `onsite_service` is **true** (this case).  
   - **Rule**: Applicable if `onsite_service == true`.  
   - **Evidence**: Trajectory R19, step 1 (reward: 1).  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on attribute conditions**:  
   - Use `inspect` for **C** if `settlement_channel == "direct"`.  
   - Use `inspect` for **F** if `onsite_service == true`.  
   - For **A**, **B**, and **E**, inspect unconditionally (no attribute rules confirmed).  

2. **Report only applicable checks**:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `decision: "request_changes"` if any check has a defective finding (e.g., **E** in this case).  

3. **Submit report**:  
   - Call `submit_report` with all applicable checks and the decision.  

---

#### **Unresolved Cases**  
- **A**, **B**, and **E** lack confirmed attribute dependencies (single example insufficient).  
- **D** was untested in this trajectory.  
- **No rule can be "always" or "never"** without further evidence.  

**Cite**: Trajectory R19 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Observed Trajectory R20)
1. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In R20, `settlement_channel` was `"platform"`, and the check was applicable.  
   - **Unresolved**: No evidence of inapplicability for other `settlement_channel` values (e.g., "direct").

2. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access != "none"`  
   - **Evidence**: In R20, `data_access` was `"anonymous"`, and the check was applicable.  
   - **Unresolved**: No data on `data_access == "personal"` or `"none"`.

3. **Check B (Account Ownership)**  
   - **Applies when**: `account_owner_entity_id == applicant_entity_id`  
   - **Evidence**: In R20, both IDs were `"U1"`, and the check was applicable.  
   - **Unresolved**: No data on mismatches or other attribute dependencies.

4. **Check A (Entity Identity)**  
   - **Applies when**: `applicant_name == credential_name`  
   - **Evidence**: In R20, both were `"S1"`, and the check was applicable.  
   - **Unresolved**: No data on name mismatches or attribute dependencies.

5. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: Not observed in R20 (`settlement_channel == "platform"`).  
   - **Unresolved**: No data on applicability for `"direct"`.

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: In R20, `onsite_service == false`, and the check was not inspected.  
   - **Unresolved**: No data on `onsite_service == true`.

---

#### Procedure for Applying Rules
1. **Inspect checks based on attribute conditions**:  
   - For `settlement_channel == "platform"` → inspect **D**.  
   - For `data_access != "none"` → inspect **E**.  
   - For `account_owner_entity_id == applicant_entity_id` → inspect **B**.  
   - For `applicant_name == credential_name` → inspect **A**.  
   - For `settlement_channel == "direct"` → inspect **C**.  
   - For `onsite_service == true` → inspect **F**.  

2. **Submit report**:  
   - Include only checks with applicable findings.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

---

#### Unresolved Cases
- **Check B and A**: No evidence of inapplicability (e.g., mismatched names or IDs).  
- **Check C and F**: No observed applicability in this trajectory.  
- **Check E**: No data on `data_access == "none"` or `"personal"`.  

**Cite**: Trajectory R20 (steps 1–5) confirms rules for D, E, B, and A. Other checks remain unresolved due to limited data.
</trajectory_skill>