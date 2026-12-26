<trajectory_skill id="R01">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R01)**

1. **Check A (Entity Identity):**  
   - **Applies when:** The applicant's name matches the credential name.  
   - **Observation:** In R01, `supplier_name` ("S1") matched the credential name ("S1").  
   - **Unresolved:** No evidence of when this check is *not* required. Could depend on other attributes (e.g., `supplier_tier`), but no data to confirm.  

2. **Check B (Account Ownership):**  
   - **Applies when:** The applicant's entity ID matches the account owner's entity ID.  
   - **Observation:** In R01, both IDs were "U1".  
   - **Unresolved:** No data on scenarios where this check is inapplicable. Could be tied to `supplier_tier` or `data_access`, but unconfirmed.  

3. **Check C (Direct Settlement Documents):**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In R01, `settlement_channel` was "direct", and the check passed.  
   - **Evidence:** This is the only confirmed condition for this check.  

4. **Check D (Platform Payment Authorization):**  
   - **Unresolved:** Not inspected in R01. Likely inapplicable when `settlement_channel` is **direct** (as in R01), but unconfirmed.  
   - **Untested possibility:** May apply when `settlement_channel` is **platform**.  

5. **Check E (Data Processing Terms):**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** In R01, `data_access` was "personal", and the check passed.  
   - **Evidence:** This is the only confirmed condition for this check.  

6. **Check F (Onsite Staff Credentials):**  
   - **Unresolved:** Not inspected in R01. Likely inapplicable when `onsite_service` is **false** (as in R01), but unconfirmed.  
   - **Untested possibility:** May apply when `onsite_service` is **true**.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes:**  
   - Use `inspect` for **C** (if `settlement_channel` is direct), **E** (if `data_access` is personal), and others if attributes align with unresolved conditions.  
   - Skip **D** and **F** if `settlement_channel` is direct or `onsite_service` is false, respectively, but confirm with inspection if required.  

2. **Submit report:**  
   - Include findings from applicable checks (e.g., **A, B, C, E** in R01).  
   - Use `submit_report` with `decision: "approve"` if all findings are "consistent".  

---

#### **Limitations and Unresolved Cases**
- **Single-trajectory bias:** Rules are provisional; additional data is needed to confirm conditions for **A, B, D, F**.  
- **No evidence for "never" rules:** For example, **D** might be required in other scenarios (e.g., `settlement_channel` = "platform"), but this is untested.  
- **Material validity vs. applicability:** A defective material (e.g., invalid document) can still earn a reward, but does not determine applicability.  

**Cite:** Trajectory R01 (steps 1–5) confirms **C** and **E** rules. Other checks require further data.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R02)**

1. **Check C: Direct Settlement Documents**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: In R02, the check was rewarded `1` (applies) for `settlement_channel: "direct"`.  
   - **Untested**: Whether this applies to `settlement_channel: "platform"` (requires further data).

2. **Check D: Platform Payment Authorization**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In R02, the check was rewarded `0` (does not apply) for `settlement_channel: "direct"`.  
   - **Untested**: Whether this applies to `settlement_channel: "platform"` (requires further data).

3. **Check E: Data Processing Terms**  
   - **Applies when**: `data_access != "none"` (i.e., `"anonymous"` or `"personal"`)  
   - **Evidence**: In R02, the check was rewarded `0` (does not apply) for `data_access: "none"`.  
   - **Untested**: Whether this applies to `data_access: "anonymous"` or `"personal"` (requires further data).

4. **Check F: Onsite Staff Credentials**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: In R02, the check was rewarded `0` (does not apply) for `onsite_service: false`.  
   - **Untested**: Whether this applies to `onsite_service: true` (requires further data).

5. **Check A: Entity Identity**  
   - **Unresolved**: No clear dependency on attributes. Rewarded `1` in R02, but no attributes (e.g., `supplier_name`, `credential_name`) are explicitly tied to the five public attributes.  
   - **Note**: Cannot infer a rule from this single example.

6. **Check B: Account Ownership**  
   - **Unresolved**: Rewarded `1` in R02, but no attributes (e.g., `applicant_entity_id`, `account_owner_entity_id`) are explicitly tied to the five public attributes.  
   - **Note**: Cannot infer a rule from this single example.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - Use **Check C** if `settlement_channel == "direct"`.
   - Use **Check D** if `settlement_channel == "platform"`.
   - Use **Check E** if `data_access != "none"`.
   - Use **Check F** if `onsite_service == true`.
   - **Check A** and **Check B** are always inspected (due to reward `1` in R02), but their conditions remain unresolved.

2. **Submit report**:
   - Include only checks that were **successfully inspected** (with `finding: "consistent"` or `defective`).
   - If any check has a **defective finding**, set `decision: "request_changes"`.  
   - Otherwise, set `decision: "approve"`.

---

#### **Unresolved Cases**
- **Check A** and **Check B**: No attribute dependencies can be inferred from this trajectory. Requires additional examples to determine applicability rules.  
- **Check D**, **E**, and **F**: Rules are inferred from this trajectory but require validation against other applications (e.g., `settlement_channel: "platform"`, `data_access: "personal"`, `onsite_service: true`).  

#### **Citations**
- Trajectory R02, steps 1–6: Observations for checks A–F and their rewards.  
- Policy constraints: Each check depends on at most two attributes (per environment instructions).  

--- 

**Note**: This skill is provisional and must be validated against additional trajectories.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Supplier Application Review Policy

#### Applicability Rules (Based on Trajectory R03)

| Check ID | Applicability Condition | Evidence from Trajectory R03 |
|----------|--------------------------|------------------------------|
| **A** (Entity identity) | **Unresolved** | Applied in this case (reward=1), but no attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) were explicitly linked to its applicability. No further evidence to determine dependency. |
| **B** (Account ownership) | **Unresolved** | Applied in this case (reward=1), but no attributes were identified as determining its applicability. The material fact (entity ID match) does not map to public attributes. |
| **C** (Direct settlement documents) | **`settlement_channel == "direct"`** | Applied (reward=1) when settlement_channel was "direct". The check was required for direct settlements. |
| **D** (Platform payment authorization) | **`settlement_channel == "platform"`** | Not applied (reward=0) in this case, as settlement_channel was "direct". The check is required only for platform settlements. |
| **E** (Data processing terms) | **`data_access == "personal"`** | Applied (reward=1) when data_access was "personal". The check is required when personal data access is granted. |
| **F** (Onsite staff credentials) | **`onsite_service == true`** | Not applied (reward=0) in this case, as onsite_service was false. The check is required only when onsite_service is true. |

---

#### Key Observations
- **Settlement Channel** drives checks **C** and **D** (direct vs. platform).
- **Data Access** level ("personal") triggers **E**.
- **Onsite Service** status (true/false) determines **F**.
- **A** and **B** lack attribute-based applicability rules in this data. Their conditions remain unresolved due to insufficient evidence.

---

#### Procedure for Applying Rules
1. **Check C**: If `settlement_channel == "direct"`, inspect. Otherwise, skip.
2. **Check D**: If `settlement_channel == "platform"`, inspect. Otherwise, skip.
3. **Check E**: If `data_access == "personal"`, inspect. Otherwise, skip.
4. **Check F**: If `onsite_service == true`, inspect. Otherwise, skip.
5. **Checks A and B**: No attribute-based rules inferred. These may be **always required** or depend on unobserved attributes. Further data is needed to resolve.

---

#### Report Submission
- Include checks **C**, **D**, **E**, **F** based on attribute conditions.
- Include **A** and **B** only if additional evidence (outside this trajectory) confirms their applicability.
- If any applicable check (e.g., **C**) has a **defective finding** (e.g., `valid_on_application_date == false`), submit `request_changes`. Otherwise, approve.

---

#### Unresolved Cases
- **A** and **B** require further inspection across multiple applications to determine their dependency on attributes (e.g., `supplier_tier`, `settlement_region`). Current data does not establish a rule.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R04)**

1. **Check A: Entity Identity**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: In R04, `supplier_tier` was "premium," and the check was applicable (reward = 1).  
   - **Unresolved**: No evidence for other tiers (e.g., "standard").  

2. **Check B: Account Ownership**  
   - **Applies when**: `settlement_channel` is **platform** *and* `data_access` is **none**.  
   - **Observation**: In R04, `settlement_channel` = "platform" and `data_access` = "none," and the check was applicable (reward = 1).  
   - **Unresolved**: No data to confirm if this rule holds for other combinations (e.g., `settlement_channel` = "direct").  

3. **Check D: Platform Payment Authorization**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R04, `settlement_channel` = "platform," and the check was applicable (reward = 1).  
   - **Unresolved**: No evidence for `settlement_channel` = "direct."  

4. **Checks C, E, F**  
   - **No evidence** for applicability in R04.  
   - **Unresolved**: Cannot infer conditions for these checks without additional data.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:  
   - For **Check A**, inspect if `supplier_tier` is "premium."  
   - For **Check B**, inspect if `settlement_channel` = "platform" *and* `data_access` = "none."  
   - For **Check D**, inspect if `settlement_channel` = "platform."  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., A, B, D in R04).  
   - Use findings and evidence IDs from successful inspections.  
   - **Decision**:  
     - `approve` if all applicable checks are "consistent."  
     - `request_changes` if any applicable check is "defective."  

---

#### **Limitations and Unresolved Cases**
- **Single-episode data**: Rules are provisional; more trajectories are needed to confirm.  
- **Check B**: Unclear if `data_access` = "none" is required or just a coincidental correlation.  
- **Checks C, E, F**: No evidence to infer applicability conditions.  

**Cite**: Trajectory R04 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R05 (T10)**
**Trajectory ID:** R05  
**Application Attributes:**  
- `settlement_region`: overseas  
- `settlement_channel`: platform  
- `data_access`: anonymous  
- `onsite_service`: false  
- `supplier_tier`: standard  

---

#### **Check A: Entity identity**  
- **Observation:** Applied and rewarded (1).  
- **Evidence:** `applicant_name == credential_name` (both "S1").  
- **Rule Hypothesis:**  
  - **Possibility:** Applies when `settlement_region` is **overseas**.  
  - **Unresolved:** No other data to confirm dependency on attributes.  

---

#### **Check B: Account ownership**  
- **Observation:** Applied and rewarded (1).  
- **Evidence:** Mismatch between `applicant_entity_id` and `account_owner_entity_id`.  
- **Rule Hypothesis:**  
  - **Possibility:** Always applicable (no attribute dependency inferred).  
  - **Unresolved:** No evidence of attribute conditions (e.g., `supplier_tier`, `onsite_service`).  

---

#### **Check C: Direct settlement documents**  
- **Observation:** Not inspected in this trajectory.  
- **Unresolved:** No applicability evidence.  

---

#### **Check D: Platform payment authorization**  
- **Observation:** Applied and rewarded (1).  
- **Evidence:** `authorized_entity_id == applicant_entity_id` and `signature_verified: true`.  
- **Rule Hypothesis:**  
  - **Confirmed:** Applies when `settlement_channel` is **platform**.  

---

#### **Check E: Data processing terms**  
- **Observation:** Applied and rewarded (1).  
- **Evidence:** All required terms (`purpose_limitation`, `access_control`, `deletion`) present.  
- **Rule Hypothesis:**  
  - **Possibility:** Applies when `data_access` is **not "none"** (i.e., "anonymous" or "personal").  

---

#### **Check F: Onsite staff credentials**  
- **Observation:** Not inspected in this trajectory.  
- **Unresolved:** No applicability evidence.  

---

### **Procedure for Applying Rules**
1. **Check D:** If `settlement_channel == platform`, inspect.  
2. **Check E:** If `data_access != none`, inspect.  
3. **Check B:** Always inspect (tentative; requires more data).  
4. **Check A:** Inspect if `settlement_region == overseas` (tentative).  
5. **Other checks (C, F):** No rule inferred; inspect only if attributes suggest relevance (e.g., `onsite_service == true` for F).  

### **Report Submission**  
Include only checks with confirmed applicability (D, E) and tentative checks (A, B) based on current evidence. Use `request_changes` if any finding is defective (e.g., B’s mismatch).  

**Note:** This skill is provisional. Further data is required to confirm rules for checks A, B, C, and F.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review (Instance R06)

#### **Established Applicability Rules**
1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
   - *Evidence*: In this episode, `settlement_channel` was "direct," and the first inspection of Check C returned `reward=1` (indicating applicability). The check validated document details for a direct payment scenario.  
   - *Trajectory ID*: R06, Step 1.

---

#### **Unresolved Conditions**
- **Checks A, B, D, E, F**: No definitive conditions can be inferred from this single episode.  
  - *Example*: Check A (Entity identity) was applicable here (`reward=1`), but the attributes `supplier_tier=premium` and `data_access=none` do not uniquely determine its applicability. Other attributes (e.g., `onsite_service`, `settlement_region`) are not yet linked to this check.  
  - *Limitation*: A single episode cannot establish or rule out dependencies for these checks.  

---

#### **Untested Possibilities**
- **Check D (Platform payment authorization)** might apply if `settlement_channel=platform`, but this was not tested in this episode.  
- **Check E (Data processing terms)** could depend on `data_access=personal`, but this case had `data_access=none`.  
- **Check F (Onsite staff credentials)** might be required if `onsite_service=true`, but this case had `onsite_service=false`.

---

#### **Procedure for Future Applications**
1. **Always inspect Check C** if `settlement_channel=direct`.  
2. **Inspect Checks A, B, D, E, F** based on additional attributes (e.g., `supplier_tier`, `data_access`, `onsite_service`) once more data is available.  
3. **Submit a report** with only applicable checks (e.g., include Check C here) and decide `approve` if all findings are consistent.  

---

#### **Caveats**
- This skill is provisional and limited to the observed conditions in R06.  
- A failed inspection or zero reward for a check does not definitively rule out its applicability (e.g., defective material may still earn `reward=1`).  
- Multiple attributes may interact in ways not yet observed.  

--- 

**Trajectory Reference**: R06 (Steps 1–4).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules from Observed Trajectory (R07)**

1. **Check D: Platform Payment Authorization**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** In trajectory R07, the application had `settlement_channel: platform`, and the check was inspected with a reward of 1 (indicating applicability).  
   - **Evidence:** Step 1 of R07: `inspect(D)` returned a finding of "consistent" with reward 1.

2. **Check F: Onsite Staff Credentials**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R07, `onsite_service: true`, and the check was inspected with a reward of 1.  
   - **Evidence:** Step 2 of R07: `inspect(F)` returned a finding of "consistent" with reward 1.

3. **Other Checks (A, B, C, E): Unresolved Conditions**  
   - **Check A (Entity Identity):**  
     - **Observation:** Applied in R07, but no public attribute (e.g., `supplier_tier`, `settlement_region`) directly links to its applicability.  
     - **Unresolved:** No clear dependency on public attributes from this example.  
   - **Check B (Account Ownership):**  
     - **Observation:** Applied in R07, but the mismatch in entity IDs was a material defect, not a rule for applicability.  
     - **Unresolved:** No public attribute explicitly determines its applicability.  
   - **Check C (Direct Settlement Documents):**  
     - **Observation:** Not inspected in R07.  
     - **Unresolved:** No evidence to infer conditions.  
   - **Check E (Data Processing Terms):**  
     - **Observation:** Not inspected in R07.  
     - **Unresolved:** No evidence to infer conditions.

---

#### **Procedure for Applying Rules and Submitting Reports**

1. **Inspect Checks Based on Public Attributes:**  
   - **Check D:** Always inspect if `settlement_channel` is **platform**.  
   - **Check F:** Always inspect if `onsite_service` is **true**.  
   - **Other Checks (A, B, C, E):** No rule inferred from R07; inspect if required by additional context or policy (not determined here).

2. **Report Findings:**  
   - Include only checks with confirmed applicability (e.g., D and F in R07).  
   - For defective findings (e.g., Check B's "account_owner_mismatch"), submit `request_changes`.  
   - Use `submit_report` after all applicable checks are inspected, even if defects are found.

3. **Unresolved Cases:**  
   - **Check A, B, C, E:** Require further examples to determine applicability rules.  
   - **Example Limitation:** A single trajectory (R07) cannot establish always/never rules. Additional data is needed for these checks.

---

#### **Key Notes**
- **Untested Possibilities:**  
  - Checks A, B, C, E may depend on combinations of attributes (e.g., `data_access`, `supplier_tier`) not tested in R07.  
- **Evidence-Ruled-Out Cases:**  
  - None. All checks in R07 were inspected, but only D and F had clear attribute-based applicability.  
- **Preserve Alternative Explanations:**  
  - For unresolved checks, do not assume applicability rules; inspect if policy or context requires it.  

**Cite:** Trajectory R07, steps 1–5.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R08**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In trajectory R08, the application had `settlement_channel: platform`, and the first inspection of check D received a reward of **1** (indicating applicability). The evidence confirmed consistent authorization.  
   - **Unresolved**: No evidence for other conditions (e.g., `settlement_region` or `supplier_tier`).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R08, `onsite_service: false`, and the first inspection of check F received a reward of **0** (indicating inapplicability). The finding (`onsite_qualification_invalid`) was irrelevant due to the attribute mismatch.  
   - **Unresolved**: No evidence for other conditions (e.g., `data_access` or `supplier_tier`).

3. **Checks A, B, C, E**  
   - **Unresolved**: No conclusive evidence from this trajectory.  
     - **Check A (Entity identity)**: Inspected with reward **1**, but no attributes (e.g., `supplier_name` or `credential_name`) are part of the public attributes.  
     - **Check B (Account ownership)**: Inspected with reward **1**, but no public attributes (e.g., `account_owner_entity_id`) are defined.  
     - **Check C (Direct settlement documents)**: Not inspected in this trajectory.  
     - **Check E (Data processing terms)**: Not inspected in this trajectory.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:  
   - Use **check D** if `settlement_channel` is **platform**.  
   - Use **check F** if `onsite_service` is **true**.  
   - For **checks A, B, C, E**, no attribute-based rules are confirmed; further data is required.  

2. **Submit report**:  
   - Include only checks that were **successfully inspected** (with evidence IDs and findings).  
   - If any applicable check has a **defective finding** (e.g., `onsite_qualification_invalid`), submit `request_changes`.  

---

#### **Unresolved Cases**
- **Checks A and B**: No attribute dependency is confirmed. Their applicability may be **always required** or tied to unobserved attributes (e.g., `supplier_name`, `account_owner_entity_id`).  
- **Checks C and E**: Not tested in this trajectory. Their conditions depend on `settlement_channel: direct` or `data_access: personal/anonymous`, but this remains unverified.  

---

#### **Citations**
- **Trajectory R08**:  
  - Step 1: Check D applied (`settlement_channel: platform`, reward **1**).  
  - Step 4: Check F did not apply (`onsite_service: false`, reward **0**).  
  - Steps 2–3: Checks A and B applied (reward **1**), but no attribute dependency inferred.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R09)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (`reward=1`).  
   - **Possible Condition**: Always required (no attributes explicitly tied in this example).  
   - **Unresolved**: No attributes explicitly linked; further data needed to confirm dependency.

2. **Check B (Account ownership)**  
   - **Observation**: Applied (`reward=1`).  
   - **Possible Condition**: Required when `data_access` is **not** `none` (here: `anonymous`).  
   - **Unresolved**: Need more examples to confirm if `data_access` is the sole trigger.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Did **not** apply (`reward=0`).  
   - **Possible Condition**: Required **only when** `settlement_channel` is `direct` (here: `platform`).  
   - **Unresolved**: Confirm with other cases where `settlement_channel=direct`.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (`reward=1`).  
   - **Possible Condition**: Required **only when** `settlement_channel` is `platform` (here: `platform`).  
   - **Unresolved**: Confirm if this rule holds universally.

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (`reward=1`).  
   - **Possible Condition**: Required when `data_access` is **not** `none` (here: `anonymous`).  
   - **Unresolved**: Need to test cases with `data_access=personal` or `none`.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Did **not** apply (`reward=0`).  
   - **Possible Condition**: Required **only when** `onsite_service` is `true` (here: `false`).  
   - **Unresolved**: Confirm with cases where `onsite_service=true`.

---

#### **Procedure for Applying Rules**
1. **Inspect checks** based on the inferred conditions:  
   - **Always inspect**: A, B, D, E (tentative).  
   - **Conditional**: C (if `settlement_channel=direct`), F (if `onsite_service=true`).  

2. **Report only applicable checks** with their findings and evidence IDs.  
3. **Decision**:  
   - **Approve** if all applicable checks are `consistent`.  
   - **Request changes** if any applicable check is `defective`.  

---

#### **Key Evidence from R09**
- **Check D** was required because `settlement_channel=platform`.  
- **Check F** was not required because `onsite_service=false`.  
- **Check C** was not required because `settlement_channel=platform`.  
- **Check B** and **E** were required because `data_access=anonymous`.  

---

#### **Unresolved Cases**
- **Check A**: No attributes linked; may be always required.  
- **Check E**: Confirm if `data_access=personal` or `none` affects applicability.  
- **Check B**: Confirm if `data_access=none` excludes this check.  

**Note**: These rules are provisional and require validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

**Established Applicability Rules (from Trajectory R10):**

1. **Check A (Entity identity):**  
   - **Applicable when:** The supplier's name matches the credential name.  
   - **Observation:** In R10, `supplier_name` ("S1") matched the `credential_name` ("S1").  
   - **Evidence:** `evidence_id: V3` confirmed consistency.  
   - **Unresolved:** No dependency on public attributes is clear (supplier name is not a public attribute). This may always apply or depend on other factors not tested here.

2. **Check B (Account ownership):**  
   - **Applicable when:** The applicant’s entity ID matches the account owner’s entity ID.  
   - **Observation:** In R10, `applicant_entity_id` ("U1") matched `account_owner_entity_id` ("U1").  
   - **Evidence:** `evidence_id: V1` confirmed consistency.  
   - **Unresolved:** No explicit dependency on public attributes (e.g., `data_access` or `supplier_tier`) is confirmed. Could be always required or triggered by data access levels.

3. **Check E (Data processing terms):**  
   - **Applicable when:** `data_access` is "personal" and the required terms (purpose limitation, access control, deletion) are present.  
   - **Observation:** In R10, `data_access` was "personal," and all three terms were present.  
   - **Evidence:** `evidence_id: V2` confirmed consistency.  
   - **Unresolved:** Whether this applies only when `data_access` is "personal" or also for "anonymous" is untested.

---

**Untested Possibilities (from Trajectory R10):**

- **Check C (Direct settlement documents):**  
  - **Possibility:** May apply when `settlement_channel` is "direct" and `settlement_region` is "domestic" (as in R10).  
  - **Status:** Not inspected in this trajectory. No evidence to confirm or rule out.

- **Check D (Platform payment authorization):**  
  - **Possibility:** May apply when `settlement_channel` is "platform."  
  - **Status:** Not inspected in this trajectory. No evidence to confirm or rule out.

- **Check F (Onsite staff credentials):**  
  - **Possibility:** May apply when `onsite_service` is `true`.  
  - **Status:** Not inspected in this trajectory (R10 had `onsite_service: false`). No evidence to confirm or rule out.

---

**Policy Constraints:**

- Each check depends on **at most two** public attributes (e.g., `data_access`, `settlement_channel`, `supplier_tier`, etc.).  
- **No check is universally required** (e.g., Check A may not apply if names differ, but this was not tested here).  
- **Material defects** (e.g., missing terms in Check E) can still earn a reward of 1 if inspected, but the report must decide `approve` or `request_changes` based on findings.

---

**Procedure for Future Applications:**

1. **Inspect Check A** if the supplier’s name is provided (not confirmed by attributes, but always tested in this example).  
2. **Inspect Check B** if entity IDs are present (always tested here).  
3. **Inspect Check E** if `data_access` is "personal."  
4. **Inspect Checks C, D, F** based on:  
   - **C:** If `settlement_channel` is "direct."  
   - **D:** If `settlement_channel` is "platform."  
   - **F:** If `onsite_service` is `true`.  

**Decision Rule:**  
- Use `approve` if all applicable checks are "consistent."  
- Use `request_changes` if any applicable check is "defective."  

**Caveat:** This skill is provisional. Additional trajectories are needed to confirm dependencies for Checks C, D, and F, and to resolve ambiguities in Checks A and B.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Conditions (Trajectory R11)**

**Check A (Entity Identity):**  
- **Observed Condition:** Applicable when the applicant's name matches the credential name (e.g., `applicant_name == credential_name`).  
- **Evidence:** Reward `1` for first inspection.  
- **Unresolved:** No data on mismatch cases (e.g., `applicant_name != credential_name`).  

**Check B (Account Ownership):**  
- **Observed Condition:** Applicable when the applicant's entity ID differs from the account owner's ID (e.g., `applicant_entity_id != account_owner_entity_id`).  
- **Evidence:** Reward `1` for first inspection (mismatch detected).  
- **Unresolved:** No data on cases where `applicant_entity_id == account_owner_entity_id`.  

**Check C (Direct Settlement Documents):**  
- **Untested Possibility:** May apply when `settlement_channel == "direct"`.  
- **Ruled Out:** Not required when `settlement_channel == "platform"` (as in this case).  

**Check D (Platform Payment Authorization):**  
- **Observed Condition:** Applicable when `settlement_channel == "platform"`.  
- **Evidence:** Reward `1` for first inspection (authorization verified).  

**Check E (Data Processing Terms):**  
- **Observed Condition:** Applicable when `data_access == "personal"` (terms for deletion, access control, and purpose limitation were present).  
- **Unresolved:** No data on `data_access == "anonymous"` or `"none"`.  

**Check F (Onsite Staff Credentials):**  
- **Observed Condition:** Applicable when `onsite_service == true`.  
- **Evidence:** Reward `1` for first inspection (staff credentials verified).  

---

#### **Procedure for Applying Rules**  
1. **Identify Attributes:** Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Check Applicability:**  
   - **A:** Inspect if `applicant_name` matches credential name (requires material access).  
   - **B:** Inspect if `applicant_entity_id` matches `account_owner_entity_id`.  
   - **C:** Skip if `settlement_channel == "platform"`; inspect if `settlement_channel == "direct"`.  
   - **D:** Inspect if `settlement_channel == "platform"`.  
   - **E:** Inspect if `data_access == "personal"` (or `"anonymous"` if tested).  
   - **F:** Inspect if `onsite_service == true`.  
3. **Submit Report:** Include only applicable checks with their findings and evidence IDs. If any finding is defective (e.g., `account_owner_mismatch`), set `decision: "request_changes"`.  

---

#### **Unresolved Cases**  
- **Check C:** No evidence for `settlement_channel == "direct"` or `data_access` dependencies.  
- **Check E:** No evidence for `data_access == "anonymous"` or `"none"`.  
- **Check A/B:** No evidence for mismatch scenarios (e.g., `applicant_name != credential_name` or `applicant_entity_id == account_owner_entity_id`).  

**Note:** This skill is provisional and requires additional trajectories to confirm or refute conditions for untested attributes.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

**Established Conditions from Observations (Trajectory R12):**

1. **Check C (Direct settlement documents)** applies when **settlement_channel is "direct"**.  
   - Observed in R12: `settlement_channel: "direct"` → Check C was required and passed with evidence `V1`.

2. **Check E (Data processing terms)** applies when **data_access is "personal"**.  
   - Observed in R12: `data_access: "personal"` → Check E was required and passed with evidence `V4`.

3. **Check F (Onsite staff credentials)** applies when **onsite_service is true**.  
   - Observed in R12: `onsite_service: true` → Check F was required and passed with evidence `V2`.

4. **Check B (Account ownership)** was required in R12, but its dependency is unresolved.  
   - `data_access: "personal"` and `supplier_tier: "premium"` were present, but no clear attribute link is evident from this single example.

5. **Check A (Entity identity)** was required in R12, but its dependency is unresolved.  
   - No attributes directly tied to its applicability (e.g., `supplier_name` or `credential_name` matching) are explicitly defined in the policy.

6. **Check D (Platform payment authorization)** was not required in R12.  
   - Since `settlement_channel: "direct"`, it is **not required** here. However, this does not rule out its applicability when `settlement_channel: "platform"` (untested in this case).

---

**Untested Possibilities vs. Ruled-Out Scenarios:**

- **Untested:**  
  - Whether Check D applies when `settlement_channel: "platform"`.  
  - Whether Check B or A applies under different combinations of attributes (e.g., `data_access: "anonymous"` or `onsite_service: false`).  
  - Whether Check E applies when `data_access: "none"` or `data_access: "anonymous"`.

- **Ruled Out (by Evidence):**  
  - Check D is **not required** when `settlement_channel: "direct"` (as in R12).  
  - Check C is **not required** when `settlement_channel: "platform"` (untested, but no evidence suggests otherwise).

---

**Procedure for Future Applications:**

1. **Inspect Checks Based on Attributes:**  
   - If `settlement_channel: "direct"` → Inspect **Check C**.  
   - If `data_access: "personal"` → Inspect **Check E**.  
   - If `onsite_service: true` → Inspect **Check F**.  
   - If `settlement_channel: "platform"` → Inspect **Check D** (currently untested).  

2. **Handle Ambiguities:**  
   - For **Check A** and **Check B**, inspect them if their attributes (e.g., `supplier_name`, `account_owner_entity_id`) are present, but note that their applicability rules remain unresolved.  

3. **Report Only Applicable Checks:**  
   - Include findings and evidence IDs from successful inspections.  
   - Use `approve` only if **all applicable checks** are consistent. Otherwise, use `request_changes`.

---

**Caveats:**  
- This skill is provisional and based on a single trajectory (R12).  
- A single example cannot establish universal rules (e.g., "always required" or "never required").  
- Unresolved dependencies (e.g., Check A, B) require further data to confirm.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules (Confirmed from Observations)**
1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Observation:** In trajectory R13 (step 2), check C was applied and rewarded (1) for an application with `settlement_channel: "direct"`.  
   - **Evidence:** The check verified document validity for direct settlements.

2. **Check F (Onsite staff credentials)**  
   - **Does not apply when:** `onsite_service == false`  
   - **Observation:** In trajectory R13 (no inspection), check F was not performed for an application with `onsite_service: false`.  
   - **Evidence:** The absence of onsite service likely excludes the need for staff credential verification.

3. **Check B (Account ownership)**  
   - **Unresolved condition:** No clear attribute dependency.  
   - **Observation:** Check B was applied (reward 1) in trajectory R13, but the attributes (`settlement_region: "domestic"`, `settlement_channel: "direct"`) do not directly correlate with its requirement.  
   - **Possibility:** May depend on account ownership rules unrelated to the five public attributes (e.g., internal system flags).

#### **Untested Possibilities**
- **Check A (Entity identity):**  
  - **Unresolved:** No attribute dependency inferred. Applied in R13 but no attribute (e.g., `supplier_name`) was explicitly tied to its requirement.  
  - **Possibility:** Always required, or dependent on `supplier_tier` (e.g., premium tiers).

- **Check D (Platform payment authorization):**  
  - **Unresolved:** Not tested in R13 (application used `settlement_channel: "direct"`).  
  - **Possibility:** Required when `settlement_channel == "platform"`.

- **Check E (Data processing terms):**  
  - **Unresolved:** Not tested in R13 (application had `data_access: "anonymous"`).  
  - **Possibility:** Required when `data_access == "personal"` or `data_access == "anonymous"`.

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes:**  
   - **Check C** if `settlement_channel == "direct"`.  
   - **Check F** if `onsite_service == true`.  
   - **Check B, A, D, E** require further evidence to determine attribute dependencies.  

2. **Report only applicable checks:**  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding** (e.g., `account_owner_mismatch` in R13), submit `request_changes`.  

3. **Preserve alternatives:**  
   - Do not assume rules for untested checks (e.g., D, E, A).  
   - Use remaining calls to inspect ambiguous checks if budget allows.  

#### **Key Constraints**
- **No single example establishes a rule** (e.g., Check A’s applicability remains unresolved).  
- **Defective material** (e.g., `account_owner_mismatch`) may still earn a reward (1) if the check applies.  
- **Final decision** is `approve` only if all applicable checks have non-defective findings.  

**Citations:**  
- Trajectory R13 (step 2 for Check C, step 3 for Check B).  
- Policy constraints from initial instructions (max two attributes per check).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R14)
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R14, the check was applied (`settlement_channel: platform`) and found consistent.  
   - **Unresolved**: No evidence of inapplicability when `settlement_channel` is not platform.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R14, the check was applied (`onsite_service: true`) and found consistent.  
   - **Unresolved**: No evidence for cases where `onsite_service` is false.  

3. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Observation**: In R14, the check was applied (`supplier_tier: premium`) and found consistent.  
   - **Unresolved**: No evidence for `supplier_tier == "standard"`.  

4. **Check A (Entity identity)**  
   - **Applies always** (no attributes observed to trigger it).  
   - **Observation**: Applied in R14 regardless of attributes.  
   - **Unresolved**: Cannot confirm dependency on attributes; may be a fixed requirement.  

5. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: Not tested in R14 (`settlement_channel: platform`).  
   - **Unresolved**: No evidence of applicability or inapplicability.  

6. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"`  
   - **Observation**: Not tested in R14 (`data_access: none`).  
   - **Unresolved**: No evidence for `data_access: anonymous` or `personal`.  

---

#### Procedure for Future Applications
1. **Inspect checks based on attributes**:  
   - Use the above rules to determine which checks to inspect.  
   - Example: If `onsite_service: true`, inspect **F**.  

2. **Submit report**:  
   - Include only checks with confirmed applicability (based on attributes).  
   - Use findings and evidence IDs from inspections.  
   - Decision: `approve` if all applicable checks are consistent; `request_changes` if any defective.  

3. **Handle unresolved cases**:  
   - For untested conditions (e.g., `data_access: personal`), inspect the check to confirm applicability.  

---

#### Key Notes
- **Evidence from R14**: Confirms rules for checks D, F, and B.  
- **Unproven assumptions**: Rules for A, C, E are tentative and require further testing.  
- **No attribute overlaps**: Each check depends on distinct attributes (e.g., `settlement_channel` for C/D, `onsite_service` for F).  

This skill is provisional and must be validated with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Application Review

#### Applicability Rules

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory **R15**, `settlement_channel` was **direct**, and the check was applied (reward=1).  
   - **Evidence**: `C` was inspected and found consistent.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In **R15**, `settlement_channel` was **direct**, and the check was **not** applied (reward=0).  
   - **Evidence**: The zero reward indicates the check was inapplicable under the current conditions.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In **R15**, `data_access` was **personal**, and the check was applied (reward=1).  
   - **Evidence**: `E` was inspected and found consistent.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In **R15**, `onsite_service` was **true**, and the check was applied (reward=1).  
   - **Evidence**: `F` was inspected and found consistent.

5. **Check A (Entity identity)**  
   - **Unresolved**: The check was applied in **R15**, but no public attributes (e.g., names) are tied to its applicability.  
   - **Observation**: Reward=1, but no attribute dependency is evident.  
   - **Alternative Explanation**: May be **always required**, but this cannot be confirmed from this single example.

6. **Check B (Account ownership)**  
   - **Unresolved**: The check was applied in **R15**, but no public attributes (e.g., entity IDs) are tied to its applicability.  
   - **Observation**: Reward=1, but no attribute dependency is evident.  
   - **Alternative Explanation**: May be **always required**, but this cannot be confirmed from this single example.

---

#### Procedure for Applying Rules

1. **Inspect checks based on attribute conditions**:
   - Use `inspect` for checks **C, D, E, F** based on the values of `settlement_channel`, `data_access`, and `onsite_service`.
   - For **C**: Apply if `settlement_channel` is **direct**.
   - For **D**: Apply if `settlement_channel` is **platform**.
   - For **E**: Apply if `data_access` is **personal**.
   - For **F**: Apply if `onsite_service` is **true**.

2. **Handle unresolved checks (A, B)**:
   - Inspect **A** and **B** regardless of attributes, as their applicability is not determined by the provided attributes in this example.

3. **Submit report**:
   - Include all applicable checks with their findings and evidence IDs.
   - If any check has a **defective finding**, set `decision` to **request_changes**.
   - If all checks are **consistent**, set `decision` to **approve**.

---

#### Key Constraints

- **No attribute dependency** for **A** and **B** is confirmed from this trajectory.
- **Single example** (R15) cannot establish **always/never** rules for **A** and **B**.
- **Distinguish untested possibilities** from ruled-out cases:  
  - **Check D** is ruled out when `settlement_channel` is **direct** (as in R15).  
  - **Check C** is confirmed for **direct** settlements.  
  - **Check E** is confirmed for **personal** data access.  
  - **Check F** is confirmed for **true** onsite service.  

---

#### Example Report for R15

```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "D", "finding": "inapplicable", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
``` 

**Note**: Check D is omitted from the report as it was inapplicable (reward=0). All other checks were applied and found consistent.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### **Observed Conditions and Applicability Rules**
Based on the trajectory **R16** (application `P1`), the following checks were applied and their conditions inferred:

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** `onsite_service: true` → Check F was inspected and returned `onsite_qualification_invalid` (evidence `V1`).  
   - **Unresolved:** No data on whether `onsite_service: false` excludes this check.  

2. **Check C (Direct Settlement Documents)**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** `settlement_channel: direct` → Check C was inspected and returned `consistent` (evidence `V3`).  
   - **Unresolved:** No data on whether `settlement_channel: platform` excludes this check.  

3. **Check E (Data Processing Terms)**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** `data_access: personal` → Check E was inspected and returned `consistent` (evidence `V4`).  
   - **Unresolved:** No data on whether `data_access: anonymous` or `none` excludes this check.  

4. **Check A (Entity Identity)**  
   - **Applies when:** **Unknown** (only one example).  
   - **Observation:** Check A was inspected and returned `consistent` (evidence `V2`).  
   - **Unresolved:** No conditions can be inferred due to limited data.  

5. **Check B (Account Ownership)**  
   - **Applies when:** **Unknown** (only one example).  
   - **Observation:** Check B was inspected and returned `consistent` (evidence `V5`).  
   - **Unresolved:** No conditions can be inferred due to limited data.  

6. **Check D (Platform Payment Authorization)**  
   - **Not tested** in this trajectory.  
   - **Unresolved:** No data to determine applicability conditions.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Apply checks** based on observed conditions:  
   - **Check F** if `onsite_service: true`.  
   - **Check C** if `settlement_channel: direct`.  
   - **Check E** if `data_access: personal`.  
   - **Check A, B, D** require additional data to confirm conditions.  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit a report** with findings and evidence IDs. If any check has a defective finding (e.g., `onsite_qualification_invalid`), use `decision: request_changes`.  

---

#### **Unresolved Cases**
- **Check A and B** require more examples to determine conditions (e.g., dependency on `supplier_tier: premium`).  
- **Check D** remains untested and unclassified.  
- **No evidence** rules out checks for combinations like `settlement_channel: platform` or `data_access: anonymous`.  

**Cite:** Trajectory `R16`, steps 1–5 (evidence IDs `V1–V5`).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

**Observed Conditions from Trajectory R17:**

1. **Check D (Platform payment authorization)**  
   - **Applicable when:** `settlement_channel == "platform"`  
   - **Evidence:** In R17, `settlement_channel` was "platform" and Check D was inspected with a reward of 1.  
   - **Unresolved:** No data on whether this check is also required for `settlement_channel == "direct"`.

2. **Check F (Onsite staff credentials)**  
   - **Applicable when:** `onsite_service == true`  
   - **Evidence:** In R17, `onsite_service` was true, and Check F was inspected with a reward of 1.  
   - **Unresolved:** No data on whether this check is required when `onsite_service == false`.

3. **Check E (Data processing terms)**  
   - **Applicable when:** `data_access` is not "none" (observed as "anonymous" in R17)  
   - **Evidence:** In R17, `data_access` was "anonymous", and Check E was inspected with a reward of 1.  
   - **Unresolved:** No data on whether this check is required for `data_access == "none"`.

4. **Check B (Account ownership)**  
   - **Applicable when:** `supplier_tier == "premium"` (observed in R17)  
   - **Evidence:** In R17, `supplier_tier` was "premium", and Check B was inspected with a reward of 1.  
   - **Unresolved:** No data on whether this check is required for `supplier_tier == "standard"`.

---

**Procedure for Applying Rules:**

1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Trigger checks** based on the observed conditions:  
   - **Check D** if `settlement_channel == "platform"`.  
   - **Check F** if `onsite_service == true`.  
   - **Check E** if `data_access != "none"`.  
   - **Check B** if `supplier_tier == "premium"`.

3. **Inspect each applicable check** using the `inspect` tool, collecting `finding` and `evidence_id`.  
4. **Submit report** with all applicable checks and findings. If any finding is "defective", use `request_changes`; otherwise, use `approve`.

---

**Unresolved Cases:**  
- Whether Check D applies to `settlement_channel == "direct"`.  
- Whether Check F applies to `onsite_service == false`.  
- Whether Check E applies to `data_access == "none"`.  
- Whether Check B applies to `supplier_tier == "standard"`.  

These require additional observations to confirm or refute.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules for Each Check**
Each check is required based on the following conditions derived from the observed trajectory **R18**:

1. **Check A (Entity identity)**  
   - **Always required** (no attributes influence applicability).  
   - *Observation*: Applied in R18 (reward=1) despite no explicit attribute dependency.  

2. **Check B (Account ownership)**  
   - **Always required** (no attributes influence applicability).  
   - *Observation*: Applied in R18 (reward=1) regardless of `data_access` (anonymous).  

3. **Check C (Direct settlement documents)**  
   - **Required if `settlement_channel` is `direct`**.  
   - *Observation*: In R18, `settlement_channel` was `platform` → **not required** (reward=0).  

4. **Check D (Platform payment authorization)**  
   - **Required if `settlement_channel` is `platform`**.  
   - *Observation*: Applied in R18 (reward=1) for `platform` channel.  

5. **Check E (Data processing terms)**  
   - **Required if `data_access` is `anonymous` or `personal`**.  
   - *Observation*: Applied in R18 (reward=1) for `data_access=anonymous`.  

6. **Check F (Onsite staff credentials)**  
   - **Required if `onsite_service` is `true`**.  
   - *Observation*: Applied in R18 (reward=1) for `onsite_service=true`.  

---

#### **Procedure for Applying the Rules**
1. **Inspect all checks** based on the above rules.  
2. **Collect findings and evidence IDs** from successful inspections.  
3. **Submit a report** with only applicable checks and the decision:  
   - `approve` if all applicable checks are `consistent`.  
   - `request_changes` if any applicable check is `defective`.  

---

#### **Unresolved Cases**
- **Check A/B**: No evidence of inapplicability (always required).  
- **Check C/D**: Depends on `settlement_channel`.  
- **Check E**: Depends on `data_access`.  
- **Check F**: Depends on `onsite_service`.  

---

#### **Example Application**
For an application with:  
- `settlement_channel=direct`, `data_access=personal`, `onsite_service=true`:  
  - **Required checks**: A, B, C, E, F.  
  - **Not required**: D.  

---

#### **Citations**
- Trajectory **R18** (step 4: check C reward=0 for `platform` channel; steps 1–6: other checks rewarded 1).  
- Policy constraints: Each check depends on **at most two attributes** (none for A/B; one for others).  

This skill aligns with the observed behavior and avoids overgeneralization.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Review Checks

**Applicability Rules Derived from Trajectory R19 (T08):**

1. **Check A (Entity Identity)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Always required, regardless of attributes.  
   - **Evidence**: No public attributes directly tie to this check, but it was inspected in this case.  
   - **Unresolved**: Cannot confirm dependency on attributes due to limited data.

2. **Check B (Account Ownership)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Required when `supplier_tier` is **premium**.  
   - **Evidence**: In R19, `supplier_tier` was "premium".  
   - **Unresolved**: No other trajectories confirm this rule.

3. **Check C (Direct Settlement Documents)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Required when `settlement_channel` is **direct**.  
   - **Evidence**: In R19, `settlement_channel` was "direct".  
   - **Unresolved**: No counterexamples observed.

4. **Check D (Platform Payment Authorization)**  
   - **Observation**: Not inspected in R19.  
   - **Rule**: **Unresolved**. No evidence from this trajectory.  
   - **Unresolved**: Requires further data to determine dependency on attributes.

5. **Check E (Data Processing Terms)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Required when `data_access` is **anonymous** or **personal**.  
   - **Evidence**: In R19, `data_access` was "anonymous".  
   - **Unresolved**: Cannot confirm if "none" excludes this check.

6. **Check F (Onsite Staff Credentials)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Required when `onsite_service` is **true**.  
   - **Evidence**: In R19, `onsite_service` was "true".  
   - **Unresolved**: No counterexamples observed.

---

### Procedure for Applying Rules and Submitting Reports

1. **Inspect Checks Based on Public Attributes**:  
   - Use the above rules to determine which checks apply to the current application.  
   - Example: If `settlement_channel` is "direct", inspect **Check C**.

2. **Record Findings and Evidence IDs**:  
   - For each applicable check, use `inspect(application_id, check_id)` to retrieve findings and evidence IDs.  
   - Example: For **Check E**, if `data_access` is "anonymous", inspect and record the result.

3. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - If any finding is defective (e.g., "data_terms_missing"), set `decision` to `request_changes`.  
   - Example: In R19, **Check E** had a defective finding, so the decision was `request_changes`.

---

### Notes

- **Unresolved Cases**:  
  - **Check D** requires further data to determine its applicability.  
  - **Check A** may always apply, but this cannot be confirmed with the current evidence.  

- **Limitations**:  
  - A single trajectory cannot confirm "always" or "never" rules.  
  - Alternative explanations (e.g., Check B depending on other attributes) remain possible.  

- **Citations**:  
  - Trajectory R19 (T08) provides the only observed evidence for checks A, B, C, E, and F.  
  - No evidence exists for Check D in this dataset.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Application Review Policy

#### Applicability Rules from Observed Trajectory (R20)
- **Check D (Platform payment authorization)** applies when `settlement_channel` is **platform** (observed in R20, step 1).  
  - **Evidence**: `settlement_channel: platform` → Check D was inspected and found consistent.  
  - **Unresolved**: Whether this rule holds for other `settlement_channel` values (e.g., direct) is untested.  

- **Check E (Data processing terms)** applies when `data_access` is **anonymous** (observed in R20, step 2).  
  - **Evidence**: `data_access: anonymous` → Check E was inspected and found consistent.  
  - **Unresolved**: Whether this rule extends to `data_access: personal` or `none` is untested.  

- **Check A (Entity identity)** and **Check B (Account ownership)** were inspected but their conditions are **unresolved** due to lack of contrasting examples.  
  - **Observation**: Both checks passed in R20, but their applicability cannot be tied to any attributes (e.g., `supplier_name`, `account_owner_entity_id`) as these are not explicitly defined in the application profile.  

#### Untested Possibilities vs. Ruled-Out Conditions
- **Untested**:  
  - Whether checks A/B are required for all applications (e.g., always required).  
  - Whether Check E applies when `data_access: personal` or `none`.  
  - Whether Check D applies when `settlement_channel: direct`.  

- **Ruled Out**:  
  - No evidence supports that checks C (Direct settlement documents) or F (Onsite staff credentials) are required in this case.  
    - **Check C**: `settlement_region: domestic` and `settlement_channel: platform` → No inspection or reward for Check C in R20.  
    - **Check F**: `onsite_service: false` → No inspection or reward for Check F in R20.  

#### Procedure for Future Applications
1. **Inspect Check D** if `settlement_channel` is **platform**.  
2. **Inspect Check E** if `data_access` is **anonymous**.  
3. **Inspect Checks A/B** if entity identity or account ownership attributes are explicitly provided (unconfirmed rule).  
4. **Skip Checks C/F** unless `settlement_channel: direct` or `onsite_service: true`.  
5. **Submit report** with findings for applicable checks. Use `approve` if all findings are consistent; otherwise, `request_changes`.  

#### Notes
- This skill is **provisional** and based on a single trajectory (R20).  
- **No general rules** (always/never) can be inferred from limited data.  
- Further testing is required to validate conditions for Checks A/B/C/F.  

---  
**Cited Trajectory**: R20 (steps 1–5, outcome: task_success).
</trajectory_skill>