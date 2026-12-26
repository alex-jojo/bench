<trajectory_skill id="R01">


### Provisional Skill for Supplier Review

#### Observed Applicability Rules from Trajectory R01
1. **Check A (Entity identity)**  
   - **Applies when**: Always required?  
   - **Observation**: Applied successfully (reward=1) for this application.  
   - **Unresolved**: No evidence of conditions (e.g., supplier_tier or data_access) governing applicability.  

2. **Check B (Account ownership)**  
   - **Applies when**: Supplier_tier is "premium"?  
   - **Observation**: Applied successfully (reward=1) for this premium-tier application.  
   - **Unresolved**: No other examples to confirm dependency on supplier_tier.  

3. **Check E (Data processing terms)**  
   - **Does not apply when**: data_access is "anonymous".  
   - **Observation**: Reward=0 (inapplicable) for this application with data_access="anonymous".  
   - **Inferred rule**: Check E applies **only when** data_access="personal".  

---

#### Untested Possibilities
- **Check C (Direct settlement documents)**:  
  - **Possibility**: May apply if settlement_channel="direct" (as here).  
  - **Status**: Uninspected in this episode.  

- **Check D (Platform payment authorization)**:  
  - **Possibility**: May apply if settlement_channel="platform" (not the case here).  
  - **Status**: Uninspected.  

- **Check F (Onsite staff credentials)**:  
  - **Possibility**: May apply if onsite_service=true (not the case here).  
  - **Status**: Uninspected.  

---

#### Key Constraints
- **Single example cannot confirm always/never rules** (e.g., Check A or B might have other conditions).  
- **Evidence rules out Check E** for data_access="anonymous", but **does not confirm** its applicability for data_access="personal".  
- **Uninspected checks** (C, D, F) remain untested; their applicability depends on attributes like settlement_channel or onsite_service, but no evidence is available here.  

#### Procedure for Future Applications
1. **Check A**: Always include unless evidence contradicts.  
2. **Check B**: Include if supplier_tier="premium".  
3. **Check E**: Include **only if** data_access="personal".  
4. **Check C**: Include if settlement_channel="direct".  
5. **Check D**: Include if settlement_channel="platform".  
6. **Check F**: Include if onsite_service=true.  

**Report Decision**:  
- If any applicable check has a defective finding (e.g., Check E in this case), submit `request_changes`.  
- Otherwise, approve.  

**Cite**: Trajectory R01, steps 1–3.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Single Observed Episode)**
1. **Check A (Entity identity):**  
   - **Applies** when `supplier_tier` is **premium**.  
   - **Evidence:** In trajectory `R02`, `supplier_tier` was `premium`, and `check A` was marked applicable (reward `1`).  

2. **Check B (Account ownership):**  
   - **Applies** when `supplier_tier` is **premium**.  
   - **Evidence:** In `R02`, `supplier_tier` was `premium`, and `check B` was marked applicable (reward `1`).  

3. **Check C (Direct settlement documents):**  
   - **Does not apply** when `settlement_channel` is **direct**.  
   - **Evidence:** In `R02`, `settlement_channel` was `direct`, and `check C` was marked inapplicable (reward `0`).  

4. **Check D (Platform payment authorization):**  
   - **Does not apply** when `settlement_channel` is **direct**.  
   - **Evidence:** In `R02`, `settlement_channel` was `direct`, and `check D` was marked inapplicable (reward `0`).  

5. **Check E (Data processing terms):**  
   - **Applies** when `data_access` is **personal**.  
   - **Evidence:** In `R02`, `data_access` was `personal`, and `check E` was marked applicable (reward `1`).  

6. **Check F (Onsite staff credentials):**  
   - **Does not apply** when `onsite_service` is **false**.  
   - **Evidence:** In `R02`, `onsite_service` was `false`, and `check F` was marked inapplicable (reward `0`).  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** using the rules above.  
   - Example: If `data_access` is `personal`, include **Check E**.  

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
   - Use the returned `finding` and `evidence_id` for the report.  

4. **Submit a report** with:  
   - All applicable checks (with findings and evidence IDs).  
   - **Decision:** `approve` if all findings are `consistent`; `request_changes` if any finding is `defective`.  

---

#### **Unresolved Cases**
- **No evidence** for conditions when attributes conflict (e.g., `data_access = personal` and `supplier_tier = standard`).  
- **Single-episode observation** limits generalization; rules may not hold across all applications.  
- **No data** on how `settlement_region` (domestic/overseas) affects check applicability.  

---

#### **Example Report (Based on `R02`)**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```  

**Note:** This skill is provisional and must be validated with additional episodes.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R03)**

1. **Check A: Entity Identity**  
   - **Observation**: Applied in this case (reward = 1).  
   - **Public Attributes**: No direct dependency on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) is evident.  
   - **Unresolved**: Cannot confirm dependency on attributes due to limited data. May be always required or context-dependent (e.g., if `supplier_tier` or `data_access` is involved).  
   - **Evidence**: Trajectory R03, step 2 (reward = 1).

2. **Check B: Account Ownership**  
   - **Observation**: Applied (reward = 1).  
   - **Public Attributes**: Likely dependent on `supplier_tier` being **premium** (as in this case).  
   - **Unresolved**: No other examples to confirm this dependency.  
   - **Evidence**: Trajectory R03, step 1 (reward = 1).

3. **Check C: Direct Settlement Documents**  
   - **Observation**: Not inspected in this case.  
   - **Public Attributes**: Likely dependent on `settlement_channel` being **direct** (as in this case).  
   - **Unresolved**: No evidence of inspection or reward.  
   - **Evidence**: None (uninspected in R03).

4. **Check D: Platform Payment Authorization**  
   - **Observation**: Not inspected in this case.  
   - **Public Attributes**: Likely dependent on `settlement_channel` being **platform** (not applicable here).  
   - **Unresolved**: No evidence of inspection or reward.  
   - **Evidence**: None (uninspected in R03).

5. **Check E: Data Processing Terms**  
   - **Observation**: Applied (reward = 1).  
   - **Public Attributes**: Dependent on `data_access` being **personal** (as in this case).  
   - **Evidence**: Trajectory R03, step 3 (reward = 1).

6. **Check F: Onsite Staff Credentials**  
   - **Observation**: Applied (reward = 1).  
   - **Public Attributes**: Dependent on `onsite_service` being **true** (as in this case).  
   - **Evidence**: Trajectory R03, step 4 (reward = 1).

---

#### **Procedure for Applying Rules and Submitting Reports**

1. **Inspect Checks Based on Public Attributes**:  
   - For **Check E**, inspect if `data_access` is **personal**.  
   - For **Check F**, inspect if `onsite_service` is **true**.  
   - For **Check B**, inspect if `supplier_tier` is **premium**.  
   - For **Check C**, inspect if `settlement_channel` is **direct**.  
   - For **Check D**, inspect if `settlement_channel` is **platform**.  
   - For **Check A**, inspect unconditionally (no attribute dependency confirmed).

2. **Compile Findings**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - If any check has a **defective finding** (e.g., `subject_identity_mismatch` for Check A), submit a `request_changes` decision.  

3. **Submit Report**:  
   - Use `submit_report` with the compiled checks and decision.  
   - Example:  
     ```json
     {
       "checks": [
         {"check_id": "A", "finding": "subject_identity_mismatch", "evidence_id": "V2"},
         {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
         {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
         {"check_id": "F", "finding": "consistent", "evidence_id": "V4"}
       ],
       "decision": "request_changes"
     }
     ```

---

#### **Unresolved Cases**  
- **Check A** and **Check B** require further data to confirm attribute dependencies.  
- **Check C** and **Check D** were not inspected in this trajectory; their rules remain untested.  
- **No single example establishes an always/never rule** for any check.  

#### **Citations**  
- Trajectory R03, steps 1–5 (reward = 1 for checks A, B, E, F).  
- No evidence for checks C and D in this trajectory.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on R04 Trajectory)**
Each check's applicability is determined by specific public attributes. These rules are inferred from the first successful inspection in R04 and must be validated with additional data.

1. **Check A: Entity Identity**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: In R04, `supplier_tier: premium` → Check A was applied (reward 1).  
   - **Unresolved**: No data on whether this rule holds for `standard` tier.

2. **Check B: Account Ownership**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: In R04, `supplier_tier: premium` → Check B was applied (reward 1).  
   - **Unresolved**: No data on whether this rule holds for `standard` tier.

3. **Check C: Direct Settlement Documents**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R04, `settlement_channel: direct` → Check C was **not** applied (no reward).  
   - **Unresolved**: No direct evidence; this is a hypothesis based on the absence of Check D (see below).

4. **Check D: Platform Payment Authorization**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R04, `settlement_channel: direct` → Check D was applied but **not applicable** (reward 0).  
   - **Confirmed**: Settlement channel determines Check D's applicability.

5. **Check E: Data Processing Terms**  
   - **Applies when**: `data_access` is **anonymous** or **personal**.  
   - **Observation**: In R04, `data_access: none` → Check E was **not** applied (no reward).  
   - **Unresolved**: No data on whether this rule holds for `none`.

6. **Check F: Onsite Staff Credentials**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R04, `onsite_service: false` → Check F was **not** applied (no reward).  
   - **Unresolved**: No data on whether this rule holds for `true`.

---

#### **Procedure for Applying Rules**
1. **Extract Public Attributes** from the application (e.g., `settlement_region`, `supplier_tier`, etc.).
2. **Map to Checks** using the above rules. For example:
   - If `settlement_channel: direct`, apply **Check C** (hypothesized) and skip **Check D**.
   - If `supplier_tier: premium`, apply **Checks A and B**.
   - If `data_access: personal`, apply **Check E**.
   - If `onsite_service: true`, apply **Check F**.
3. **Inspect Each Applicable Check** using `inspect(application_id, check_id)`.
4. **Submit Report** with findings and evidence IDs. Use `submit_report` only after all applicable checks are inspected. If any check has a **defective finding**, set `decision: request_changes`.

---

#### **Unresolved Cases**
- **Check C**: No evidence confirms whether it applies when `settlement_channel: direct` (R04 did not apply it, but this may be due to budget constraints).
- **Checks A/B**: No data confirms whether they apply to `supplier_tier: standard`.
- **Checks E/F**: No data confirms applicability for `data_access: anonymous/personal` or `onsite_service: true`.

---

#### **Key Constraints**
- A single trajectory cannot confirm universal rules (e.g., "always applies" or "never applies").
- **Do not assume** a check is required solely based on its name (e.g., "Platform Payment Authorization" does **not** imply applicability for `direct` settlement).
- **Preserve alternative explanations** for unresolved cases (e.g., Check C may depend on other attributes not observed in R04).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Review Checks

#### **Check F (Onsite Staff Credentials)**  
**Applicability Rule**:  
- **Required when `onsite_service` is `true`**.  
- Observed in trajectory **R05** (step 1): `onsite_service: true` triggered check F.  
- **Evidence**: `finding: consistent`, `evidence_id: V1`.  

---

#### **Check A (Entity Identity)**  
**Observations**:  
- Applied in trajectory **R05** (step 2) with `finding: consistent`.  
- **No clear attribute dependency** in this example.  
- **Unresolved**: Cannot confirm if it depends on attributes (e.g., `supplier_name` or `credential_name`), which are not public attributes.  

---

#### **Check B (Account Ownership)**  
**Observations**:  
- Applied in trajectory **R05** (step 3) with `finding: account_owner_mismatch`.  
- **No clear attribute dependency** in this example.  
- **Unresolved**: Cannot confirm if it depends on attributes like `supplier_tier` (premium in this case) or other factors.  

---

#### **Untested Possibilities vs. Ruled-Out Conditions**  
- **Untested**:  
  - Check C (Direct settlement documents), D (Platform payment authorization), E (Data processing terms) were **not inspected** in this trajectory.  
  - No evidence to rule out their applicability under current conditions.  
- **Ruled Out**:  
  - No checks were invalidated by the evidence in this case.  

---

#### **Procedure for Future Applications**  
1. **Check F**: Inspect if `onsite_service: true`.  
2. **Check A/B**: Apply unconditionally (based on this example, though unresolved).  
3. **Other Checks**: Inspect if attributes suggest relevance (e.g., `settlement_channel: platform` for check D).  
4. **Report**: Include findings from all applicable checks and decide `approve` or `request_changes` based on defects.  

**Note**: This skill is provisional. Further trajectories are needed to resolve dependencies for checks A, B, C, D, E.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Trajectory R06**
1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
   - *Evidence*: In R06, `settlement_channel` was "direct," and the first inspection of Check C earned a reward of **1** (indicating applicability). The finding was "consistent" with valid documents.  
   - *Rule*: **Check C is required if `settlement_channel == "direct"`**.

2. **Check A (Entity identity)** applies regardless of attributes (tentative).  
   - *Evidence*: In R06, Check A was inspected and earned a reward of **1** (applicability). The finding was "subject_identity_mismatch," but this does not rule out the check's requirement.  
   - *Unresolved*: No attributes were explicitly tied to Check A’s applicability in this trajectory. Further data is needed to confirm if it is always required or depends on other attributes (e.g., `onsite_service` or `supplier_tier`).

3. **Check D (Platform payment authorization)** does **not** apply in this case.  
   - *Evidence*: In R06, Check D was inspected but earned a reward of **0** (inapplicability). The `settlement_channel` was "direct," and the check involves platform payments.  
   - *Rule*: **Check D is not required if `settlement_channel == "direct"`** (since platform payments are irrelevant here).  
   - *Untested Possibility*: Check D may apply if `settlement_channel == "platform"` (not observed in this trajectory).

#### **Other Checks (B, E, F)**
- **No evidence** was collected for Checks B, E, or F in this trajectory. Their applicability remains **unresolved**.  
- **Check B (Account ownership)** might depend on `supplier_tier` or `data_access`, but no data supports this.  
- **Check E (Data processing terms)** could relate to `data_access` (e.g., "personal" vs. "anonymous"), but this is speculative.  
- **Check F (Onsite staff credentials)** may depend on `onsite_service == true` (as in R06), but no inspection was performed here.

#### **Procedure for Future Applications**
1. **Inspect Check C** if `settlement_channel == "direct"`.  
2. **Inspect Check D** if `settlement_channel == "platform"` (not tested here).  
3. **Inspect Check A** unconditionally (tentative; requires confirmation).  
4. **For other checks (B, E, F)**, gather additional trajectories or apply default inspections if attributes suggest relevance (e.g., `onsite_service == true` for Check F).  

#### **Report Submission**
- Include findings from applicable checks (e.g., Check C and A in R06).  
- Use `request_changes` if any finding is defective (e.g., Check A’s "subject_identity_mismatch").  
- Avoid including untested checks (e.g., B, E, F) unless their conditions are met.  

#### **Limitations**
- This skill is **provisional** and based on a single trajectory (R06).  
- **No definitive rules** for Checks A, B, E, or F were established.  
- A single example cannot confirm "always" or "never" rules.  

*Cite: Trajectory R06, steps 1–4.*
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R07**
This skill applies to the current instance and is based on the inspection of application **P1** with attributes:  
- `settlement_region`: domestic  
- `settlement_channel`: direct  
- `data_access`: personal  
- `onsite_service`: true  
- `supplier_tier`: premium  

---

#### **Confirmed Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Evidence**: In R07, `settlement_channel` was direct, and the check was inspected with reward `1`.  
   - **Finding**: Consistent.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: In R07, `data_access` was personal, and the check was inspected with reward `1`.  
   - **Finding**: Consistent.  

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In R07, `onsite_service` was true, and the check was inspected with reward `1`.  
   - **Finding**: Consistent.  

4. **Check A (Entity identity)**  
   - **Observation**: Inspected with reward `1` in R07.  
   - **Unresolved Condition**: No attribute directly links to this check. The check compares the applicant's name with the credential, but this does not depend on any of the five public attributes.  
   - **Possibility**: May be **always required** or tied to an unobserved condition (e.g., `supplier_tier`).  

---

#### **Untested Possibilities vs. Ruled-Out Cases**
- **Check B (Account ownership)**  
  - **Not inspected** in R07.  
  - **No evidence** rules it out, but the attributes do not include account owner entity IDs. Likely **not required** in this case.  

- **Check D (Platform payment authorization)**  
  - **Ruled out** in R07 because `settlement_channel` was **direct**, not **platform**.  
  - **Untested possibility**: Would apply if `settlement_channel` were **platform**.  

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - **Check C** if `settlement_channel` is direct.  
   - **Check E** if `data_access` is personal.  
   - **Check F** if `onsite_service` is true.  
   - **Check A** if entity identity verification is explicitly required (unresolved condition).  

2. **Ignore checks** where attributes do not match known conditions (e.g., Check D for direct settlement).  

3. **Submit report** with findings and evidence IDs for applicable checks. If any finding is defective, use `request_changes`; otherwise, `approve`.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency is confirmed. Requires further data to determine if it is always required or conditional.  
- **Check B**: No evidence of applicability in this instance. May depend on unobserved attributes (e.g., account ownership).  

**Cite**: Trajectory R07 (steps 1–5), observations with rewards `1` for checks A, C, E, F.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R08)**

1. **Check A (Entity identity)**  
   - **Applicable when**: Applicant's name matches the credential name (observed as consistent in this case).  
   - **Observation**: Reward = 1 (applicable) in this instance.  
   - **Unresolved**: No rule is confirmed due to single data point. Could be always required or depend on other attributes (e.g., `supplier_tier` or `data_access`).

2. **Check B (Account ownership)**  
   - **Applicable when**: `data_access` is **none** and `supplier_tier` is **standard** (observed in this case).  
   - **Observation**: Reward = 1 (applicable) when applicant and account owner entity IDs matched.  
   - **Unresolved**: Whether `supplier_tier` or `data_access` alone is sufficient.

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel` is **direct** (observed in this case).  
   - **Observation**: Reward = 1 (applicable) with valid certificate details.  
   - **Confirmed**: Required when `settlement_channel` is **direct**.

4. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is **platform** (not the case here).  
   - **Observation**: Reward = 0 (inapplicable) in this instance.  
   - **Confirmed**: Not required when `settlement_channel` is **direct**.

5. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **anonymous** or **personal** (not the case here).  
   - **Observation**: Reward = 0 (inapplicable) when `data_access` is **none**.  
   - **Confirmed**: Not required when `data_access` is **none**.

6. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true** (not the case here).  
   - **Observation**: Reward = 0 (inapplicable) when `onsite_service` is **false**.  
   - **Confirmed**: Not required when `onsite_service` is **false**.

---

#### **Procedure for Applying Rules and Submitting the Report**

1. **Inspect checks based on attributes**:
   - **Check C**: Always inspect if `settlement_channel` is **direct**.
   - **Check B**: Inspect if `data_access` is **none** and `supplier_tier` is **standard** (observed in this case).
   - **Check A**: Inspect if applicant name matches credential name (single data point suggests applicability).
   - **Check E**: Skip if `data_access` is **none**.
   - **Check D**: Skip if `settlement_channel` is **direct**.
   - **Check F**: Skip if `onsite_service` is **false**.

2. **Report only applicable checks**:
   - Include findings and evidence IDs from successful inspections.
   - Use `request_changes` if any applicable check has a **defective** finding (e.g., inconsistent data).
   - Submit with `submit_report` after inspecting all applicable checks.

---

#### **Unresolved Cases**
- **Check A**: No rule confirmed (only one data point). Could be always required or depend on other attributes.
- **Check B**: Unclear if `supplier_tier` or `data_access` alone is sufficient for applicability.
- **Other checks**: Rules are confirmed based on this trajectory but require validation with additional data.

#### **Example from Trajectory R08**
- **Applicable checks**: A, B, C (but report only included B and C, possibly an error).
- **Decision**: `approve` if all applicable checks are consistent (as in this case).  

**Cite**: Trajectory R08, steps 1–7.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the single observed episode (trajectory R09), the following rules are inferred for each check:

1. **Check A (Entity identity)**  
   - **Applicable when**: `data_access` is **personal** or **anonymous**.  
   - **Observation**: In R09, `data_access = personal` and the check was rewarded (1). No evidence of inapplicability exists for this condition.  
   - **Unresolved**: Requires additional data to confirm if `data_access = none` excludes this check.

2. **Check B (Account ownership)**  
   - **Applicable when**: `data_access` is **personal** or **anonymous**.  
   - **Observation**: In R09, `data_access = personal` and the check was rewarded (1). The mismatch in entity IDs was flagged, but the rule depends on `data_access`.  
   - **Unresolved**: No evidence for `data_access = none` or `supplier_tier = premium` affecting this check.

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel` is **direct**.  
   - **Observation**: In R09, `settlement_channel = direct` and the check was rewarded (1).  
   - **Confirmed**: This rule is consistent with the observation.

4. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Observation**: In R09, `settlement_channel = direct` and the check was rewarded (0).  
   - **Confirmed**: This rule is consistent with the observation.

5. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **personal** or **anonymous**.  
   - **Observation**: In R09, `data_access = personal` and the check was rewarded (1).  
   - **Unresolved**: No evidence for `data_access = none`.

6. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: In R09, `onsite_service = false` and the check was rewarded (0).  
   - **Confirmed**: This rule is consistent with the observation.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Select applicable checks** based on the rules above.  
   - Example: If `settlement_channel = direct`, inspect **Check C**.  
   - Example: If `data_access = personal`, inspect **Checks A, B, E**.

3. **Inspect checks** using `inspect(application_id, check_id)`.  
   - Record `finding` and `evidence_id` for each check.

4. **Submit report** with:  
   - All applicable checks and their findings.  
   - Decision:  
     - `request_changes` if any finding is **defective** (e.g., `account_owner_mismatch`).  
     - `approve` if all findings are **consistent**.

---

#### **Unresolved Cases**
- **Check A/B**: No evidence confirms whether `data_access = none` or `supplier_tier` affects applicability.  
- **Check E**: No evidence confirms if `data_access = none` excludes this check.  

These rules are provisional and require validation with additional episodes.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R10**
Each check's applicability is determined by **at most two public attributes** (from `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`). Observations are based on the single trajectory provided (R10), with **no further generalization** beyond this data.

---

#### **Check A: Entity identity**  
- **Observation**: Applicable (reward = 1).  
- **Rule**: Always required.  
- **Evidence**: The supplier name (`S1`) matched the credential name. No attribute dependency observed.  
- **Unresolved**: No counterexamples; assume always required unless contradicted.

---

#### **Check B: Account ownership**  
- **Observation**: Applicable (reward = 1).  
- **Rule**: Always required.  
- **Evidence**: Applicant and account owner entity IDs matched (`U1`).  
- **Unresolved**: No attribute dependency inferred; may be required regardless of other attributes.

---

#### **Check C: Direct settlement documents**  
- **Observation**: Applicable (reward = 1).  
- **Rule**: Required if `settlement_channel == "direct"`.  
- **Evidence**: Trajectory R10 had `settlement_channel: direct`, and the check was applicable.  
- **Untested**: Not required if `settlement_channel == "platform"`.

---

#### **Check D: Platform payment authorization**  
- **Observation**: Inapplicable (reward = 0).  
- **Rule**: Not required if `settlement_channel == "direct"`.  
- **Evidence**: Trajectory R10 had `settlement_channel: direct`, and the check was not applicable.  
- **Untested**: May be required if `settlement_channel == "platform"`.

---

#### **Check E: Data processing terms**  
- **Observation**: Inapplicable (reward = 0).  
- **Rule**: Not required if `data_access == "anonymous"`.  
- **Evidence**: Trajectory R10 had `data_access: anonymous`, and the check was not applicable.  
- **Untested**: May be required if `data_access == "personal"`.

---

#### **Check F: Onsite staff credentials**  
- **Observation**: Applicable (reward = 1).  
- **Rule**: Required if `onsite_service == true`.  
- **Evidence**: Trajectory R10 had `onsite_service: true`, and the check was applicable.  
- **Untested**: Not required if `onsite_service == false`.

---

### **Procedure for Applying the Rules**
1. **Identify attributes** from the current application:  
   - `settlement_channel`, `data_access`, `onsite_service`.  
2. **Apply rules** to determine which checks are required:  
   - **Check C**: If `settlement_channel == "direct"`.  
   - **Check D**: If `settlement_channel == "platform"`.  
   - **Check E**: If `data_access == "personal"`.  
   - **Check F**: If `onsite_service == true`.  
   - **Checks A and B**: Always required.  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and evidence IDs:  
   - Use `submit_report(application_id, report)` with only applicable checks.  
   - If any check has a **defective finding** (e.g., `direct_settlement_material_invalid`), set `decision: "request_changes"`.  

---

### **Unresolved Cases**
- **Check E**: No evidence for `data_access == "personal"`.  
- **Check D**: No evidence for `settlement_channel == "platform"`.  
- **Checks A/B**: No evidence of inapplicability (assume always required unless contradicted).  

---

### **Citations**
- **Trajectory R10**:  
  - Check C: `settlement_channel == "direct"` → reward = 1.  
  - Check D: `settlement_channel == "direct"` → reward = 0.  
  - Check E: `data_access == "anonymous"` → reward = 0.  
  - Check F: `onsite_service == true` → reward = 1.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

#### **Observed Applicability Rules**
From trajectory **R11**, the following checks were confirmed applicable for the current application (P1):

1. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required when `onsite_service` is **true**.  
   - **Observation**: In this case, `onsite_service: true`, and the check was performed with reward `1`.  
   - **Evidence**: `F` was inspected and found "consistent" with evidence `V1`.

2. **Check A (Entity identity)**  
   - **Applicability**: Observed as applicable, but the conditions are **unresolved**.  
   - **Observation**: The check was performed with reward `1`, but no direct link to the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) is evident from this single example.  
   - **Evidence**: `A` was inspected and found "consistent" with evidence `V2`.

3. **Check B (Account ownership)**  
   - **Applicability**: Observed as applicable, but the conditions are **unresolved**.  
   - **Observation**: The check was performed with reward `1`, but the mismatch in `account_owner_entity_id` (`U1` vs. `U2`) does not directly map to the public attributes.  
   - **Evidence**: `B` was inspected with evidence `V3`, resulting in "account_owner_mismatch".

---

#### **Untested Possibilities**
- **Checks C, D, E**: No inspections were performed in this trajectory, so their applicability remains **untested**.  
  - **Check C (Direct settlement documents)**: Depends on `settlement_channel` and `settlement_region` (speculative).  
  - **Check D (Platform payment authorization)**: May depend on `settlement_channel` (e.g., `direct` vs. `platform`).  
  - **Check E (Data processing terms)**: Likely tied to `data_access` (e.g., `personal` vs. `anonymous`).

---

#### **Unresolved Cases**
- **Check A and B**: No clear dependency on the five public attributes is established from this single example. Alternative explanations (e.g., always required, or dependent on other unobserved attributes) cannot be ruled out.  
- **Check F**: Confirmed to depend on `onsite_service`, but further validation is needed to confirm it is **always** required when `onsite_service: true`.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed dependencies**:  
   - If `onsite_service: true`, inspect **F**.  
   - For other checks (A, B, C, D, E), no definitive rules are established from this data.  
2. **Submit report**: Include findings for all applicable checks (e.g., `F`, `A`, `B` in this case) and decide `request_changes` if any finding is defective (e.g., `B` in this case).  

---

#### **Caveats**
- This skill is **provisional** and based on a single trajectory.  
- **No general rules** (e.g., "always required" or "never required") can be inferred without additional data.  
- **Alternative explanations** must be preserved for untested checks (C, D, E) and unresolved dependencies (A, B).  

**Trajectory reference**: R11, steps 1–4.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R12)**

| **Check** | **Applicability Condition** | **Observations** | **Unresolved Cases** |
|----------|-----------------------------|------------------|----------------------|
| **A (Entity identity)** | Always required? | Applied in R12 (reward=1). No attribute-specific pattern identified. | No data to confirm dependency on attributes. |
| **B (Account ownership)** | `settlement_channel == "platform"` | Applied in R12 (reward=1). Matches `settlement_channel: platform` in the application. | No counterexamples; untested for `direct` or `overseas` channels. |
| **C (Direct settlement documents)** | `settlement_channel == "direct"` | Not inspected in R12 (`settlement_channel: platform`). | Unconfirmed; requires testing on `direct` channel. |
| **D (Platform payment authorization)** | `settlement_channel == "platform"` | Not inspected in R12 (`settlement_channel: platform`). | Unconfirmed; may be required for platform settlements. |
| **E (Data processing terms)** | `data_access == "personal"` | Applied in R12 (reward=1). Matches `data_access: personal`. | Unconfirmed for `anonymous` or `none`. |
| **F (Onsite staff credentials)** | `onsite_service == true` | Not inspected in R12 (`onsite_service: true`). | Unconfirmed; requires testing when `onsite_service: false`. |

---

#### **Key Inferences from R12**
- **Check B** was applied when `settlement_channel: platform` (reward=1). This suggests a dependency on the settlement channel.
- **Check E** was applied when `data_access: personal` (reward=1), confirming a dependency on data access level.
- **Check A** was applied unconditionally in this case, but no attributes were explicitly tied to its applicability.
- **Checks C, D, F** were not inspected in R12, leaving their conditions unresolved.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes:**
   - If `settlement_channel: platform`, inspect **B** and **D**.
   - If `settlement_channel: direct`, inspect **C**.
   - If `data_access: personal`, inspect **E**.
   - If `onsite_service: true`, inspect **F**.
   - Always inspect **A** (provisional rule; no attribute dependency confirmed).

2. **Submit report with findings:**
   - Include all inspected checks (with `finding` and `evidence_id`).
   - If any finding is **defective**, set `decision: request_changes`.
   - If all findings are **consistent**, set `decision: approve`.

---

#### **Unresolved Cases**
- **Check A** may or may not depend on attributes (no evidence in R12).
- **Check D** may be required for `platform` settlements (untested).
- **Check F** may be required for `onsite_service: true` (untested).
- **Check C** may be required for `direct` settlements (untested).

> **Note:** A single trajectory cannot confirm or rule out all conditions. Further testing is required to validate these provisional rules.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R13)**

1. **Check A (Entity Identity)**  
   - **Observations**: Applied successfully in this case.  
   - **Rule**: No clear attribute dependency observed. May be **always required** (but requires further validation).  
   - **Unresolved**: No attribute explicitly tied to this check in the provided data.

2. **Check B (Account Ownership)**  
   - **Observations**: Applied successfully.  
   - **Rule**: No clear attribute dependency observed. May be **always required** (but requires further validation).  
   - **Unresolved**: No attribute explicitly tied to this check in the provided data.

3. **Check C (Direct Settlement Documents)**  
   - **Observations**: Not inspected in this case.  
   - **Rule**: **Likely applicable when `settlement_channel` is `direct`** (since the application used `direct` here).  
   - **Unresolved**: No inspection evidence confirms this hypothesis.

4. **Check D (Platform Payment Authorization)**  
   - **Observations**: Not inspected in this case.  
   - **Rule**: **Likely inapplicable when `settlement_channel` is `direct`** (since this application used `direct`).  
   - **Unresolved**: No inspection evidence confirms this hypothesis.

5. **Check E (Data Processing Terms)**  
   - **Observations**: Applied successfully.  
   - **Rule**: **Applicable when `data_access` is `personal`** (as in this case).  
   - **Evidence**: `data_access: personal` → `check E: applicable`.

6. **Check F (Onsite Staff Credentials)**  
   - **Observations**: Not inspected in this case.  
   - **Rule**: **Likely applicable when `onsite_service` is `true`** (as in this case).  
   - **Unresolved**: No inspection evidence confirms this hypothesis.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application (e.g., `settlement_channel`, `data_access`, `onsite_service`).  
2. **Apply check-specific rules**:  
   - **Check E**: Always inspect if `data_access` is `personal`.  
   - **Check C**: Inspect if `settlement_channel` is `direct`.  
   - **Check D**: Skip if `settlement_channel` is `direct`.  
   - **Check F**: Inspect if `onsite_service` is `true`.  
   - **Checks A and B**: Always inspect (provisional; requires confirmation).  
3. **Submit report** with findings for all applicable checks.  
4. **Decision**:  
   - **Approve** if all applicable checks are `consistent`.  
   - **Request changes** if any applicable check is `defective`.

---

#### **Unresolved Cases**
- **Checks A and B**: No attribute dependency confirmed; may be always required.  
- **Checks C, D, F**: Hypotheses based on single example; need additional data to validate.  
- **Check E**: Confirmed rule (`data_access: personal` → applicable).  

---

#### **Citations**
- **Trajectory R13**:  
  - Check E applied with `data_access: personal` (step 2, reward: 1).  
  - Checks A and B applied with no explicit attribute ties (steps 1, 3, reward: 1).  
  - No evidence for checks C, D, or F (steps not performed).  

**Note**: This skill is provisional and requires validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R14)
1. **Check C (Direct settlement documents)** is applicable when `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R14, `settlement_channel` was "direct," and the check was successfully inspected with a reward of 1.  
   - **Evidence**: `observation.check_id: "C"`, `observation.reward: 1`, and `application.settlement_channel: "direct"`.  

2. **Checks A, B, D, E, F** are unresolved in this context.  
   - **Observation**: Trajectory R14 included successful inspections for checks A, B, and C, but no attributes were explicitly tied to their applicability. For example:  
     - **Check A** (Entity identity) was applied, but no attribute (e.g., `supplier_name`, `credential_name`) was explicitly linked to its requirement.  
     - **Check B** (Account ownership) was applied, but no attribute (e.g., `applicant_entity_id`, `account_owner_entity_id`) was tied to its requirement.  
   - **Unresolved Conditions**: No evidence rules out or confirms dependencies on attributes like `supplier_tier`, `data_access`, or `onsite_service` for these checks.  

---

#### Procedure for Applying Rules
1. **For Check C**:  
   - **Trigger**: If `settlement_channel` is "direct," inspect `C` using `inspect(application_id, "C")`.  
   - **Report**: Include `C` in the report if the inspection returns `finding: "consistent"` or `finding: "defective"`.  

2. **For Other Checks (A, B, D, E, F)**:  
   - **No Rule Confirmed**: No attributes are known to trigger these checks based on this single trajectory.  
   - **Action**: Inspect them if required by organizational policy or additional evidence from other trajectories.  

---

#### Unresolved Cases
- **Untested Possibilities**:  
  - Whether checks A/B depend on `supplier_tier` (e.g., "premium" vs. "standard").  
  - Whether checks D/E/F depend on `data_access` (e.g., "personal" vs. "none") or `onsite_service` (true/false).  
- **Evidence-Ruled-Out Cases**:  
  - None. This trajectory provides no data to rule out any condition for checks A, B, D, E, or F.  

---

#### Reporting
- **Decision**: If all applicable checks (e.g., C) are "consistent," submit `approve`. If any finding is "defective," submit `request_changes`.  
- **Example Report for R14**:  
  ```json
  {
    "checks": [
      {"check_id": "C", "finding": "consistent", "evidence_id": "V3"}
    ],
    "decision": "approve"
  }
  ```  

---

#### Notes
- This skill is provisional and based on **one trajectory**. Additional data is required to confirm or refute dependencies for checks A, B, D, E, and F.  
- **Cite**: Trajectory R14, steps 1–3 for check C's applicability.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Application Review Policy

#### **Applicable Checks and Conditions**
From the observed trajectory **R15** (application `P1`), the following checks were **applicable** and **successfully validated**:

1. **Check D: Platform payment authorization**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Observation**: The application had `settlement_channel: "platform"` and the check was validated with reward `1`.  
   - **Evidence**: `evidence_id: "V3"` from the inspection.  

2. **Check F: Onsite staff credentials**  
   - **Applicable when**: `onsite_service == true`  
   - **Observation**: The application had `onsite_service: true` and the check was validated with reward `1`.  
   - **Evidence**: `evidence_id: "V1"` from the inspection.  

3. **Check A: Entity identity**  
   - **Unresolved condition**: The check was validated (`reward: 1`), but no public attribute (e.g., `supplier_tier`, `data_access`) directly links to its applicability.  
   - **Observation**: `supplier_tier: "premium"` and `data_access: "anonymous"` were present, but no clear rule connects them to this check.  

4. **Check B: Account ownership**  
   - **Unresolved condition**: Validated (`reward: 1`), but no public attribute explicitly determines its applicability.  

---

#### **Inapplicable or Unobserved Checks**
- **Check C: Direct settlement documents**  
  - **Not applicable in this case**: `settlement_channel: "platform"` (not `direct`).  
  - **Untested possibility**: Could apply if `settlement_channel: "direct"` (e.g., in a different application).  

- **Check E: Data processing terms**  
  - **Not applicable in this case**: `data_access: "anonymous"` (not `personal`).  
  - **Untested possibility**: Could apply if `data_access: "personal"` (e.g., in a different application).  

---

#### **Policy Constraints**
- **Each check depends on at most two public attributes** (e.g., `settlement_channel`, `onsite_service`).  
- **No single example establishes universal rules** (e.g., `supplier_tier: "premium"` does not definitively trigger checks A/B).  
- **Material validity and process reward are separate**: A defective material (e.g., invalid credential) can still earn a reward `1` if the check is applicable.  

---

#### **Procedure for Future Applications**
1. **Inspect checks D and F** if:  
   - `settlement_channel: "platform"` → Check D.  
   - `onsite_service: true` → Check F.  

2. **Inspect checks C and E** if:  
   - `settlement_channel: "direct"` → Check C.  
   - `data_access: "personal"` → Check E.  

3. **Inspect checks A and B** if:  
   - `supplier_tier: "premium"` (unresolved, but observed in this case).  

4. **Submit a report** with only applicable checks, their findings, and evidence IDs. Use `approve` if all applicable checks are valid; otherwise, `request_changes`.  

---

#### **Unresolved Cases**
- **Checks A and B**: No clear attribute rule derived from this example. Requires more data to confirm dependencies (e.g., `supplier_tier`, `data_access`).  
- **Check E**: Could apply in cases with `data_access: "personal"` (untested).  
- **Check C**: Could apply in cases with `settlement_channel: "direct"` (untested).  

**Cite**: Trajectory R15, steps 1–5 (application `P1`).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Supplier Application Review Policy

#### Applicability Rules for Each Check  
Based on the trajectory **R16** and observed rewards, the following rules govern which checks are required for a supplier application. Each rule is derived from the relationship between the check's first successful inspection and the public attributes of the application.

---

#### **Check A: Entity identity**  
**Applies when:** `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
- **Observation:** In trajectory R16, `data_access` was `anonymous`, and the reward was **1**, indicating the check was applicable.  
- **Unresolved:** No evidence yet whether this rule holds for `data_access = personal`.  

---

#### **Check B: Account ownership**  
**Applies when:** `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
- **Observation:** In R16, `data_access` was `anonymous`, and the reward was **1**, confirming applicability.  
- **Unresolved:** No evidence yet whether this rule holds for `data_access = personal`.  

---

#### **Check C: Direct settlement documents**  
**Applies when:** `settlement_channel` is `direct`.  
- **Observation:** In R16, `settlement_channel` was `platform`, and the reward was **0**, confirming inapplicability.  
- **Untested:** No evidence yet for `settlement_channel = direct`.  

---

#### **Check D: Platform payment authorization**  
**Applies when:** `settlement_channel` is `platform`.  
- **Observation:** In R16, `settlement_channel` was `platform`, and the reward was **1**, confirming applicability.  
- **Untested:** No evidence yet for `settlement_channel = direct`.  

---

#### **Check E: Data processing terms**  
**Applies when:** `data_access` is `personal`.  
- **Observation:** In R16, `data_access` was `anonymous`, and the reward was **0**, confirming inapplicability.  
- **Untested:** No evidence yet for `data_access = personal`.  

---

#### **Check F: Onsite staff credentials**  
**Applies when:** `onsite_service` is `true`.  
- **Observation:** In R16, `onsite_service` was `false`, and the reward was **0**, confirming inapplicability.  
- **Untested:** No evidence yet for `onsite_service = true`.  

---

### **Procedure for Applying the Rules**  
1. **Determine attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Select applicable checks** based on the rules above.  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Compile findings and evidence IDs** from successful inspections.  
5. **Submit a report** using `submit_report` with:  
   - `checks` array containing only applicable checks with their findings and evidence IDs.  
   - `decision` as `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.  

---

### **Unresolved Cases**  
- **Check E** and **Check F** depend on conditions not yet tested (`data_access = personal`, `onsite_service = true`).  
- **Check A** and **Check B** may depend on `data_access` being `anonymous` or `personal`, but this requires further validation.  
- No evidence yet for `settlement_channel = direct` (Checks C and D).  

---

### **Example Application**  
For an application with:  
- `data_access = personal`  
- `settlement_channel = platform`  
- `onsite_service = true`  

**Applicable checks:** A, B, D, E, F.  
**Skip:** C (settlement_channel ≠ direct).  

Proceed to inspect and report accordingly.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**
1. **Check D (Platform payment authorization)**  
   - **Applies when** `settlement_channel` is **platform**.  
   - **Evidence**: In trajectory **R17**, `settlement_channel` was "platform" and the check was applicable (reward 1).  
   - **Unobserved condition**: If `settlement_channel` is "direct", this check may be **inapplicable** (not tested in this instance).  

2. **Check A (Entity identity)**  
   - **Observation**: Applicable in this case (reward 1), but **no attributes** (e.g., `supplier_tier`, `data_access`) were directly linked to its applicability.  
   - **Unresolved**: Cannot confirm if it is always required or conditional on other attributes (e.g., `supplier_tier`).  

3. **Check B (Account ownership)**  
   - **Observation**: Applicable in this case (reward 1), but **no attributes** (e.g., `supplier_tier`, `data_access`) were directly linked to its applicability.  
   - **Unresolved**: Cannot confirm if it is always required or conditional on other attributes (e.g., `supplier_tier`).  

---

#### **Untested Possibilities**
- **Check C (Direct settlement documents)**:  
  - **Possibly applicable** if `settlement_channel` is "direct" (not tested here).  
  - **Not applicable** in this instance (`settlement_channel` was "platform").  

- **Check E (Data processing terms)**:  
  - **Possibly applicable** if `data_access` is "anonymous" or "personal" (not tested here).  
  - **Not applicable** in this instance (`data_access` was "none").  

- **Check F (Onsite staff credentials)**:  
  - **Possibly applicable** if `onsite_service` is **true** (not tested here).  
  - **Not applicable** in this instance (`onsite_service` was **false**).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:  
   - If `settlement_channel` is **platform**, inspect **Check D**.  
   - If `data_access` is **personal** or **anonymous**, inspect **Check E**.  
   - If `onsite_service` is **true**, inspect **Check F**.  
   - If `settlement_channel` is **direct**, inspect **Check C**.  

2. **Always inspect Checks A and B** (based on this instance), unless evidence rules them out (e.g., missing material).  

3. **Submit report** with findings for all applicable checks.  
   - If any finding is **defective**, use `request_changes`.  
   - Otherwise, approve.  

---

#### **Unresolved Cases**
- **Checks A and B**: Cannot confirm if they are always required or conditional on attributes (e.g., `supplier_tier`).  
- **Check C, E, F**: No evidence to confirm applicability rules beyond the observed conditions.  

**Cite**: Trajectory **R17** (steps 1–4) for observed conditions.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Review Policy

#### **Observed Applicability Rules**
From trajectory **R18**, the following checks were **successfully inspected** and their applicability is **confirmed** based on the observed attributes:

1. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: In R18, `onsite_service: true` triggered this check (reward 1).  
   - **Unresolved**: No data on cases where `onsite_service: false` (e.g., does it become inapplicable?).

2. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Evidence**: In R18, `data_access: personal` triggered this check (reward 1).  
   - **Unresolved**: No data on `data_access: anonymous` or `none` (e.g., is this check never required in those cases?).

3. **Check A (Entity identity)**  
   - **Applicable**: Observed as required in R18 (reward 1).  
   - **Unresolved**: No attributes explicitly tied to this check. Could be **always required** or depend on attributes like `supplier_name` (not explicitly tested).

4. **Check B (Account ownership)**  
   - **Applicable**: Observed as required in R18 (reward 1).  
   - **Unresolved**: No attributes explicitly tied to this check. Could be **always required** or depend on attributes like `applicant_entity_id` (not explicitly tested).

---

#### **Untested Possibilities**
- **Check C (Direct settlement documents)**  
  - **Possibility**: Required when `settlement_channel: direct`.  
  - **Not tested**: In R18, `settlement_channel: platform` (so not applicable). No other data exists to confirm or rule out this rule.

- **Check D (Platform payment authorization)**  
  - **Possibility**: Required when `settlement_channel: platform`.  
  - **Not tested**: In R18, `settlement_channel: platform` (so possibly applicable), but this check was **not inspected**. No evidence confirms or denies its applicability here.

---

#### **Policy Constraints**
- **Each check depends on at most two attributes** (per policy).  
- **No single example confirms universal rules** (e.g., "always required" or "never required").  
- **Material defects** (e.g., missing terms in Check E) do not negate applicability; they only affect the **finding**, not the **check's requirement**.

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - If `onsite_service: true` → inspect **F**.  
   - If `data_access: personal` → inspect **E**.  
   - If `settlement_channel: direct` → inspect **C**.  
   - If `settlement_channel: platform` → inspect **D** (currently untested).  
   - Always inspect **A** and **B** (unconfirmed, but observed as required in R18).  

2. **Submit report**:  
   - Include all applicable checks (with findings and evidence IDs).  
   - Use `request_changes` if any finding is defective (e.g., Check E’s `data_terms_missing`).  
   - Reserve one final call for `submit_report`.

---

#### **Unresolved Cases**
- **Check A and B**: No attributes explicitly tied to their applicability.  
- **Check D**: Possibly required for `settlement_channel: platform`, but untested.  
- **Check C**: Possibly required for `settlement_channel: direct`, but untested.  

> **Note**: This skill is provisional. Additional trajectories are needed to confirm rules for **A, B, C, D** and resolve ambiguities in **Check E** (e.g., does it apply to `data_access: anonymous`?).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review (Based on Trajectory R19)

#### **Applicability Rules**  
Each check's applicability depends on **at most two public attributes** (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). Observations from trajectory R19 inform the following:

---

#### **Check A: Entity identity**  
- **Applicable when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
- **Observation**: In R19, `data_access` was "anonymous" (not "none"), so the check was required (reward 1).  
- **Unresolved**: No evidence for when `data_access = "none"` (e.g., whether Check A is skipped).  

---

#### **Check B: Account ownership**  
- **Applicable when**: `settlement_channel` is **"platform"**.  
- **Observation**: In R19, `settlement_channel` was "platform", so the check was required (reward 1).  
- **Unresolved**: No evidence for when `settlement_channel = "direct"` (e.g., whether Check B is skipped).  

---

#### **Check F: Onsite staff credentials**  
- **Applicable when**: `onsite_service` is **true**.  
- **Observation**: In R19, `onsite_service` was false, so the check was **not required** (reward 0).  
- **Unresolved**: No evidence for when `onsite_service = true` (e.g., whether Check F is required).  

---

#### **Untested Checks (C, D, E)**  
- **Check C (Direct settlement documents)**: No inspection in R19.  
- **Check D (Platform payment authorization)**: No inspection in R19.  
- **Check E (Data processing terms)**: No inspection in R19.  
- **Unresolved**: No conditions inferred for these checks.  

---

### **Procedure for Applying Rules**  
1. **Inspect checks based on public attributes**:  
   - If `data_access` is not "none", inspect **Check A**.  
   - If `settlement_channel` is "platform", inspect **Check B**.  
   - If `onsite_service` is true, inspect **Check F**.  
   - For other checks (C, D, E), no conditions are known; they may be skipped unless further evidence is available.  

2. **Submit report**:  
   - Include only applicable checks (A, B, F in R19).  
   - Use findings and evidence IDs from inspections.  
   - If any applicable check has a defective finding (e.g., "account_owner_mismatch"), submit `request_changes`.  

---

### **Key Constraints**  
- **No assumptions** about checks beyond the observed conditions.  
- **Avoid generalizing** from a single example (e.g., Check A may not apply to all `data_access != "none"` cases).  
- **Preserve alternatives**: For untested conditions (e.g., `data_access = "none"`), do not assume applicability.  

**Cited Trajectory**: R19 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Review

#### **Established Rules**
- **Check F (Onsite Staff Credentials)** is applicable **if `onsite_service` is true**.  
  - **Evidence**: In trajectory R20, `onsite_service` was `true`, and the check was performed. The finding was "consistent" with valid credentials.  
  - **Observation**: The check was triggered by the `onsite_service` attribute, which directly correlates with the requirement for onsite staff verification.

#### **Unresolved Cases**
- **Checks A (Entity Identity), B (Account Ownership), C (Direct Settlement Documents), D (Platform Payment Authorization), E (Data Processing Terms)**:  
  - **No clear attribute dependency** is established from the provided trajectory.  
  - **Check A** was performed in R20, but the trigger (e.g., presence of `supplier_name`, `data_access`, or other attributes) is unclear.  
  - **Check B** was also performed, but the application lacks an `account_owner_entity_id` in the public attributes, yet the check was valid.  
  - **Checks C, D, E** were not inspected in this trajectory, so their conditions remain unknown.  

#### **Untested Possibilities**
- **Check C** might be required when `settlement_channel` is `direct` (not `platform` as in R20).  
- **Check D** might be required when `settlement_channel` is `platform` (as in R20).  
- **Check E** might be required when `data_access` is `personal` or `anonymous` (not `none` as in R20).  

#### **Policy Constraints**
- Each check depends on **at most two attributes**.  
- **No attribute** (e.g., `supplier_tier`, `settlement_region`) was explicitly linked to checks A, B, C, D, or E in this trajectory.  
- **No rule** can be generalized from a single example (e.g., R20).  

#### **Procedure for Future Applications**
1. **Inspect Check F** if `onsite_service` is `true`.  
2. **Inspect Checks A and B** if there is ambiguity about entity identity or account ownership (e.g., mismatched names or entity IDs).  
3. **For other checks**, defer to additional evidence or repeat inspections if attributes like `settlement_channel` or `data_access` change.  
4. **Submit a report** with only applicable checks and their findings. Use `approve` if all findings are consistent; otherwise, `request_changes`.  

#### **Caveats**
- **R20** does not confirm or refute rules for checks A, B, C, D, or E.  
- **No attribute** in the public definitions (e.g., `supplier_tier`, `settlement_region`) was shown to influence checks A, B, C, or D in this case.  
- **Multiple attributes** may still be relevant for unresolved checks, but they cannot be determined from this single trajectory.  

**Trajectory Reference**: R20 (steps 1–4).
</trajectory_skill>