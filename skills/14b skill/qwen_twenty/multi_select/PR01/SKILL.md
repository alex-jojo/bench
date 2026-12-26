<trajectory_skill id="R01">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Based on the observations from trajectory **R01**, the following rules govern check applicability:

1. **Check A (Entity identity)**  
   - **Observation**: Applicable (reward 1).  
   - **Evidence**: Applicant name matched credential name.  
   - **Unresolved**: No clear attribute dependency. Cannot confirm if always required or conditional on other factors (e.g., `supplier_tier` or `data_access`).  

2. **Check B (Account ownership)**  
   - **Observation**: Applicable (reward 1).  
   - **Evidence**: Applicant and account owner entity IDs matched.  
   - **Unresolved**: No attribute dependency identified. Cannot confirm if always required or conditional on factors like `data_access` or `supplier_tier`.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Applicable (reward 1).  
   - **Rule**: Required when `settlement_channel` is **direct**.  
   - **Evidence**: `settlement_channel` was "direct" in this case.  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Not applicable (reward 0).  
   - **Rule**: Required when `settlement_channel` is **platform**.  
   - **Evidence**: `settlement_channel` was "direct", so this check was not required.  

5. **Check E (Data processing terms)**  
   - **Observation**: Applicable (reward 1).  
   - **Rule**: Required when `data_access` is **personal** or **anonymous**.  
   - **Evidence**: `data_access` was "personal", and terms were present.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applicable (reward 1).  
   - **Rule**: Required when `onsite_service` is **true**.  
   - **Evidence**: `onsite_service` was "true", and staff credentials were valid.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `inspect` for checks tied to specific attributes (C, D, E, F).  
   - Example: If `settlement_channel` is "direct", inspect **C**; if `onsite_service` is "true", inspect **F**.  

2. **Handle unresolved checks (A, B)**:  
   - Always inspect **A** and **B** unless evidence rules them out.  
   - Example: In this case, both checks were applicable, but their conditions are not yet clear.  

3. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., C, E, F).  
   - If **A** or **B** are defective, use `request_changes` (e.g., if entity IDs mismatch in **B**).  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed.  
- **Check B**: No attribute dependency confirmed.  
- **Check D**: Not applicable in this case, but requires further testing when `settlement_channel` is "platform".  

#### **Citations**
- Trajectory **R01**:  
  - Check C: Step 2 (reward 1), `settlement_channel` = "direct".  
  - Check F: Step 1 (reward 1), `onsite_service` = "true".  
  - Check E: Step 5 (reward 1), `data_access` = "personal".  
  - Check D: Step 6 (reward 0), `settlement_channel` = "direct".  

This skill preserves alternative explanations for unresolved checks and aligns with the policy of using attributes to determine applicability.
</trajectory_skill>

<trajectory_skill id="R02">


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
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Confirmed Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In trajectory `R03`, `settlement_channel` was **platform**, and the first inspection of check C returned a **reward of 0**, indicating it does not apply. This aligns with the rule that check C is only required for direct settlements.  
   - **Evidence ID:** `V1` (from `R03`, step 1).

2. **Check A (Entity identity)**  
   - **Observation:** In `R03`, check A was applied and returned a **reward of 1**, but no attributes directly correlate to its applicability (e.g., `supplier_name` is not a public attribute).  
   - **Unresolved:** The rule for check A is not yet determined. It may apply universally or depend on attributes like `data_access` or `supplier_tier`, but this requires further data.

3. **Check B (Account ownership)**  
   - **Observation:** In `R03`, check B was applied and returned a **reward of 1**. However, the public attributes do not include `entity_id` values, so its applicability condition is unclear.  
   - **Unresolved:** The rule for check B is not yet determined. It may apply universally or depend on attributes like `supplier_tier` or `data_access`, but this requires further data.

---

#### **Unresolved Cases**
- **Checks D, E, F:** No inspections were performed in `R03`, so their applicability rules are unknown.  
  - **Check D (Platform payment authorization):** Likely tied to `settlement_channel` being **platform**, but this is speculative.  
  - **Check E (Data processing terms):** May depend on `data_access` (e.g., required for `personal` access).  
  - **Check F (Onsite staff credentials):** Likely tied to `onsite_service` being **true**, but this is unverified.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on confirmed rules:**  
   - Use `inspect(P1, C)` only if `settlement_channel` is **direct**.  
2. **For unresolved checks (A, B, D, E, F):**  
   - Perform inspections and document findings. Use rewards and evidence to infer rules in future trajectories.  
3. **Submit report:**  
   - Include only checks with confirmed applicability (e.g., check C in this case) and their findings.  
   - If any applicable check has a **defective finding**, use `decision: request_changes`.  

---

#### **Caveats**
- A single trajectory cannot establish universal rules. For example, check A and B may apply universally, but this requires validation across multiple applications.  
- Avoid assuming rules based on attribute names (e.g., `data_access` ≠ requirement for check E).  
- Use `inspect` calls to gather evidence for unresolved checks in future tasks.  

**Cited Trajectory:** `R03` (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### **Observed Applicability Rules**
Based on trajectory **R04** (application `P1` with attributes: `settlement_region=overseas`, `settlement_channel=direct`, `data_access=none`, `onsite_service=true`, `supplier_tier=standard`), the following checks were confirmed applicable with **reward=1** during their first valid inspection:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel=direct`  
   - **Evidence**: Inspected successfully with `finding=consistent` and `evidence_id=V1`.  
   - **Observation**: The check is triggered by the `settlement_channel` attribute being "direct".

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service=true`  
   - **Evidence**: Inspected successfully with `finding=consistent` and `evidence_id=V3`.  
   - **Observation**: The check is triggered by the `onsite_service` attribute being "true".

3. **Check A (Entity identity)**  
   - **Applies when**: **Unresolved**.  
   - **Observation**: The check was applicable in this case (reward=1), but no attributes were explicitly tied to its requirement. It may depend on other factors (e.g., credential validity, entity ID matching) not captured by the public attributes. Further data is needed.

---

#### **Untested Possibilities**
- **Check B (Account ownership)**: Not inspected in this trajectory. Could depend on `supplier_tier` or `data_access`, but no evidence is available.  
- **Check D (Platform payment authorization)**: Not inspected. May relate to `settlement_channel=platform` or `supplier_tier`, but this case used `settlement_channel=direct`.  
- **Check E (Data processing terms)**: Not inspected. Could depend on `data_access=personal` or `supplier_tier`, but this case had `data_access=none`.

---

#### **Evidence-Ruled-Out Scenarios**
- **Check B, D, E**: No evidence from this trajectory indicates they are required for the given attributes. However, this does not rule out their applicability in other cases with different attribute combinations (e.g., `settlement_channel=platform`, `data_access=personal`).

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - If `settlement_channel=direct`, inspect **Check C**.  
   - If `onsite_service=true`, inspect **Check F**.  
   - For other checks (A, B, D, E), inspect only if attributes suggest relevance (e.g., `data_access=personal` for E, `supplier_tier=premium` for B/D).  

2. **Report only applicable checks**:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `decision=approve` if all applicable checks are consistent; `request_changes` if any defective findings are present.  

3. **Reserve calls**: Ensure at least one call remains for final submission.

---

#### **Unresolved Conditions**
- **Check A**: Requires further data to determine dependency on public attributes.  
- **Checks B, D, E**: Need additional trajectories to infer conditions.  

**Cite**: Trajectory **R04**, steps 1 (C), 2 (A), 3 (F).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Review Policy (Instance PR01_multi_v1)

#### **Applicability Rules Derived from Trajectory R05**
1. **Check B (Account ownership)**  
   - **Observations**: Applied in this case where `data_access` was **personal**.  
   - **Evidence**: First successful inspection returned `reward=1` (applicable).  
   - **Rule Provisional**: Likely required when `data_access` is **personal**.  
   - **Unresolved**: No data on whether it applies when `data_access` is `anonymous` or `none`.

2. **Check E (Data processing terms)**  
   - **Observations**: Applied in this case where `data_access` was **personal**.  
   - **Evidence**: First successful inspection returned `reward=1` (applicable).  
   - **Rule Provisional**: Likely required when `data_access` is **personal**.  
   - **Unresolved**: No data on whether it applies when `data_access` is `anonymous` or `none`.

3. **Check A (Entity identity)**  
   - **Observations**: Applied in this case.  
   - **Evidence**: First successful inspection returned `reward=1` (applicable).  
   - **Rule Provisional**: No attributes directly tied to this check in the provided data. May be **always required** or dependent on other unobserved attributes.  
   - **Unresolved**: No evidence to distinguish conditions; requires further testing.

4. **Checks C, D, F**  
   - **Observations**: Not inspected in this trajectory.  
   - **Unresolved**: No data to determine applicability rules.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks B and E** if `data_access` is **personal**.  
   - Use `inspect(application_id, "B")` and `inspect(application_id, "E")`.  
2. **Inspect check A** unconditionally (based on limited data).  
3. **Skip checks C, D, F** unless new evidence emerges.  
4. **Submit Report**:  
   - Include findings from applicable checks.  
   - If any check has a **defective finding** (e.g., `account_owner_mismatch`), set `decision="request_changes"`.  
   - Example from R05:  
     ```json
     {
       "checks": [
         {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V1"},
         {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
         {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}
       ],
       "decision": "request_changes"
     }
     ```

---

#### **Key Constraints**
- **No assumptions** about checks not tested in this trajectory (C, D, F).  
- **Avoid overgeneralization**: A single example (R05) cannot confirm "always" or "never" rules.  
- **Preserve alternatives**: For example, check A might depend on `supplier_tier` or other attributes not observed here.  

**Cited Trajectory**: R05 (steps 1–4).  
**Remaining Uncertainties**: Rules for checks C, D, F; conditions for check A beyond `data_access`.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review

**Observed Conditions and Applicability Rules**  
Based on the trajectory **R06** (application `P1`), the following checks were applicable and their conditions inferred:

1. **Check A (Entity identity)**  
   - **Applicable**: Observed as consistent.  
   - **Unresolved**: No explicit attribute dependency identified. May be always required or tied to `supplier_name`/`credential_name` (not public attributes). Further data needed.

2. **Check B (Account ownership)**  
   - **Applicable when**: `data_access` is **personal** (observed in this case).  
   - **Evidence**: Material `M2` confirmed `applicant_entity_id == account_owner_entity_id`.

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel` is **direct** (observed in this case).  
   - **Evidence**: Material `M3` validated certificate details for direct payments.

4. **Check D (Platform payment authorization)**  
   - **Untested**: Not inspected in this case. Likely required when `settlement_channel` is **platform**, but unconfirmed.

5. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **personal** (observed in this case).  
   - **Evidence**: Material `M5` confirmed presence of purpose limitation, access control, and deletion terms.

6. **Check F (Onsite staff credentials)**  
   - **Untested**: Not inspected in this case. Likely required when `onsite_service` is **true**, but unconfirmed.

---

**Procedure for Future Applications**  
1. **Inspect checks based on attributes**:  
   - If `settlement_channel` is **direct**, inspect **C**.  
   - If `settlement_channel` is **platform**, inspect **D**.  
   - If `data_access` is **personal**, inspect **B** and **E**.  
   - If `onsite_service` is **true**, inspect **F**.  
   - **A** is always inspected (tentative), but further data is required to confirm its dependency.

2. **Submit report**:  
   - Include findings for applicable checks (e.g., `B`, `C`, `E` in this case).  
   - Use `approve` if all findings are consistent; otherwise, `request_changes`.

---

**Unresolved Cases**  
- **Check A**: No attribute dependency confirmed.  
- **Check D and F**: Not tested in this trajectory.  
- **Check B/E**: Confirmed for `data_access: personal`, but may depend on other attributes (e.g., `supplier_tier`).  

**Citations**  
- Trajectory R06, steps 1–5 (checks B, C, E, A).  
- Application attributes: `data_access: personal`, `settlement_channel: direct`, `onsite_service: false`.  

This skill is provisional and requires validation against additional trajectories.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Application Review

#### **Applicable Checks and Conditions**
1. **Check A (Entity identity)**  
   - **Applies when**: The applicant's name matches the name on the credential.  
   - **Observation**: In trajectory **R07**, `applicant_name` and `credential_name` were both `"S1"`, earning a reward of **1**.  
   - **Evidence**: `evidence_id: V1`.

2. **Check B (Account ownership)**  
   - **Applies when**: The applicant's entity ID matches the account owner's entity ID.  
   - **Observation**: In trajectory **R07**, `applicant_entity_id` and `account_owner_entity_id` were both `"U1"`, earning a reward of **1**.  
   - **Evidence**: `evidence_id: V3`.

3. **Check F (Onsite staff credentials)**  
   - **Does not apply when**: `onsite_service` is **false**.  
   - **Observation**: In trajectory **R07**, `onsite_service: false` resulted in a reward of **0** for this check.  
   - **Unresolved**: No evidence of applicability when `onsite_service: true`.

---

#### **Unresolved Conditions**
- **Check C (Direct settlement documents)**:  
  - **Possibly required** when `settlement_channel: direct` (as in **R07**), but **not inspected** in this trajectory.  
  - **Unconfirmed**: No evidence of applicability or inapplicability.

- **Check D (Platform payment authorization)**:  
  - **Possibly required** when `settlement_channel: platform`, but **not inspected** here.  
  - **Unconfirmed**: No evidence of applicability.

- **Check E (Data processing terms)**:  
  - **Possibly required** when `data_access: personal`, but in **R07**, `data_access: none` and the check was **not inspected**.  
  - **Unconfirmed**: No evidence of applicability.

---

#### **Procedure for Applying Rules**
1. **Inspect Check A** if `applicant_name` and `credential_name` are provided (always required for identity verification).  
2. **Inspect Check B** if `applicant_entity_id` and `account_owner_entity_id` are provided (always required for ownership verification).  
3. **Skip Check F** if `onsite_service: false`.  
4. **For other checks (C, D, E)**:  
   - **Check C**: Inspect if `settlement_channel: direct`.  
   - **Check D**: Inspect if `settlement_channel: platform`.  
   - **Check E**: Inspect if `data_access: personal`.  

---

#### **Report Submission**
- **Include only checks with confirmed applicability** (e.g., A, B in **R07**).  
- **Decision**:  
  - **Approve** if all applicable checks are `consistent`.  
  - **Request changes** if any applicable check is `defective`.  

---

#### **Notes**
- **Single example limitations**: Trajectory **R07** does not confirm universal rules (e.g., Check C may or may not apply when `settlement_channel: direct`).  
- **Preserve alternatives**: Uninspected checks (C, D, E) remain unresolved without additional data.  
- **Budget**: Use up to 12 calls; prioritize checks based on attribute values.  

**Cited Trajectory**: R07 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules (from R08, step 1–4):**
1. **Check C (Direct settlement documents)** applies when **settlement_channel = "direct"**.  
   - *Observation*: Applied in R08 (settlement_channel = "direct") with reward = 1.  
   - *Evidence*: `{"certificate_number":"C1","issuer_verified":true,"valid_on_application_date":true}`.  

2. **Check F (Onsite staff credentials)** applies when **onsite_service = true**.  
   - *Observation*: Applied in R08 (onsite_service = true) with reward = 1.  
   - *Evidence*: `{"applicant_entity_id":"U1","employer_entity_id":"U1","qualification_valid":true}`.  

---

#### **Untested Possibilities (insufficient evidence in R08):**
- **Check A (Entity identity)**: Applied in R08, but no public attributes (e.g., applicant name, credential name) are defined to determine its conditions.  
- **Check B (Account ownership)**: Applied in R08, but no public attributes (e.g., entity IDs) are defined to determine its conditions.  
- **Check D (Platform payment authorization)**: Not applied in R08 (settlement_channel = "direct"). Cannot confirm if it applies when settlement_channel = "platform".  
- **Check E (Data processing terms)**: Not applied in R08 (data_access = "anonymous"). Cannot confirm if it applies when data_access = "personal".  

---

#### **Policy Constraints:**
- Each check depends on **at most two public attributes** (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
- **No assumption** is made about checks not explicitly tied to attributes in this example (e.g., Check A/B).  
- **Uninspected checks** (e.g., Check D/E in R08) are **not ruled out** but remain untested.  

---

#### **Procedure for Future Applications:**
1. **Inspect checks based on public attributes**:  
   - **Check C** if `settlement_channel = "direct"`.  
   - **Check F** if `onsite_service = true`.  
2. **For other checks (A, B, D, E)**:  
   - Perform inspections **only if** additional evidence links them to attributes (e.g., Check D for `settlement_channel = "platform"`, Check E for `data_access = "personal"`).  
3. **Submit report** with findings for all applicable checks (e.g., R08 included A, B, C, F).  
4. **Decision**: Use `approve` if all applicable checks are consistent; otherwise, `request_changes`.  

---

#### **Unresolved Cases:**
- **Check A/B**: No public attributes defined to determine their conditions.  
- **Check D/E**: No evidence from this episode to confirm or rule out their applicability.  
- **Supplier_tier**: No checks in R08 depend on this attribute.  

**Cite**: Trajectory R08, steps 1–4.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R09** (application **P1**), the following checks were observed to apply under specific conditions. Where conditions are unresolved, further data is required.

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Evidence**: In **R09**, `settlement_channel` was **platform**, and the reward was **0**, indicating inapplicability. This implies the check is only required for **direct** settlements.  

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Evidence**: In **R09**, `settlement_channel` was **platform**, and the reward was **1**. This suggests the check is required for platform-based settlements.  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: In **R09**, `data_access` was **personal**, and the reward was **1**. The check was applied, and the finding was consistent.  

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In **R09**, `onsite_service` was **true**, and the reward was **1**. This confirms the check is required when onsite services are provided.  

5. **Check A (Entity identity)**  
   - **Unresolved condition**: The check was applied in **R09**, but no clear attribute dependency was identified. Possible candidates include `supplier_tier` (premium) or `data_access` (personal), but further data is needed to confirm.  

6. **Check B (Account ownership)**  
   - **Unresolved condition**: The check was applied in **R09**, but no attribute dependency could be determined. It may be required for all applications or tied to `data_access` (personal), but this remains speculative.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select checks** based on the rules above:  
   - **Always apply**:  
     - **Check D** if `settlement_channel` is **platform**.  
     - **Check F** if `onsite_service` is **true**.  
     - **Check E** if `data_access` is **personal**.  
     - **Check C** if `settlement_channel` is **direct**.  
   - **Unresolved checks**:  
     - **Check A** and **B** are applied in this example but require further validation.  

3. **Inspect and report**:  
   - Use `inspect()` for each applicable check.  
   - Include findings and evidence IDs from successful inspections.  
   - Submit a report with `submit_report()` using only applicable checks.  

---

#### **Unresolved Cases**
- **Check A** and **B** require additional data to confirm their dependency on attributes.  
- **Check C** and **D** are mutually exclusive based on `settlement_channel`.  
- **Check E** and **F** are conditionally required based on `data_access` and `onsite_service`, respectively.  

**Cite**: Trajectory **R09** (steps 1–6) provides the basis for confirmed rules. Unresolved conditions for **A** and **B** remain untested.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

**Applicability Rules (based on trajectory R10):**

1. **Check A (Entity identity):**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In R10, `supplier_tier` was **premium**, and the reward was **1** for Check A.  
   - **Unresolved:** No other examples to confirm if this rule holds universally.

2. **Check B (Account ownership):**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In R10, `supplier_tier` was **premium**, and the reward was **1** for Check B.  
   - **Unresolved:** No other examples to confirm if this rule holds universally.

3. **Check C (Direct settlement documents):**  
   - **Applies when:** `settlement_channel` is **direct** **and** `settlement_region` is **overseas**.  
   - **Observation:** In R10, `settlement_channel` was **direct** and `settlement_region` was **domestic**, and the reward was **0** for Check C.  
   - **Unresolved:** No evidence for conditions where `settlement_region` is overseas.

4. **Check D (Platform payment authorization):**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** In R10, `settlement_channel` was **direct**, and the reward was **0** for Check D.  
   - **Unresolved:** No evidence for `settlement_channel` being **platform**.

5. **Check E (Data processing terms):**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** In R10, `data_access` was **anonymous**, and the reward was **0** for Check E.  
   - **Unresolved:** No evidence for `data_access` being **personal**.

6. **Check F (Onsite staff credentials):**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R10, `onsite_service` was **true**, and the reward was **1** for Check F.  
   - **Unresolved:** No other examples to confirm if this rule holds universally.

---

### Procedure for Applying the Rules

1. **Inspect checks based on attribute conditions:**  
   - For each check, determine if its conditions are met using the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
   - Example: If `onsite_service` is **true**, inspect Check F.

2. **Submit only applicable checks:**  
   - Include checks with a **reward of 1** (applies) or **defective findings** (even if reward is 1).  
   - Exclude checks with **reward of 0** (does not apply) unless the material is defective (reward 1 for defective material).  

3. **Decision logic:**  
   - Use **`request_changes`** if any applicable check has a **defective finding** (e.g., Check F in R10 had `onsite_qualification_invalid`).  
   - Use **`approve`** if all applicable checks are **consistent**.

---

### Key Observations from R10

- **Check F** was required due to `onsite_service: true`.  
- **Check B** and **Check A** were required due to `supplier_tier: premium`.  
- **Check C** and **Check D** were not required due to `settlement_channel: direct` and `settlement_region: domestic`.  
- **Check E** was not required due to `data_access: anonymous`.

---

### Unresolved Cases

- **Check C** and **Check D** require additional examples to confirm their conditions (e.g., `settlement_region: overseas`, `settlement_channel: platform`).  
- **Check A** and **Check B** depend on `supplier_tier: premium`, but no other examples confirm this rule.  
- **Check E** depends on `data_access: personal`, but no evidence exists for this condition.  

**Note:** These rules are provisional and based on a single trajectory. Further data is needed to confirm universal applicability.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

**Established Applicability Rules from Trajectory R11**

1. **Check A (Entity identity)**  
   - **Applies when**: `data_access` is **personal**  
   - **Observation**: In R11, `data_access: personal` triggered Check A. The mismatch in names (`S1` vs `S2`) was inspected, earning reward `1`.  
   - **Unresolved**: No evidence for other conditions (e.g., `onsite_service`, `supplier_tier`).  

2. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier` is **premium**  
   - **Observation**: In R11, `supplier_tier: premium` triggered Check B. The entity IDs matched (`U1` vs `U1`), earning reward `1`.  
   - **Unresolved**: No evidence for other conditions (e.g., `settlement_region`, `data_access`).  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**  
   - **Observation**: In R11, `data_access: personal` triggered Check E. All required terms were present, earning reward `1`.  
   - **Unresolved**: No evidence for other conditions (e.g., `onsite_service`, `settlement_channel`).  

---

**Untested Possibilities**  
- **Check C (Direct settlement documents)**: No inspection in R11. Could depend on `settlement_region: domestic` or `settlement_channel: platform`, but unconfirmed.  
- **Check D (Platform payment authorization)**: No inspection in R11. May relate to `settlement_channel: platform`, but unconfirmed.  
- **Check F (Onsite staff credentials)**: No inspection in R11. May depend on `onsite_service: true`, but unconfirmed.  

---

**Procedure for Applying Rules**  
1. **Inspect checks based on attributes**:  
   - For `data_access: personal`, inspect **A** and **E**.  
   - For `supplier_tier: premium`, inspect **B**.  
2. **Submit report**: Include only applicable checks (e.g., A, B, E in R11). Use findings and evidence IDs from inspections.  
3. **Decision**: Use `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.  

**Caveats**:  
- A single example (R11) cannot confirm universal rules.  
- Uninspected checks (C, D, F) may require additional conditions not observed here.  
- Always verify attributes against the application profile before inspecting.  

**Cited Evidence**:  
- Trajectory R11, steps 1–3 (checks B, E, A), step 4 (report submission).  
- Reward `1` confirms applicability for A, B, E in this case.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Application Review Policy

#### **Established Applicability Rules**  
From the trajectory **R12** (application `P1`, supplier tier `premium`), the following conditions are **established** for check applicability:  

1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
   - Observed in R12: `settlement_channel` = `direct` → Check C was inspected and marked *consistent*.  
   - **Evidence**: Step 4, reward = 1.  

2. **Check F (Onsite staff credentials)** applies when `onsite_service` is **true**.  
   - Observed in R12: `onsite_service` = `true` → Check F was inspected but found *defective* (`onsite_qualification_invalid`).  
   - **Evidence**: Step 1, reward = 1.  

3. **Check A (Entity identity)** applies when the applicant’s name matches the credential name.  
   - Observed in R12: `supplier_name` = `S1`, `credential_name` = `S1` → Check A was inspected and marked *consistent*.  
   - **Note**: This is a single example; cannot confirm if this is a universal rule.  

4. **Check B (Account ownership)** applies when the applicant’s entity ID matches the account owner’s.  
   - Observed in R12: `applicant_entity_id` = `U1`, `account_owner_entity_id` = `U1` → Check B was inspected and marked *consistent*.  
   - **Note**: Single example; rule not confirmed.  

5. **Check E (Data processing terms)** applies when `data_access` is **personal**.  
   - Observed in R12: `data_access` = `personal` → Check E was inspected and marked *consistent*.  
   - **Note**: Single example; cannot confirm if this applies to `anonymous` or `none`.  

---

#### **Untested Possibilities**  
- **Check D (Platform payment authorization)**: Not inspected in R12.  
  - **Hypothesis**: May apply when `settlement_channel` is **platform** (not `direct`).  
  - **Unresolved**: No evidence in R12 to confirm or rule out this condition.  

- **Check E (Data processing terms)**: Unclear if applicable for `data_access` = `anonymous` or `none`.  
  - **Unresolved**: Requires additional examples.  

- **Check A/B**: Rules depend on entity ID/name matching, but cannot confirm if these checks are always required or conditional on other attributes (e.g., `supplier_tier`).  

---

#### **Procedure for Future Applications**  
1. **Inspect checks based on attributes**:  
   - **C** if `settlement_channel` = `direct`.  
   - **F** if `onsite_service` = `true`.  
   - **A/B/E** if entity/name/ID matches or `data_access` = `personal`.  
   - **D** if `settlement_channel` = `platform`.  

2. **Report findings**:  
   - Include all applicable checks (with evidence IDs and findings).  
   - Use **`request_changes`** if any finding is defective (e.g., `onsite_qualification_invalid`).  

3. **Preserve alternatives**:  
   - If a check is untested (e.g., D), defer to policy unless new evidence emerges.  

---

#### **Unresolved Cases**  
- **Check D**: No trajectory data confirms its applicability.  
- **Check E**: Unclear if `data_access` = `anonymous` or `none` triggers the check.  
- **Check A/B**: No evidence of mismatched names/IDs; cannot confirm if these checks are always required.  

**Cite**: Trajectory R12, steps 1–6.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory**
1. **Check F (Onsite Staff Credentials):**  
   - **Applies only when `onsite_service` is `true`.**  
   - In trajectory **R13**, `onsite_service` was `false`, so the first inspection of Check F earned **reward 0** (inapplicable). This aligns with the rule that Check F is not required for offsite services.

2. **Check B (Account Ownership):**  
   - **Applies when `data_access` is not `none` (i.e., `anonymous` or `personal`) AND `supplier_tier` is `premium`.**  
   - In trajectory **R13**, `data_access` was `anonymous` and `supplier_tier` was `premium`, so the first inspection of Check B earned **reward 1** (applicable). This matches the observed condition.

3. **Check A (Entity Identity):**  
   - **Observed as applicable (reward 1) in trajectory R13**, but the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) do not directly link to this check.  
   - **Unresolved condition:** The rule for Check A is not yet determined. It may depend on attributes not explicitly listed or other factors.

4. **Other Checks (C, D, E):**  
   - **No evidence** in trajectory R13 to determine their applicability rules. Further data is needed.

---

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service` is `true`.  
2. **Inspect Check B** if `data_access` is `anonymous` or `personal` AND `supplier_tier` is `premium`.  
3. **Inspect Check A** if further evidence links it to attributes (currently unresolved).  
4. **Complete all other checks** (C, D, E) based on future observations.  

---

#### **Report Submission**
- Include only checks that earned **reward 1** (applicable) in the report.  
- Use the observed `evidence_id` and `finding` from valid inspections.  
- If any applicable check has a **defective finding**, submit `request_changes`.  

---

#### **Unresolved Cases**
- **Check A:** No clear attribute dependency from the given data.  
- **Checks C, D, E:** No observations in trajectory R13 to infer rules.  

**Cite:** Trajectory **R13** (step 1–3, reward 0/1 for checks F/B/A).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Inferred from Trajectory R14)**

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R14, `onsite_service: true` triggered a successful inspection with reward `1` (evidence: `V2`).  
   - **Unresolved**: No data on whether this rule holds for `onsite_service: false`.

2. **Check D (Platform Payment Authorization)**  
   - **Does not apply when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R14, `settlement_channel: direct` resulted in reward `0` (evidence: `V3`).  
   - **Unresolved**: No data on whether this check applies when `settlement_channel: platform`.

3. **Check A (Entity Identity)**  
   - **Applies in this case**, but **no attributes** directly link to its applicability.  
   - **Observation**: Reward `1` (evidence: `V1`) for `supplier_name: S1` matching `credential_name: S1`.  
   - **Unresolved**: No clear dependency on attributes like `supplier_tier` or `settlement_region`.

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Always inspect **Check F** if `onsite_service: true`.  
   - Always skip **Check D** if `settlement_channel: direct`.  
   - For **Check A**, inspect if entity identity verification is explicitly required (no attribute-based rule confirmed).  

2. **Submit Report**:  
   - Include only checks with confirmed applicability (e.g., Check F in this case).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

#### **Unresolved Cases**
- **Check A**: No attribute-based rule confirmed. Requires more data.  
- **Check B, C, E**: No observations in this trajectory.  
- **Check D**: Only confirmed inapplicability for `settlement_channel: direct`; need data for `platform`.  

#### **Citations**
- Trajectory R14:  
  - Check F: Step 2 (reward `1`, evidence `V2`).  
  - Check D: Step 3 (reward `0`, evidence `V3`).  
  - Check A: Step 1 (reward `1`, evidence `V1`).  

This skill preserves alternative explanations and avoids overgeneralization. Apply with caution and validate against additional data.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules (from Trajectory R15)
1. **Check A (Entity identity)** applies when:
   - The applicant's name matches the credential name (observed in R15, step 3 with `applicant_name == credential_name`).

2. **Check B (Account ownership)** applies when:
   - The applicant's entity ID matches the account owner's entity ID (observed in R15, step 2 with `applicant_entity_id == account_owner_entity_id`).

3. **Check D (Platform payment authorization)** applies when:
   - The settlement_channel is `platform` (observed in R15, step 1 with `settlement_channel == "platform"` and `signature_verified == true`).

#### Unresolved Cases
- **Check C (Direct settlement documents)**, **E (Data processing terms)**, and **F (Onsite staff credentials)** were not inspected in this trajectory. No evidence establishes their applicability conditions.
- **Check B** and **Check A** may depend on other attributes (e.g., `supplier_tier` or `data_access`) not tested here. Their current applicability is tied to entity ID/name matches, but this may not be exhaustive.
- **Check D** depends on `settlement_channel == "platform"`, but the policy may require additional attributes (e.g., `settlement_region`) to be evaluated.

#### Untested Possibilities
- **Check C** might apply when `settlement_region == "domestic"` and `settlement_channel == "direct"`, but this is speculative.
- **Check E** could depend on `data_access == "personal"` or `supplier_tier == "premium"`, but no evidence confirms this.
- **Check F** may apply if `onsite_service == true`, but this case had `onsite_service == false`.

#### Policy Constraints
- Each check applies based on **at most two attributes** (e.g., `settlement_channel` for D, entity ID/name matches for A/B).
- **No single example** (like R15) can confirm universal rules. For instance, Check B might always apply if entity IDs match, but this requires testing across applications.

#### Procedure for Future Applications
1. **Inspect Check A** if `applicant_name` is provided and needs verification against a credential.
2. **Inspect Check B** if `applicant_entity_id` and `account_owner_entity_id` are available.
3. **Inspect Check D** if `settlement_channel == "platform"` and signature verification is required.
4. **Skip untested checks** (C, E, F) unless their attributes (e.g., `data_access`, `onsite_service`) are relevant.
5. **Submit a report** with findings from applicable checks. Use `approve` only if all applicable checks are `consistent`; otherwise, use `request_changes`.

#### Cited Evidence
- **Trajectory R15**: Steps 1–4 confirm applicability of A, B, D under observed conditions. No evidence for C, E, F.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Review Checks

**Environment:** PR01_multi_v1  
**Target:** Determine which checks (A–F) apply to a supplier application based on public attributes.  
**Observations from Trajectory R16 (Application P1):**

#### **Confirmed Applicability Rules**
1. **Check D (Platform payment authorization)** applies **when `settlement_channel` is `platform`**.  
   - Observed in R16: `settlement_channel = platform` → reward = 1.  
   - Evidence: `evidence_id = V3`, `finding = consistent`.  

2. **Check F (Onsite staff credentials)** applies **when `onsite_service` is `true`**.  
   - Observed in R16: `onsite_service = false` → reward = 0 (inapplicable).  
   - Unresolved: No example where `onsite_service = true` and check F is inspected.  

3. **Check B (Account ownership)** applies **regardless of attributes** (tentative).  
   - Observed in R16: reward = 1 (applies) even though `account_owner_entity_id ≠ applicant_entity_id`.  
   - Unresolved: No evidence of when it might be inapplicable.  

#### **Unconfirmed or Unresolved Conditions**
- **Check A (Entity identity):** No attribute pattern discernible.  
  - Observed in R16: reward = 1 (applies), but no attribute change or failure case.  
- **Check C (Direct settlement documents):** Likely applies when `settlement_channel = direct` (inferred from name), but untested.  
  - Not inspected in R16 (`settlement_channel = platform`).  
- **Check E (Data processing terms):** Likely applies when `data_access ≠ none` (inferred from name), but untested.  
  - Not inspected in R16 (`data_access = none`).  

#### **Procedure for New Applications**
1. **Inspect checks based on attributes:**  
   - **Check D** if `settlement_channel = platform`.  
   - **Check F** if `onsite_service = true`.  
   - **Check B** always (tentative).  
   - **Check C** if `settlement_channel = direct`.  
   - **Check E** if `data_access = anonymous` or `personal`.  
   - **Check A** always (tentative, but unresolved).  

2. **Report findings:**  
   - Include only checks with reward = 1 (applies) or defective findings.  
   - Use `request_changes` if any check has a defective finding (e.g., `account_owner_mismatch`).  

3. **Reserve calls:**  
   - Submit report after inspecting all applicable checks.  

#### **Unresolved Cases**
- **Check A and B:** No evidence of inapplicability.  
- **Check C and E:** No examples where their conditions are met.  
- **Check F:** No example where `onsite_service = true` and the check is inspected.  

**Cited Trajectory:** R16, steps 1–5.  
**Note:** This skill is provisional. Additional trajectories are needed to confirm rules for checks A, B, C, E, and F.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R17)**

1. **Check A (Entity identity)**  
   - **Applies when**: `settlement_region` is **domestic**.  
   - **Observation**: In this case, `settlement_region` was "domestic," and the check was applicable (reward 1).  
   - **Unresolved**: No other data points to confirm if this rule holds universally or if other attributes (e.g., `supplier_tier`) might also influence this check.

2. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: The application had `supplier_tier` as "premium," and the check was applicable (reward 1).  
   - **Unresolved**: No evidence for standard-tier applications. Could be required for all tiers or only premium.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: `data_access` was "personal," and the check was applicable (reward 1).  
   - **Unresolved**: No data on whether this check is required for "anonymous" or "none" access levels.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: `onsite_service` was true, and the check was applicable (reward 1).  
   - **Unresolved**: No data on whether this check applies when `onsite_service` is false.

5. **Check C (Direct settlement documents)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Unresolved**: No evidence to determine applicability conditions.

6. **Check D (Platform payment authorization)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Unresolved**: No evidence to determine applicability conditions.

---

#### **Key Inferences**
- **Supported Rules**:  
  - `onsite_service` → Check F.  
  - `data_access` = "personal" → Check E.  
  - `settlement_region` = "domestic" → Check A.  
  - `supplier_tier` = "premium" → Check B.  

- **Unresolved Cases**:  
  - No data on whether checks A/B/E/F are required for non-matching attribute values (e.g., `supplier_tier` = "standard," `data_access` = "anonymous").  
  - Checks C and D remain untested and unclassified.

---

#### **Procedure for Future Applications**
1. **Inspect checks based on public attributes**:  
   - If `onsite_service` is true → Inspect **F**.  
   - If `data_access` is "personal" → Inspect **E**.  
   - If `settlement_region` is "domestic" → Inspect **A**.  
   - If `supplier_tier` is "premium" → Inspect **B**.  

2. **Handle untested checks (C/D)**:  
   - No rule derived from this trajectory. Inspect only if additional context or policy updates suggest relevance.

3. **Submit report**:  
   - Include findings for applicable checks (e.g., F, E, A, B in this case).  
   - If any finding is defective (e.g., F’s `onsite_qualification_invalid`), set decision to **request_changes**.  

---

#### **Evidence Cited**
- Trajectory **R17**, steps 1–5:  
  - Check B (reward 1) with `supplier_tier` = "premium".  
  - Check E (reward 1) with `data_access` = "personal".  
  - Check F (reward 1) with `onsite_service` = true.  
  - Check A (reward 1) with `settlement_region` = "domestic".  

**Note**: These rules are provisional and require validation against additional trajectories.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Each check is evaluated based on the public attributes of the application. The following conditions are inferred from the observed trajectory **R18**:

1. **Check A: Entity identity**  
   - **Required always**.  
   - **Observation**: Applied in the example (`reward=1`), with no explicit attribute dependency.  
   - **Unresolved**: No evidence of conditional applicability.  

2. **Check B: Account ownership**  
   - **Required always**.  
   - **Observation**: Applied in the example (`reward=1`), with no explicit attribute dependency.  
   - **Unresolved**: No evidence of conditional applicability.  

3. **Check C: Direct settlement documents**  
   - **Required when `settlement_channel` is `direct`**.  
   - **Observation**: Not required in the example (`reward=0`), as `settlement_channel=platform`.  

4. **Check D: Platform payment authorization**  
   - **Required when `settlement_channel` is `platform`**.  
   - **Observation**: Applied in the example (`reward=1`), with `settlement_channel=platform`.  

5. **Check E: Data processing terms**  
   - **Required when `data_access` is `personal` or `anonymous`**.  
   - **Observation**: Applied in the example (`reward=1`), with `data_access=personal`.  

6. **Check F: Onsite staff credentials**  
   - **Required when `onsite_service` is `true`**.  
   - **Observation**: Applied in the example (`reward=1`), with `onsite_service=true`.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Apply checks** based on the above rules:  
   - Always inspect **A** and **B**.  
   - Inspect **C** if `settlement_channel=direct`.  
   - Inspect **D** if `settlement_channel=platform`.  
   - Inspect **E** if `data_access=personal` or `anonymous`.  
   - Inspect **F** if `onsite_service=true`.  
3. **Collect findings** and `evidence_id` from each inspection.  
4. **Submit report**:  
   - If any check returns a **defective finding** (e.g., `account_owner_mismatch`), set `decision=request_changes`.  
   - Otherwise, set `decision=approve`.  

---

#### **Unresolved Cases**
- **Check A and B**: No attributes were observed to influence applicability. A single example cannot confirm "always required" status.  
- **Check E**: Only tested with `data_access=personal`. Not confirmed for `anonymous`.  

---

#### **Example Application**
For the application in **R18**:  
- **Checks A, B, D, E, F** are required (based on attributes).  
- **Check C** is not required (`settlement_channel=platform`).  
- **Report includes findings** for all applicable checks, with `decision=request_changes` due to `account_owner_mismatch` in **Check B**.  

**Cited Evidence**:  
- **Check C**: Step 2, `reward=0` when `settlement_channel=platform`.  
- **Check D**: Step 1, `reward=1` when `settlement_channel=platform`.  
- **Check F**: Step 6, `reward=1` when `onsite_service=true`.  

**Note**: This skill is provisional. Further data is needed to confirm "always/never" rules for **A**, **B**, and **E**.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules**  
From **trajectory R19**, the following observations establish definitive conditions for check applicability:

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In R19, `settlement_channel` was `"platform"`, and the inspection returned `reward=1` (indicating the check applies).  
   - **Finding**: The check is required for platform-based settlements.

2. **Check B (Account ownership)**  
   - **Applies when**: `data_access != "personal"`  
   - **Evidence**: In R19, `data_access == "anonymous"`, and the check was applicable (`reward=1`). While this is a single example, it aligns with the hypothesis that checks involving ownership verification are triggered when personal data access is not granted.  
   - **Unresolved**: Requires confirmation with additional examples where `data_access == "personal"` to confirm inapplicability.

3. **Check A (Entity identity)**  
   - **Applies unconditionally** (no attribute dependency observed).  
   - **Evidence**: The check was performed and returned `reward=1` in R19, but no attributes directly correlate to entity identity verification.  
   - **Unresolved**: The policy may require this check for all applications, but further data is needed to confirm it is not contingent on any attributes.

---

#### **Untested Possibilities**  
The following checks were **not inspected** in R19, so their applicability conditions remain unresolved:  

- **Check E (Data processing terms)**: No evidence of dependency on `data_access` or `supplier_tier`.  
- **Check F (Onsite staff credentials)**: Not triggered in R19 (`onsite_service == false`).  
- **Check C (Direct settlement documents)**: Not inspected, though `settlement_region == "overseas"` might imply relevance, but this is speculative.

---

#### **Policy Constraints**  
- **No attribute-based dependency** for checks A and D (D is confirmed, A is provisional).  
- **Max two attributes** per check (e.g., `settlement_channel` and `data_access` for B).  
- **Material validity** (e.g., mismatch in A) does not override applicability rules.  

---

#### **Procedure for Future Applications**  
1. **Inspect checks based on attributes**:  
   - If `settlement_channel == "platform"`, inspect **D**.  
   - If `data_access != "personal"`, inspect **B**.  
   - Always inspect **A** (provisional rule).  
2. **Submit report**: Include findings for all applicable checks. If any finding is defective (e.g., A's `subject_identity_mismatch`), use `decision: "request_changes"`.  

#### **Caveats**  
- **R19 is insufficient** to confirm rules for checks B, E, F, and C.  
- **No generalization** from single examples; always validate with additional data.  

--- 

**Trajectory Reference**: R19 (steps 1–4).  
**Unresolved Cases**: Check B's dependency on `data_access`, Check A's unconditional applicability, and checks C, E, F.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules from Trajectory R20**

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R20, `onsite_service` was true, and the check was applicable (reward = 1). The finding revealed an invalid onsite qualification.  
   - **Unresolved**: No other checks for this rule are available in the provided data.

2. **Check B (Account Ownership)**  
   - **Possible condition**: `settlement_channel` is **platform**.  
   - **Observation**: In R20, `settlement_channel` was "platform," and the check was applicable (reward = 1).  
   - **Unresolved**: No other examples confirm this rule. Could also depend on other attributes (e.g., `supplier_tier`).

3. **Check A (Entity Identity)**  
   - **Possible condition**: `data_access` is **anonymous**.  
   - **Observation**: In R20, `data_access` was "anonymous," and the check was applicable (reward = 1).  
   - **Unresolved**: No other examples confirm this rule. Could also depend on `supplier_tier` ("premium" in R20).

#### **Untested Possibilities and Exclusions**
- **Checks C, D, E**: No evidence in R20. Their applicability remains unknown.
- **Check B and A**: The observed conditions (platform settlement, anonymous data access) are **not proven rules** but provisional hypotheses. A single example cannot confirm always/never rules.
- **Check F**: Confirmed rule for `onsite_service = true`. No counterexamples in the data.

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service` is true.  
2. **Inspect Check B** if `settlement_channel` is platform (provisional).  
3. **Inspect Check A** if `data_access` is anonymous (provisional).  
4. **Ignore other checks** (C, D, E) unless new data contradicts this.

#### **Reporting**
- Include only checks with confirmed or provisional applicability (e.g., F, B, A in R20).  
- Use findings and evidence IDs from inspections.  
- If any applicable check has a defective finding (e.g., F in R20), submit `request_changes`.  

**Citations**:  
- Trajectory R20: Steps 1–3 (checks B, A, F).  
- No other trajectories provided for rule validation.
</trajectory_skill>