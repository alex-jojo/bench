<trajectory_skill id="R05">


### Provisional Skill for Supplier Review Checks

#### Applicability Rules Based on Observations (Trajectory R05)

1. **Check A (Entity identity)**  
   - **Observation**: Applied (reward=1) in this case.  
   - **Evidence**: No attributes explicitly linked to its applicability in this trajectory.  
   - **Conclusion**: **Uncertain**. Requires further data to determine if it is always required or conditional on specific attributes.  

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward=1) with `data_access=anonymous`.  
   - **Evidence**: No clear attribute dependency in this case.  
   - **Conclusion**: **Uncertain**. May be always required, but requires more examples to confirm.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not applied (reward=0) with `settlement_channel=platform`.  
   - **Evidence**: Likely **required only when `settlement_channel=direct`**.  
   - **Conclusion**: **Conditional** on `settlement_channel=direct`.  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (reward=1) with `settlement_channel=platform`.  
   - **Evidence**: **Required when `settlement_channel=platform`**.  
   - **Conclusion**: **Conditional** on `settlement_channel=platform`.  

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (reward=1) with `data_access=anonymous`.  
   - **Evidence**: Likely **required when `data_access ≠ none`** (i.e., `anonymous` or `personal`).  
   - **Conclusion**: **Conditional** on `data_access` being `anonymous` or `personal`.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not applied (reward=0) with `onsite_service=false`.  
   - **Evidence**: Likely **required only when `onsite_service=true`**.  
   - **Conclusion**: **Conditional** on `onsite_service=true`.  

---

#### Procedure for Applying Rules and Submitting the Report

1. **Evaluate Attributes**: For the current application, check the values of:  
   - `settlement_channel`  
   - `data_access`  
   - `onsite_service`  

2. **Apply Applicability Rules**:  
   - **Check C**: If `settlement_channel=direct`, inspect.  
   - **Check D**: If `settlement_channel=platform`, inspect.  
   - **Check E**: If `data_access=anonymous` or `personal`, inspect.  
   - **Check F**: If `onsite_service=true`, inspect.  
   - **Check A & B**: **Uncertain**; inspect if no further data is available to rule them out.  

3. **Inspect and Collect Findings**:  
   - Use `inspect(application_id, check_id)` for applicable checks.  
   - Record `finding` and `evidence_id` from each inspection.  

4. **Submit Report**:  
   - Include only checks that were inspected and found applicable.  
   - If any finding is defective (e.g., `account_owner_mismatch`), set `decision=request_changes`.  
   - Use `submit_report(application_id, report)` with collected findings.  

---

#### Unresolved Cases  
- **Check A and B**: No clear attribute dependency in the provided trajectory. Further data is needed to confirm their conditions.  
- **Check E**: Confirmed for `data_access=anonymous`, but not tested for `data_access=personal`.  

**Cited Trajectory**: R05 (steps 1–6).  
**Note**: This skill is provisional and may require refinement with additional historical data.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Review Checks

#### **Established Applicability Rules**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In trajectory **R07**, the check was applied and found consistent for an application with `settlement_channel: "platform"`. This aligns with the policy that checks depend on attributes, not IDs or material quality.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"`  
   - **Evidence**: In **R07**, `data_access: "anonymous"` triggered the check. While this does not confirm whether `data_access: "personal"` also requires the check (untested), the absence of `data_access: "none"` in this case supports the rule.  

---

#### **Unresolved Conditions**
- **Check A (Entity identity)**:  
  - **Observation**: Applied in **R07** but no attributes (e.g., `supplier_name`, `credential_name`) were explicitly tied to its applicability.  
  - **Possibility**: May always apply, but **cannot be confirmed** without testing applications where `supplier_name != credential_name`.  

- **Check B (Account ownership)**:  
  - **Observation**: Applied in **R07** with `supplier_tier: "premium"`.  
  - **Possibility**: May depend on `supplier_tier`, but **no evidence** rules out its use for `supplier_tier: "standard"`.  

- **Check C (Direct settlement documents)**:  
  - **Observation**: Not applied in **R07** (as `settlement_channel: "platform"`).  
  - **Possibility**: May apply when `settlement_channel: "direct"`, but **untested**.  

- **Check F (Onsite staff credentials)**:  
  - **Observation**: Not applied in **R07** (as `onsite_service: false`).  
  - **Possibility**: May apply when `onsite_service: true`, but **untested**.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use **Check D** if `settlement_channel == "platform"`.  
   - Use **Check E** if `data_access != "none"`.  
   - For other checks (A, B, C, F), **inspect if unresolved conditions apply** (e.g., test `supplier_tier: "standard"` for Check B, `settlement_channel: "direct"` for Check C).  

2. **Submit report**:  
   - Include only checks with **confirmed applicability** (e.g., D and E in this case).  
   - Use findings and evidence IDs from inspections.  
   - **Decision**: `approve` if all applicable checks are consistent; `request_changes` if any defective findings are found.  

---

#### **Notes**
- **Do not assume** checks are required based on names (e.g., "platform" in Check D does not imply it applies to all platform-related attributes).  
- **Preserve alternative explanations** for unresolved checks (e.g., Check A may always apply, but this cannot be confirmed without further data).  
- **Cite trajectory R07** as the sole evidence for Check D and E.  

This skill is provisional and requires additional data to confirm applicability for checks A, B, C, and F.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules from Observed Trajectory (R08)**

**Check A (Entity identity):**  
- **Observation:** Applied successfully in this case (reward = 1).  
- **Conditions:** No explicit attributes tied to this check in the example. Supplier name (`supplier_name`) matches credential name (`credential_name`), but this is not one of the five public attributes.  
- **Unresolved:** Cannot confirm if this check is always required or conditional. Requires further data to determine dependency on attributes.  

**Check B (Account ownership):**  
- **Observation:** Applied successfully (reward = 1).  
- **Conditions:** No public attributes explicitly tied to this check in the example. The check compares `applicant_entity_id` with `account_owner_entity_id`, which are not part of the five public attributes.  
- **Unresolved:** Applicability conditions are unknown. May be always required or dependent on unobserved attributes.  

**Check C (Direct settlement documents):**  
- **Observation:** Not inspected in this trajectory.  
- **Conditions:** Application has `settlement_channel = direct`, but no evidence confirms if this check is required for `direct` or `platform` channels.  
- **Untested Possibility:** Could be required for `settlement_channel = direct`.  
- **Ruled Out:** No evidence suggests it is required for `settlement_channel = platform` in this case.  

**Check D (Platform payment authorization):**  
- **Observation:** Not inspected in this trajectory.  
- **Conditions:** Application has `settlement_channel = direct`, so this check (for `platform` payments) is not triggered here.  
- **Untested Possibility:** May be required for `settlement_channel = platform`.  
- **Ruled Out:** Not required for `settlement_channel = direct` in this case.  

**Check E (Data processing terms):**  
- **Observation:** Not inspected in this trajectory.  
- **Conditions:** Application has `data_access = none`, so this check (for `anonymous` or `personal` data access) may not apply.  
- **Untested Possibility:** Could be required for `data_access = anonymous` or `personal`.  
- **Ruled Out:** Not required for `data_access = none` in this case.  

**Check F (Onsite staff credentials):**  
- **Observation:** Applied successfully (reward = 1).  
- **Conditions:** Application has `onsite_service = true`.  
- **Established Rule:** **Check F is required when `onsite_service = true`.**  
- **Evidence:** Trajectory R08 (step 2): `onsite_service = true` → check F applied and passed.  

---

#### **Procedure for Applying Rules**

1. **Check F:**  
   - **Condition:** If `onsite_service = true`, inspect check F.  
   - **Action:** Use `inspect(application_id, "F")` and include findings in the report.  

2. **Other Checks (A, B, C, D, E):**  
   - **No explicit conditions** are confirmed from this trajectory.  
   - **Default Action:** Inspect all checks (A–F) unless specific rules are inferred from additional data.  

3. **Report Submission:**  
   - Include all checks with findings and evidence IDs from successful inspections.  
   - **Decision:** `approve` if all applicable checks are consistent; `request_changes` if any defective findings are observed.  

---

#### **Unresolved Cases**  
- **Checks A and B:** No public attributes explicitly trigger them. Further data is needed to determine their conditions.  
- **Checks C, D, E:** Applicability depends on `settlement_channel` or `data_access`, but no inspections in this trajectory confirm their rules.  

**Cite:** Trajectory R08 (steps 1–3) for confirmed rules and observations.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R12)**

1. **Check A (Entity identity)**  
   - **Observations**: Applicable in R12 (reward 1). Supplier name matched credential name.  
   - **Unresolved**: No attributes directly tied to applicability. May be required for all applications, but this cannot be confirmed with one example.  
   - **Untested Possibility**: Always required.  
   - **Evidence Rules Out**: No attributes (e.g., `data_access`, `supplier_tier`) were explicitly linked to this check’s applicability in this case.

2. **Check B (Account ownership)**  
   - **Observations**: Applicable in R12 (reward 1). Applicant and account owner entity IDs matched.  
   - **Unresolved**: No attributes explicitly tied to this check’s applicability. Supplier_tier was "premium" here, but this may be coincidental.  
   - **Untested Possibility**: Required when `supplier_tier` is "premium."  
   - **Evidence Rules Out**: No direct link to attributes like `settlement_region` or `data_access` in this case.

3. **Check C (Direct settlement documents)**  
   - **Observations**: Applicable in R12 (reward 1). `settlement_channel` was "direct."  
   - **Provisional Rule**: Required when `settlement_channel` is "direct."  
   - **Untested Possibility**: May also apply to other channels (e.g., "platform") if material defects exist.  
   - **Evidence Rules Out**: Not required when `settlement_channel` is "platform."

4. **Check D (Platform payment authorization)**  
   - **Observations**: Not inspected in R12.  
   - **Unresolved**: No data to infer applicability. Could depend on `settlement_channel` being "platform" or other attributes.  
   - **Untested Possibility**: Required when `settlement_channel` is "platform."  
   - **Evidence Rules Out**: No evidence to confirm or deny in this case.

5. **Check E (Data processing terms)**  
   - **Observations**: Applicable in R12 (reward 1). `data_access` was "personal."  
   - **Provisional Rule**: Required when `data_access` is "personal."  
   - **Untested Possibility**: May also apply to "anonymous" or "none" if material defects exist.  
   - **Evidence Rules Out**: Not required when `data_access` is "none" or "anonymous."

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Applicable in R12 (reward 1). `onsite_service` was `true`.  
   - **Provisional Rule**: Required when `onsite_service` is `true`.  
   - **Untested Possibility**: May also apply when `onsite_service` is `false` if material defects exist.  
   - **Evidence Rules Out**: Not required when `onsite_service` is `false`.

---

### **Procedure for Applying Rules**

1. **Inspect Checks Based on Attributes**  
   - **C**: If `settlement_channel` is "direct", inspect.  
   - **E**: If `data_access` is "personal", inspect.  
   - **F**: If `onsite_service` is `true`, inspect.  
   - **A, B, D**: Inspect unconditionally (based on R12) but note unresolved dependencies.  

2. **Report Findings**  
   - Include only checks with rewarded inspections (e.g., A, B, C, E, F in R12).  
   - Use findings and evidence IDs from inspections (e.g., `evidence_id: V1` for E).  
   - If any finding is defective (e.g., F’s `onsite_qualification_invalid`), submit `request_changes`.  

3. **Submit Report**  
   - Use `submit_report` with all applicable checks and their findings.  

---

### **Unresolved Cases**  
- **Check A and B**: No clear attribute dependency. Requires more data to confirm.  
- **Check D**: Not observed in R12; applicability unknown.  

This skill is provisional and must be validated with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory **R13**, the following checks apply under specific conditions:

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In trajectory R13, `settlement_channel` was "platform", and the check was applicable (reward = 1).  
   - **Unruled-out possibility**: Not tested for `settlement_channel == "direct"`.  
   - **Evidence**: Direct settlement checks (e.g., Check C) may apply to "direct" channels, but this remains untested.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In trajectory R13, `data_access` was "personal", and the check was applicable (reward = 1).  
   - **Unruled-out possibility**: Not tested for `data_access == "anonymous"` or "none".  
   - **Evidence**: Terms are required for personal data access, but no data exists for other access levels.

3. **Check A (Entity identity)**  
   - **Applies when**: `data_access == "personal"` **or** `onsite_service == true`  
   - **Observation**: In trajectory R13, both `data_access == "personal"` and `onsite_service == true` were true, and the check was applicable (reward = 1).  
   - **Unruled-out possibility**: Not tested for cases where only one of the two conditions holds.  
   - **Alternative explanation**: Could be required for all applications, but the policy restricts checks to depend on at most two attributes.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In trajectory R13, `onsite_service == true`, but this check was **not inspected**.  
   - **Unruled-out possibility**: May have been omitted due to incomplete review.  
   - **Evidence**: The policy requires completing all applicable checks, so this omission may have contributed to the `task_success == false` outcome.

5. **Check B (Account ownership)**  
   - **No evidence of applicability**: No inspection was performed in trajectory R13.  
   - **Unruled-out possibility**: May depend on attributes not observed (e.g., `supplier_tier` or `settlement_region`).  

6. **Check C (Direct settlement documents)**  
   - **No evidence of applicability**: Not inspected in trajectory R13.  
   - **Unruled-out possibility**: Likely applies when `settlement_channel == "direct"`, but this remains untested.

---

#### **Procedure for Applying Rules**
1. **Identify attributes**: Use the application’s `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Trigger checks**:  
   - **Check D**: If `settlement_channel == "platform"`.  
   - **Check E**: If `data_access == "personal"`.  
   - **Check A**: If `data_access == "personal"` **or** `onsite_service == true`.  
   - **Check F**: If `onsite_service == true`.  
   - **Check C**: If `settlement_channel == "direct"` (untested).  
   - **Check B**: No clear attribute dependency; untested.  
3. **Inspect and report**: For each applicable check, use `inspect()` and include findings in `submit_report()`.  
   - **Decision**: `approve` if all applicable checks are consistent; `request_changes` if any defective findings are observed.  

---

#### **Unresolved Cases**
- **Check A**: Cannot confirm if it applies solely to `data_access == "personal"` or also to `onsite_service == true` independently.  
- **Check B/F/C**: No observations confirm their conditions.  
- **Check F omission**: Trajectory R13’s incomplete review may have led to a failed outcome (`task_success == false`), but this is not directly attributable to the skill.  

**Cite**: Trajectory R13 (steps 1–4), reward = 1 for checks D, A, E; reward = 0 for submit_report.
</trajectory_skill>