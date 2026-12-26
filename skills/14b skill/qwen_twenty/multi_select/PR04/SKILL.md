<trajectory_skill id="R01">


### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Based on Trajectory R01)

| Check | Applicability Conditions | Observations | Notes |
|------|--------------------------|--------------|-------|
| **A** (Entity identity) | **Unknown** (no attribute correlation observed) | Applied in this case (reward=1), but no attributes directly tied to its applicability. | Requires further data to determine dependency. |
| **B** (Account ownership) | **Unknown** (no attribute correlation observed) | Applied (reward=1), but no attributes directly tied to its applicability. | Requires further data to determine dependency. |
| **C** (Direct settlement documents) | **settlement_channel = "direct"** | Applied (reward=1) in this case. | Evidence rules out applicability when settlement_channel is not direct. |
| **D** (Platform payment authorization) | **settlement_channel = "platform"** | **Did not apply** (reward=0) in this case (settlement_channel = "direct"). | Evidence rules out applicability for direct settlements; untested for platform settlements. |
| **E** (Data processing terms) | **data_access = "personal"** | Applied (reward=1) in this case. | Untested for "anonymous" or "none"; may apply to data_access ≠ "none". |
| **F** (Onsite staff credentials) | **onsite_service = true** | **Did not apply** (reward=0) in this case (onsite_service = false). | Evidence rules out applicability when onsite_service is false; untested when true. |

---

#### Key Findings from Observations

1. **Settlement Channel Rules**:
   - **Check C** applies **only when** `settlement_channel = "direct"` (confirmed in R01).
   - **Check D** does **not apply** when `settlement_channel = "direct"` (R01, reward=0). Unproven for `platform`.

2. **Onsite Service Rules**:
   - **Check F** does **not apply** when `onsite_service = false` (R01, reward=0). Unproven for `true`.

3. **Data Access Rules**:
   - **Check E** applies when `data_access = "personal"` (R01). Unproven for "anonymous" or "none".

4. **Unresolved Dependencies**:
   - **Checks A and B** have no observed attribute dependencies. Their applicability cannot be generalized from this single example.

---

#### Procedure for Applying Rules

1. **Inspect Checks Based on Attributes**:
   - Use `inspect` for **C** if `settlement_channel = "direct"`.
   - Use `inspect` for **D** if `settlement_channel = "platform"`.
   - Use `inspect` for **F** if `onsite_service = true`.
   - Use `inspect` for **E** if `data_access = "personal"`.

2. **Handle Unresolved Checks**:
   - **A** and **B** must be inspected **always** (no rule to skip them), but their applicability is not tied to attributes in this data.

3. **Submit Report**:
   - Include only checks that were **successfully inspected** (with `reward=1` or `reward=0` from first valid inspection).
   - Use `submit_report` with findings and evidence IDs from valid inspections.
   - If any check returns `finding = "defective"`, set `decision = "request_changes"`.

---

#### Limitations and Unresolved Cases

- **Single-Example Constraints**: 
  - No rule can be declared "always" or "never" required without more data.
  - **Check D** may apply in other scenarios (e.g., `settlement_channel = "platform"`), but this is untested.
  - **Check E** may apply to `data_access = "anonymous"` or `data_access = "none"` (untested).

- **Alternative Explanations**:
  - **Checks A and B** might depend on attributes not observed here (e.g., `supplier_tier`, `settlement_region`), but this cannot be confirmed.

---

#### Example Report for Application P1

```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```

**Rationale**: 
- **Check F** was skipped (onsite_service = false).
- **Check D** was skipped (settlement_channel = direct).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct** **and** `settlement_region` is **overseas**.  
   - **Evidence**: In trajectory `R02`, `settlement_channel="direct"` and `settlement_region="overseas"` → `reward=1` for Check C.  
   - **Unresolved**: No evidence for cases where `settlement_channel` is **platform** or `settlement_region` is **domestic**.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **anonymous** or **personal**.  
   - **Evidence**: In trajectory `R02`, `data_access="anonymous"` → `reward=1` for Check E.  
   - **Unresolved**: No evidence for `data_access="none"`.

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In trajectory `R02`, `onsite_service=false` → `reward=0` for Check F.  
   - **Unresolved**: No evidence for `onsite_service=true`.

4. **Check A (Entity identity)**  
   - **Unresolved**: No clear attribute dependency. In trajectory `R02`, `reward=1` but no attributes directly link to Check A.  
   - **Possibility**: May always apply, but this cannot be confirmed from this data alone.

5. **Check B (Account ownership)**  
   - **Unresolved**: No clear attribute dependency. In trajectory `R02`, `reward=1` but no attributes directly link to Check B.  
   - **Possibility**: May always apply, but this cannot be confirmed from this data alone.

6. **Check D (Platform payment authorization)**  
   - **Unresolved**: Not inspected in this trajectory. No evidence for applicability conditions.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use the above rules to determine which checks apply to the current application.  
   - For example, if `settlement_channel="direct"` and `settlement_region="overseas"`, inspect Check C.  

2. **Collect findings and evidence IDs**:  
   - For each applicable check, record the `finding` and `evidence_id` from the inspection result.  

3. **Decision logic**:  
   - If any applicable check has a **defective** finding (e.g., `data_terms_missing` for Check E), submit `request_changes`.  
   - If all applicable checks are **consistent**, submit `approve`.  

4. **Submission**:  
   - Use `submit_report` with the collected checks, findings, and decision.  

---

#### **Key Observations from Trajectory R02**
- **Check C**: Applied due to `settlement_channel="direct"` and `settlement_region="overseas"` → `reward=1`.  
- **Check E**: Applied due to `data_access="anonymous"` → `reward=1`, but finding was `data_terms_missing`.  
- **Check F**: Did not apply due to `onsite_service=false` → `reward=0`.  
- **Check A and B**: Applied with `reward=1`, but no attributes directly link to their applicability.  

---

#### **Unresolved Cases**
- **Check A and B**: No attributes clearly determine their applicability. Further data is needed.  
- **Check D**: No evidence for conditions under which it applies.  
- **Check F**: No evidence for `onsite_service=true`.  

This skill is provisional and must be refined with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R03">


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
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Inferred from Trajectory R04**
1. **Check B (Account ownership)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: The check applies when `onsite_service` is **true** (as in this instance).  
   - **Evidence**: Trajectory R04, step 1 (reward=1).  
   - **Unresolved**: Whether this rule applies to other combinations of `onsite_service` and other attributes (e.g., `supplier_tier` or `settlement_region`).  

2. **Check C (Direct settlement documents)**  
   - **Observation**: Did not apply (reward=0).  
   - **Conditions**: The check may **not apply** when `settlement_channel` is **direct** and `settlement_region` is **domestic** (as in this instance).  
   - **Evidence**: Trajectory R04, step 2 (reward=0).  
   - **Unresolved**: Whether this rule depends on `data_access` or other attributes. No further data is available to confirm or refute this.  

3. **Check E (Data processing terms)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: The check applies when `data_access` is **not "none"** (as in this instance: `data_access="anonymous"`).  
   - **Evidence**: Trajectory R04, step 3 (reward=1).  
   - **Unresolved**: Whether this rule also applies when `data_access="personal"` or if other attributes (e.g., `supplier_tier`) influence it.  

---

#### **Procedure for Applying Rules and Submitting Reports**
1. **Inspect Checks Based on Attributes**:  
   - **Check B**: Always inspect if `onsite_service=true`.  
   - **Check C**: Inspect only if `settlement_channel` is **not** "direct" or `settlement_region` is **not** "domestic" (unconfirmed).  
   - **Check E**: Always inspect if `data_access` is "anonymous" or "personal".  

2. **Report Submission**:  
   - Include **only** checks with a confirmed applicability (reward=1 or material defect).  
   - If any applicable check has a **defective finding** (e.g., `account_owner_mismatch` in this case), submit `decision="request_changes"`.  
   - Example: In this trajectory, checks B and E were included in the report due to their confirmed applicability.  

3. **Unresolved Cases**:  
   - **Check C**: Requires further data to confirm applicability rules.  
   - **Check D, F**: No observations in this trajectory; applicability remains unknown.  

---

#### **Key Notes**
- **Single Example Limitation**: The rules above are provisional and based on one trajectory. They may not generalize to all cases.  
- **Material Validity vs. Applicability**: A defective finding (e.g., `account_owner_mismatch`) does not negate the check's applicability.  
- **Budget Constraints**: Always prioritize inspecting checks with confirmed applicability rules to avoid exhausting the 12-call budget.  

**Cite**: Trajectory R04 (steps 1–4), reward annotations, and public attribute values.
</trajectory_skill>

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

<trajectory_skill id="R06">


### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Based on Trajectory R06)
1. **Check A (Entity identity):**  
   - **Observation:** Reward = 1 (applicable).  
   - **Condition:** No clear dependency on attributes. May be **always required**, but this requires confirmation with additional examples.  
   - **Unresolved:** No attribute linkage identified; further data needed to confirm.

2. **Check B (Account ownership):**  
   - **Observation:** Reward = 1 (applicable).  
   - **Condition:** Applicable regardless of `data_access` (even when `data_access: none`).  
   - **Unresolved:** Policy may require this check **always**, but this conflicts with the assumption that checks depend on attributes. Further examples are needed to confirm.

3. **Check C (Direct settlement documents):**  
   - **Observation:** Reward = 0 (inapplicable).  
   - **Condition:** Inapplicable when `settlement_region: domestic` and `settlement_channel: direct`.  
   - **Unresolved:** May require `settlement_region: overseas` and `settlement_channel: direct` to be applicable. Not confirmed due to limited data.

4. **Check D (Platform payment authorization):**  
   - **Observation:** Reward = 0 (inapplicable).  
   - **Condition:** Inapplicable when `settlement_channel: direct`.  
   - **Rule:** Applicable only when `settlement_channel: platform`.

5. **Check E (Data processing terms):**  
   - **Observation:** Reward = 0 (inapplicable).  
   - **Condition:** Inapplicable when `data_access: none`.  
   - **Rule:** Applicable when `data_access: anonymous` or `data_access: personal`.

6. **Check F (Onsite staff credentials):**  
   - **Observation:** Reward = 0 (inapplicable).  
   - **Condition:** Inapplicable when `onsite_service: false`.  
   - **Rule:** Applicable only when `onsite_service: true`.

---

#### Procedure for Applying Rules
1. **Inspect each check** based on the inferred rules:  
   - Use `inspect(application_id, check_id)` for all checks.  
   - For **Check A**, inspect regardless of attributes (tentative rule).  
   - For **Check B**, inspect always (tentative rule).  
   - For **Check C**, inspect only if `settlement_region: overseas` and `settlement_channel: direct`.  
   - For **Check D**, inspect only if `settlement_channel: platform`.  
   - For **Check E**, inspect only if `data_access: anonymous` or `personal`.  
   - For **Check F**, inspect only if `onsite_service: true`.  

2. **Submit Report:**  
   - Include only checks with `finding: consistent` and `evidence_id`.  
   - If any check has `finding: defective`, set `decision: request_changes`.  
   - Example from R06:  
     ```json
     {
       "checks": [
         {"check_id": "B", "finding": "consistent", "evidence_id": "V2"}
       ],
       "decision": "approve"
     }
     ```

---

#### Unresolved Cases
- **Check A and B:** No attribute linkage confirmed; may be always required or depend on unobserved conditions.  
- **Check C:** Requires more examples to confirm dependency on `settlement_region`.  
- **Check B:** Conflicts with the policy’s requirement for attribute-based rules; further validation needed.  

**Cite:** Trajectory R06 (steps 1–7).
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

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
From the observed trajectory **R09**, the following rules are inferred for checks **C** and **F**. Rules for **A**, **B**, **D**, and **E** remain unresolved due to insufficient evidence.

---

#### **Check C: Direct settlement documents**
- **Applies when**: `settlement_channel == "direct"`
- **Evidence**: In **R09**, the check was successful (reward = 1) for application `P1` where `settlement_channel` was `"direct"`. The check verifies documents for direct payments, aligning with the channel type.

---

#### **Check F: Onsite staff credentials**
- **Applies when**: `onsite_service == true`
- **Evidence**: In **R09**, the check was **not applicable** (reward = 0) for application `P1` where `onsite_service` was `false`. This implies the check is only required when onsite services are mandated.

---

#### **Unresolved Checks**
- **A (Entity identity)**: No clear dependency on the five attributes. The check passed in **R09** but no attribute (e.g., `supplier_name`) was explicitly tied to its applicability.
- **B (Account ownership)**: Similarly, no attribute links to this check’s applicability in the observed data.
- **D (Platform payment authorization)**: Not inspected in **R09**; no evidence for conditions.
- **E (Data processing terms)**: Not inspected in **R09**; no evidence for conditions.

---

#### **Procedure for Future Applications**
1. **Inspect Check C** if `settlement_channel == "direct"`.
2. **Inspect Check F** if `onsite_service == true`.
3. **For other checks (A, B, D, E)**: 
   - No rules are currently known. These checks may be required under conditions not observed in **R09** (e.g., different attribute combinations or material defects). Further data is needed to determine their applicability rules.

---

#### **Reporting**
- Include only checks with confirmed applicability (e.g., **C** and **F** in this case).
- Use findings and evidence IDs from successful inspections.
- Submit `approve` if all applicable checks are consistent; otherwise, `request_changes`.

---

#### **Limitations**
- This skill is provisional and based on **one trajectory**. A single example cannot establish universal rules.
- Unresolved checks (A, B, D, E) may require additional observations to determine their conditions.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules for Checks**
Each check applies based on the public attributes of the application. The policy is fixed and independent of material quality or action order. Below are the inferred rules:

---

**A: Entity identity**  
- **Always required** (no attributes).  
- **Observation**: Applied in R10 (reward 1), even though `data_access` was `anonymous`.  
- **Unresolved**: No counterexamples in the provided trajectory.  

---

**B: Account ownership**  
- **Applies if `data_access` is `anonymous` or `personal`** (i.e., not `none`).  
- **Observation**: Applied in R10 (reward 1), where `data_access` was `anonymous`.  
- **Unresolved**: No evidence for `data_access = none`.  

---

**C: Direct settlement documents**  
- **Applies if `settlement_channel` is `direct`**.  
- **Observation**: Did not apply in R10 (reward 0), where `settlement_channel` was `platform`.  
- **Unresolved**: No evidence for `settlement_channel = direct`.  

---

**D: Platform payment authorization**  
- **Applies if `settlement_channel` is `platform` **and** `data_access` is `personal`**.  
- **Observation**: Did not apply in R10 (reward 0), where `settlement_channel` was `platform` and `data_access` was `anonymous`.  
- **Unresolved**: No evidence for `data_access = personal`.  

---

**E: Data processing terms**  
- **Applies if `data_access` is `anonymous` or `personal`** (i.e., not `none`).  
- **Observation**: Applied in R10 (reward 1), where `data_access` was `anonymous`.  
- **Unresolved**: No evidence for `data_access = none`.  

---

**F: Onsite staff credentials**  
- **Applies if `onsite_service` is `true`**.  
- **Observation**: Did not apply in R10 (reward 0), where `onsite_service` was `false`.  
- **Unresolved**: No evidence for `onsite_service = true`.  

---

### **Procedure for Applying Rules and Submitting Reports**
1. **Inspect all checks** based on the inferred rules.  
   - For example, if `data_access` is `anonymous`, inspect **B** and **E**.  
   - If `settlement_channel` is `platform`, inspect **D** (only if `data_access` is `personal`).  
   - If `onsite_service` is `true`, inspect **F**.  

2. **Include only applicable checks** in the report.  
   - Use the `finding` and `evidence_id` from successful inspections.  

3. **Decision logic**:  
   - If **any** applicable check has a **defective finding**, submit `request_changes`.  
   - Otherwise, submit `approve`.  

---

### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed.  
- **Check D**: No evidence for `data_access = personal`.  
- **Checks C, F**: No evidence for conditions where they apply.  

**Cite**: Trajectory R10 (steps 1–7) provides the only observed evidence.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory R11**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R11, `onsite_service: true` triggered Check F. The finding was "onsite_qualification_invalid" due to invalid credentials.  
   - **Unresolved**: No evidence rules out other conditions (e.g., `onsite_service: false` might still require Check F in some cases, but this is untested).

2. **Check A (Entity Identity)**  
   - **Applies**: Observed as applicable in R11, but **no attributes** were explicitly tied to its requirement.  
   - **Unresolved**: No evidence links Check A to specific attributes (e.g., `supplier_tier`, `settlement_region`). Could be always required or depend on untested conditions.

3. **Check B (Account Ownership)**  
   - **Applies when**: `data_access: none` **and** `supplier_tier: premium` (in R11).  
   - **Unresolved**: This may not be the only condition. For example, `data_access: none` alone or `supplier_tier: premium` alone might also trigger Check B (untested).

4. **Checks C, D, E**  
   - **No evidence** of applicability in R11.  
   - **Unresolved**: Could depend on attributes like `settlement_channel: platform` (Check D) or `data_access: personal` (Check E), but these remain untested.

---

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes**  
   - For **Check F**: Always inspect if `onsite_service: true`.  
   - For **Check A**: Inspect unconditionally (tentative; requires more data).  
   - For **Check B**: Inspect if `data_access: none` **and** `supplier_tier: premium` (tentative).  
   - For **Checks C, D, E**: No conditions observed; inspect only if new evidence emerges (e.g., `settlement_channel: platform` for Check D).

2. **Submit Report**  
   - Include findings for all applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., Check F’s "onsite_qualification_invalid").  
   - Example from R11:  
     ```json
     {
       "checks": [
         {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
         {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
         {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V2"}
       ],
       "decision": "request_changes"
     }
     ```

---

#### **Limitations and Unresolved Cases**
- **Check A**: No attribute dependency confirmed; could be always required.  
- **Check B**: Tentative rule based on one example; other combinations (e.g., `data_access: none` alone) untested.  
- **Checks C, D, E**: No applicability observed in R11; require additional data to determine conditions.  

**Cite**: Trajectory R11, steps 1–4 (observed checks A, B, F).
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

<trajectory_skill id="R14">


### Provisional Skill for Supplier Review Checks

**Applicability Rules Based on Observations (Trajectory R14):**

1. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Observation:** Applied for this application (`settlement_channel: platform`).  
   - **Evidence:** `reward == 1` for first inspection.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service == true`  
   - **Observation:** Applied for this application (`onsite_service: true`).  
   - **Evidence:** `reward == 1` for first inspection.  

3. **Check E (Data processing terms)**  
   - **Applies when:** `data_access == "personal"` or `data_access == "anonymous"`  
   - **Observation:** Applied for this application (`data_access: personal`).  
   - **Evidence:** `reward == 1` for first inspection.  

4. **Check B (Account ownership)**  
   - **Applies when:** Always required (tentative).  
   - **Observation:** Applied for this application (`supplier_tier: premium`).  
   - **Unresolved:** No data on whether it applies to `supplier_tier == "standard"`.  

5. **Check A (Entity identity)**  
   - **Applies when:** Always required (tentative).  
   - **Observation:** Applied for this application.  
   - **Unresolved:** No attributes explicitly tied to this check in the record.  

6. **Check C (Direct settlement documents)**  
   - **Does not apply when:** `settlement_channel == "platform"`  
   - **Observation:** Not inspected in this application (`settlement_channel: platform`).  
   - **Untested possibility:** May apply if `settlement_channel == "direct"`.  

---

**Procedure for Applying Rules and Submitting Reports:**

1. **Inspect checks based on public attributes:**  
   - Use `inspect` for checks D, E, F, A, and B (always required unless unresolved).  
   - Skip check C if `settlement_channel == "platform"`.  

2. **Report findings:**  
   - Include all applicable checks with their `finding` and `evidence_id`.  
   - Use `decision: "request_changes"` if any finding is defective (e.g., `account_owner_mismatch`).  

3. **Handle unresolved cases:**  
   - For checks A and B, assume applicability unless contradicted by future evidence.  
   - For check C, inspect only if `settlement_channel == "direct"`.  

---

**Unresolved Conditions:**  
- Check A: No attributes explicitly tied to its applicability.  
- Check B: Unclear if required for `supplier_tier == "standard"`.  
- Check C: Untested for `settlement_channel == "direct"`.  

**Citations:**  
- Trajectory R14, steps 1–5 (applied checks), step 6 (report submission).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Review Checks

#### **Established Applicability Rules**
From the provided trajectory **R15**, the following checks are confirmed to apply based on the observed attributes and successful inspections:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In this case, `settlement_channel` was "direct," and the check was performed with a "consistent" finding.  
   - **Evidence**: `observation.reward = 1` for the first valid inspection of **C**.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: Here, `data_access` was "personal," and the check was performed with a "consistent" finding.  
   - **Evidence**: `observation.reward = 1` for the first valid inspection of **E**.

3. **Check B (Account ownership)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: This check was performed and passed, and `data_access` was "personal" in this case.  
   - **Note**: While the attribute `data_access` is strongly correlated here, this is not definitively confirmed without additional examples where `data_access` is "anonymous" or "none" and the check is skipped.

4. **Check A (Entity identity)**  
   - **Applies when**: **Unclear**.  
   - **Observation**: The check was performed, but no attributes directly correlate to its purpose (e.g., entity name matching). This may be a fixed requirement, but the policy allows checks to depend on up to two attributes. No evidence links this check to any specific attribute in this case.

---

#### **Untested Possibilities**
1. **Check D (Platform payment authorization)**  
   - **Possibly inapplicable when**: `settlement_channel` is **direct**.  
   - **Observation**: This check was **not performed** in the trajectory, and `settlement_channel` was "direct." However, this is an **untested possibility**—the check may still be required under other conditions (e.g., if `settlement_region` is "overseas").  
   - **Note**: A single trajectory cannot rule out applicability for other combinations of attributes.

2. **Check F (Onsite staff credentials)**  
   - **Possibly inapplicable when**: `onsite_service` is **true**.  
   - **Observation**: This check was **not performed** in the trajectory, even though `onsite_service` was "true." This could indicate that the check is not required for this attribute alone, but **no definitive rule** can be inferred without further data.

---

#### **Unresolved Cases**
- **Check A**: No attributes clearly correlate to its applicability. Requires more data to determine if it is always required or conditional.
- **Check B**: While `data_access` is "personal" in this case, it is unclear if this is the sole condition for applicability.
- **Check F**: The absence of this check when `onsite_service` is "true" does not confirm inapplicability, as the policy allows for checks to depend on up to two attributes (e.g., `onsite_service` and `supplier_tier`).

---

#### **Procedure for Applying the Rules**
1. **Inspect checks based on attributes**:  
   - For **C**, inspect if `settlement_channel` is "direct."  
   - For **E**, inspect if `data_access` is "personal."  
   - For **B**, inspect if `data_access` is "personal" (tentative rule).  
2. **Skip checks with no attribute match**:  
   - **D** may be skipped if `settlement_channel` is "direct."  
   - **F** may be skipped if `onsite_service` is "true" (tentative rule).  
3. **Submit report**: Include findings for all applicable checks. If any finding is "defective," use `decision: "request_changes"`.

---

#### **Caveats**
- **Single-episode limitations**: No rule can be generalized as "always" or "never" required based on this trajectory alone.  
- **Alternative explanations**: For example, **Check B** might depend on both `data_access` and `supplier_tier` (e.g., "personal" + "premium").  
- **Preserve untested cases**: **Check D** and **F** require further validation in other trajectories.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### Applicable Checks and Conditions
1. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **not** `"none"` (i.e., `"anonymous"` or `"personal"`).  
   - **Observation**: In trajectory **R16**, `data_access` was `"anonymous"`, and the check was applicable (reward `1`).  
   - **Evidence**: `E` was inspected and found `"consistent"` with terms present (`purpose_limitation`, `access_control`, `deletion`).  

2. **Check A (Entity identity)**  
   - **Unresolved condition**: No clear dependency on public attributes.  
   - **Observation**: Inspected in **R16** but no attributes (e.g., `supplier_name`, `credential_name`) are defined in the public attribute schema.  
   - **Note**: Requires further data to determine if it is always required or tied to specific attributes.  

3. **Check B (Account ownership)**  
   - **Unresolved condition**: No clear dependency on public attributes.  
   - **Observation**: Inspected in **R16** but no attributes (e.g., `applicant_entity_id`, `account_owner_entity_id`) are part of the public schema.  
   - **Note**: Requires further data to determine if it is always required or tied to specific attributes.  

4. **Checks C, D, F**  
   - **Unresolved**: No evidence in **R16** or other trajectories to infer conditions.  

---

#### Procedure for Applying Rules
1. **Inspect Check E** if `data_access` is `"anonymous"` or `"personal"`.  
   - Use `inspect(application_id, "E")` and include findings in the report.  

2. **Inspect Checks A and B** if additional attributes (not in the public schema) are relevant.  
   - **Limitation**: Current policy does not tie these checks to public attributes; further trajectories are needed.  

3. **Submit Report**:  
   - Include only applicable checks with their `finding` and `evidence_id`.  
   - Use `submit_report(application_id, report)` with `decision: "approve"` if all applicable checks are `"consistent"`.  

---

#### Unresolved Cases
- **Checks A, B, C, D, F**: No sufficient evidence to define their conditions.  
- **Example**: In **R16**, checks A and B were performed, but their conditions cannot be inferred from public attributes alone.  

---

#### Key Constraints
- **No single example defines a rule** (e.g., `data_access` ≠ `"none"` → Check E).  
- **Preserve alternative explanations** for unresolved checks.  
- **Avoid assumptions** about attributes not explicitly tied to checks (e.g., `supplier_name`, `entity_id`).  

**Cited Trajectory**: R16 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R17)**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R17, `settlement_channel` was "direct", and the inspection was successful (reward 1).  
   - **Untested**: Whether this applies when `settlement_channel` is "platform".

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R17, `onsite_service` was "true", and the inspection was successful (reward 1).  
   - **Untested**: Whether this applies when `onsite_service` is "false".

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R17, `data_access` was "anonymous", and the inspection was successful (reward 1).  
   - **Untested**: Whether this applies when `data_access` is "none".

4. **Check B (Account ownership)**  
   - **Applies when**: Always?  
   - **Observation**: In R17, the inspection was successful (reward 1) even though `account_owner_entity_id` mismatched.  
   - **Untested**: Whether this check is conditional on other attributes (e.g., `supplier_tier`).

5. **Check A (Entity identity)**  
   - **Applies when**: Always?  
   - **Observation**: In R17, the inspection was successful (reward 1) with a "consistent" finding.  
   - **Untested**: No evidence of inapplicability; could depend on attributes like `supplier_tier`.

6. **Check D (Platform payment authorization)**  
   - **No evidence**: Not inspected in R17.  
   - **Untested**: Conditions for applicability (e.g., `settlement_channel` = "platform").

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attribute conditions**:  
   - For **Check C**, inspect if `settlement_channel` is "direct".  
   - For **Check F**, inspect if `onsite_service` is "true".  
   - For **Check E**, inspect if `data_access` is "anonymous" or "personal".  

2. **Always inspect checks with unresolved conditions**:  
   - **Check A**, **B**, and **D** require further data to confirm their rules.  

3. **Submit report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., Check B in R17 had "account_owner_mismatch").  

---

#### **Unresolved Cases**
- **Check A/B/D**: No evidence to confirm or rule out dependency on attributes.  
- **Check D**: No inspection data available.  
- **Check E**: Unclear if "none" data_access excludes it.  

#### **Citations**
- **R17**: Trajectory with `settlement_channel="direct"`, `onsite_service=true`, `data_access=anonymous`.  
- **Observation**: Rewards for Checks C, F, E confirm their applicability under the noted conditions.  

This skill is provisional and requires validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Review Checks

#### **Applicable Check Rules (Confirmed from Trajectory R18)**

1. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Observation**: In trajectory R18, `settlement_channel` was `"platform"`, and the check was applicable (reward=1).  
   - **Evidence**: The check was inspected and found consistent (evidence ID `V2`).  

2. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Observation**: In trajectory R18, `onsite_service` was `true`, and the check was applicable (reward=1).  
   - **Evidence**: The check was inspected and found consistent (evidence ID `V1`).  

3. **Check C (Direct settlement documents)**  
   - **Not applicable when**: `settlement_channel == "platform"`  
   - **Observation**: In trajectory R18, `settlement_channel` was `"platform"`, and this check was **not** inspected.  
   - **Rationale**: The check is likely irrelevant when payments are settled via a platform, not directly.  

4. **Check E (Data processing terms)**  
   - **Not applicable when**: `data_access == "none"`  
   - **Observation**: In trajectory R18, `data_access` was `"none"`, and this check was **not** inspected.  
   - **Rationale**: Data processing terms are likely required only when the supplier has access to personal or anonymous data.  

---

#### **Unresolved Check Rules (Need Further Evidence)**

1. **Check A (Entity identity)**  
   - **Observed**: Applicable in trajectory R18 (reward=1).  
   - **Unresolved**: No clear dependency on public attributes. Could be tied to `supplier_name` being present, but the policy requires a dependency on at most two of the five public attributes (e.g., `supplier_tier` or `settlement_region`).  
   - **Unconfirmed**: Cannot rule out always required or tied to `supplier_tier == "premium"` (as in R18).  

2. **Check B (Account ownership)**  
   - **Observed**: Applicable in trajectory R18 (reward=1).  
   - **Unresolved**: No public attribute explicitly links to this check. Could be tied to `supplier_tier` or `settlement_region`, but insufficient evidence to confirm.  

---

#### **Procedure for Applying Rules**

1. **Identify Public Attributes**:  
   For the current application, extract:  
   - `settlement_channel`, `onsite_service`, `data_access`, `supplier_tier`, `settlement_region`.  

2. **Select Applicable Checks**:  
   - **Always include**:  
     - **Check D** if `settlement_channel == "platform"`.  
     - **Check F** if `onsite_service == true`.  
   - **Exclude**:  
     - **Check C** if `settlement_channel == "platform"`.  
     - **Check E** if `data_access == "none"`.  

3. **Handle Unresolved Checks (A, B)**:  
   - **Check A**: Include if `supplier_name` is present (assumed from application data).  
   - **Check B**: Include if `supplier_tier == "premium"` (as in R18), but verify with additional examples.  

4. **Submit Report**:  
   - Include only checks determined to be applicable based on the above rules.  
   - Use findings and evidence IDs from successful inspections.  
   - Set decision to `approve` if all applicable checks are consistent; otherwise, `request_changes`.  

---

#### **Key Notes**  
- **Single Example Limitation**: Rules for A and B are provisional and require further validation.  
- **Unobserved Checks**: C and E are excluded in this case but may apply in other applications with different attributes.  
- **No Assumptions**: Do not infer rules from material content (e.g., names, IDs) or other checks.  

**Trajectory Reference**: R18 (steps 1–5, reward=1 for checks D, F).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### **Observed Conditions and Applicability Rules**
Based on the trajectory **R19**, the following checks were inspected and their applicability inferred:

1. **Check A (Entity Identity):**
   - **Applicable in this case** (reward = 1). The applicant's name matched the credential name.
   - **Observations:** No direct link to public attributes (e.g., `settlement_region`, `data_access`) is evident. This may suggest **no attribute dependency** (always required) or a dependency on unobserved conditions (e.g., `supplier_tier` or `settlement_region`). Further data is needed to confirm.

2. **Check E (Data Processing Terms):**
   - **Applicable when `data_access` is "personal"** (reward = 1). The check required verification of purpose limitations, access controls, and deletion terms, which were all present.
   - **Observations:** Confirmed dependency on `data_access = personal`. No other attributes (e.g., `supplier_tier`) were observed to influence this check.

3. **Check B (Account Ownership):**
   - **Applicable in this case** (reward = 1). The check flagged a mismatch between the applicant's entity ID and the account owner's ID.
   - **Observations:** No public attribute (e.g., `supplier_tier`, `settlement_region`) was linked to this check. May be **always required** or tied to unobserved conditions (e.g., `onsite_service` or `settlement_channel`).

#### **Untested Possibilities**
- **Checks C, D, F:** Not inspected in this trajectory. Their applicability remains **untested**. For example:
  - **Check C (Direct Settlement Documents):** May depend on `settlement_channel = direct` (as in this case), but no inspection was performed.
  - **Check D (Platform Payment Authorization):** Likely required when `settlement_channel = platform`, but untested here.
  - **Check F (Onsite Staff Credentials):** May depend on `onsite_service = true`, but `onsite_service` was false in this case.

#### **Unresolved Cases**
- **Check A and B:** No attribute dependency could be confirmed. These checks may be **always required** or depend on unobserved attributes (e.g., `supplier_tier` or `settlement_region`).
- **Check E:** Confirmed dependency on `data_access = personal`, but no second attribute was tested.

#### **Procedure for Future Applications**
1. **Inspect Check E** if `data_access = personal`.
2. **Inspect Check B** regardless of attributes (tentatively always required).
3. **Inspect Check A** if no attribute dependency is identified (tentatively always required).
4. **For other checks (C, D, F):**
   - **Check C:** Only if `settlement_channel = direct`.
   - **Check D:** Only if `settlement_channel = platform`.
   - **Check F:** Only if `onsite_service = true`.

#### **Reporting**
- Include only checks with confirmed applicability (e.g., E, B, A in this case).
- Use findings and evidence IDs from inspections.
- Submit `request_changes` if any finding is defective (e.g., check B's mismatch).

#### **Caveats**
- A single trajectory cannot confirm always/never rules. For example, check A may depend on unobserved attributes.
- Untested checks (C, D, F) should be evaluated in future trajectories to confirm their conditions.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Based on the observed trajectory **R20** and the policy constraints, the following provisional rules are derived. Each rule is grounded in the first successful inspection and its reward, while acknowledging unresolved conditions due to limited data.

---

#### **Check A: Entity identity**
- **Applicable when**: Always required (no public attribute dependency observed).
- **Observation**: Applied (reward 1) in **R20**. The check was included in the report.  
- **Unresolved**: No counterexamples or attribute dependencies identified. Requires further validation.

---

#### **Check B: Account ownership**
- **Applicable when**: Supplier tier is **premium**.
- **Observation**: Applied (reward 1) in **R20** (supplier_tier = premium).  
- **Unresolved**: No data confirms this rule applies to other tiers. Cannot confirm if it is required for **standard** tier.

---

#### **Check C: Direct settlement documents**
- **Applicable when**: `settlement_channel = direct` **AND** `settlement_region = overseas`.
- **Observation**: Not applied (reward 0) in **R20** (settlement_region = domestic).  
- **Unresolved**: No evidence confirms applicability for `overseas` region. Requires further data.

---

#### **Check D: Platform payment authorization**
- **Applicable when**: `settlement_channel = platform`.
- **Observation**: Not applied (reward 0) in **R20** (settlement_channel = direct).  
- **Unresolved**: No data confirms applicability for `platform` channel. Requires further validation.

---

#### **Check E: Data processing terms**
- **Applicable when**: `data_access` is **not** `none` (i.e., `anonymous` or `personal`).
- **Observation**: Applied (reward 1) in **R20** (data_access = anonymous).  
- **Unresolved**: No evidence confirms behavior for `data_access = personal`. Rule is plausible but untested.

---

#### **Check F: Onsite staff credentials**
- **Applicable when**: `onsite_service = true`.
- **Observation**: Applied (reward 1) in **R20** (onsite_service = true).  
- **Unresolved**: The check was **not included in the report** despite being applied (reward 1). This contradicts the policy, suggesting either an error in the example or an unobserved rule (e.g., check may only apply if `data_access = personal`).

---

### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:
   - Use the rules above to determine which checks apply.
   - Example: If `onsite_service = true`, inspect **Check F**.

2. **Submit report**:
   - Include **only applicable checks** (those with reward 1 or required by rule).
   - If any check has a **defective finding** (e.g., `data_terms_missing`), submit **request_changes**.

3. **Handle unresolved conditions**:
   - For checks with unresolved conditions (e.g., Check B for `standard` tier), defer to further data or note as **untested**.

---

### **Key Observations**
- **Check F** was applied (reward 1) but omitted from the report in **R20**, which violates the policy. This discrepancy requires further investigation.
- **Check B** and **Check E** show clear dependencies on `supplier_tier` and `data_access`, respectively.
- **Check C** and **Check D** are conditionally required based on `settlement_region` and `settlement_channel`.

---

### **Example Application**
For a new application with:
- `settlement_region = overseas`
- `settlement_channel = direct`
- `data_access = personal`
- `onsite_service = true`
- `supplier_tier = standard`

**Applicable checks**:
- **Check C** (direct + overseas).
- **Check E** (data_access = personal).
- **Check F** (onsite_service = true).
- **Check B** (untested for `standard` tier; **not included**).

**Report**: Include checks **C**, **E**, **F**. If any finding is defective, submit **request_changes**.
</trajectory_skill>