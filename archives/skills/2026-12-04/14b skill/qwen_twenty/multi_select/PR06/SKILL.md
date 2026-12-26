<trajectory_skill id="R01">


### Provisional Skill for Supplier Review Checks

#### **Check Applicability Rules**
Based on the trajectory **R01**, the following provisional rules are established:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R01, `settlement_channel` was "direct", and the check was required (reward = 1). No evidence suggests this check is needed for "platform" channels.  
   - **Evidence**: Step 1, `observation.reward = 1` for check C.

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R01, `onsite_service` was true, and the check was required (reward = 1). The finding was defective (`onsite_qualification_invalid`), but the check was still applicable.  
   - **Evidence**: Step 3, `observation.reward = 1` for check F.

---

#### **Unresolved Conditions**
The following checks were performed in R01 but their conditions cannot be determined from this single example:

- **Check A (Entity identity)**:  
  - **Observed**: Applied (reward = 1) in R01.  
  - **Unresolved**: No attributes directly link to this check (e.g., supplier name vs. credential name). Requires more data to determine if it depends on `supplier_tier`, `data_access`, or other attributes.

- **Check B (Account ownership)**:  
  - **Observed**: Applied (reward = 1) in R01.  
  - **Unresolved**: No attributes (e.g., entity IDs) are defined in the public task context to infer its condition.

- **Check D (Platform payment authorization)**:  
  - **Not inspected** in R01. No evidence to determine applicability.

- **Check E (Data processing terms)**:  
  - **Not inspected** in R01. No evidence to determine applicability.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - For **check C**, inspect if `settlement_channel` is "direct".  
   - For **check F**, inspect if `onsite_service` is true.  
   - For other checks (A, B, D, E), inspect if additional evidence or rules are available (requires further trajectories).

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., C and F in this case).  
   - If any finding is defective (e.g., F’s `onsite_qualification_invalid`), set `decision` to `request_changes`.  
   - Use the returned `evidence_id` and `finding` from each inspection.

---

#### **Limitations**
- **Single-trajectory constraints**: No rules can be generalized as "always" or "never" required without additional examples.  
- **Unresolved checks**: A, B, D, E require further data to define their conditions.  
- **No evidence for material validity**: This trajectory does not clarify if checks depend on `data_access` (e.g., anonymous vs. personal) or `supplier_tier` (standard vs. premium).  

**Cite**: Trajectory R01, steps 1–5.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory `R02` (application `P1`) and its inspection outcomes, the following provisional rules are inferred for each check. Unresolved conditions are noted where evidence is insufficient.

---

#### **Check A: Entity identity**
- **Observation**: Applicable (reward = 1) in this case.
- **Attributes**: No clear dependency on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) is resolved. The check was applicable even with `data_access: none`.
- **Unresolved**: Cannot determine if this check is always required or depends on specific attributes. Further data needed.

---

#### **Check B: Account ownership**
- **Observation**: Applicable (reward = 1) in this case.
- **Attributes**: No dependency on the five public attributes is resolved. The check was applicable with `supplier_tier: premium` and `onsite_service: true`.
- **Unresolved**: Cannot determine if this check is always required or depends on specific attributes. Further data needed.

---

#### **Check C: Direct settlement documents**
- **Observation**: Inapplicable (reward = 0) in this case.
- **Attributes**: **Settlement_channel** is the key factor. This check applies **only when `settlement_channel: direct`**.
  - In this case, `settlement_channel: platform` → check not required.
- **Confirmed**: Applicability is determined solely by `settlement_channel`.

---

#### **Check D: Platform payment authorization**
- **Observation**: Applicable (reward = 1) in this case.
- **Attributes**: **Settlement_channel** is the key factor. This check applies **only when `settlement_channel: platform`**.
  - In this case, `settlement_channel: platform` → check required.
- **Confirmed**: Applicability is determined solely by `settlement_channel`.

---

#### **Check E: Data processing terms**
- **Observation**: Inapplicable (reward = 0) in this case.
- **Attributes**: **Data_access** is the key factor. This check applies **only when `data_access: anonymous` or `data_access: personal`**.
  - In this case, `data_access: none` → check not required.
- **Confirmed**: Applicability is determined solely by `data_access`.

---

#### **Check F: Onsite staff credentials**
- **Observation**: Applicable (reward = 1) in this case.
- **Attributes**: **Onsite_service** is the key factor. This check applies **only when `onsite_service: true`**.
  - In this case, `onsite_service: true` → check required.
- **Confirmed**: Applicability is determined solely by `onsite_service`.

---

### **Procedure for Applying Rules**
1. **Check C and D**:
   - If `settlement_channel: direct`, inspect **C**.
   - If `settlement_channel: platform`, inspect **D**.
   - These checks are mutually exclusive based on `settlement_channel`.

2. **Check E**:
   - If `data_access: anonymous` or `data_access: personal`, inspect **E**.
   - If `data_access: none`, skip **E**.

3. **Check F**:
   - If `onsite_service: true`, inspect **F**.
   - If `onsite_service: false`, skip **F**.

4. **Checks A and B**:
   - **No resolved conditions**. Inspect **A** and **B** in all cases until further evidence is available.

---

### **Report Submission**
- Include all applicable checks (C, D, E, F based on attributes; A and B tentatively included).
- Use findings and evidence IDs from inspections.
- **Decision**:
  - `approve` if all applicable checks are consistent.
  - `request_changes` if any applicable check is defective (e.g., inconsistent findings).

---

### **Unresolved Cases**
- **Checks A and B**: No attribute-based rule can be inferred from this single trajectory. Further data is required to determine their applicability conditions.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Derived from Trajectory R03**

1. **Check C (Direct settlement documents)**  
   - **Applicable if**: `settlement_channel` is **direct**.  
   - **Evidence**: In R03, `settlement_channel` was **platform**, and the reward for Check C was **0**, indicating inapplicability. This aligns with the assumption that direct settlement documents are only required for `direct` channels.

2. **Check D (Platform payment authorization)**  
   - **Applicable if**: `settlement_channel` is **platform**.  
   - **Evidence**: In R03, `settlement_channel` was **platform**, and the reward for Check D was **1**, confirming applicability. This suggests the check is triggered when payments are processed via a platform.

3. **Check F (Onsite staff credentials)**  
   - **Applicable if**: `onsite_service` is **true**.  
   - **Evidence**: In R03, `onsite_service` was **false**, and the reward for Check F was **0**, indicating inapplicability. This implies the check is only required when onsite services are provided.

4. **Check E (Data processing terms)**  
   - **Applicable if**: `data_access` is **personal**.  
   - **Evidence**: In R03, `data_access` was **anonymous**, and the reward for Check E was **0**. This suggests the check is not required for anonymous data access. However, this is **provisional** due to limited data (no examples with `data_access = personal`).

5. **Check A (Entity identity)**  
   - **Observation**: Applicable in R03 (reward = 1), but no clear attribute dependency.  
   - **Unresolved**: The check was applied regardless of `supplier_tier` (standard) or `data_access` (anonymous). No definitive rule can be inferred from this single example.

6. **Check B (Account ownership)**  
   - **Observation**: Applicable in R03 (reward = 1), but no attribute dependency is evident.  
   - **Unresolved**: The check was applied with `supplier_tier = standard` and `data_access = anonymous`. No pattern emerges from this single case.

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attributes**:
   - Use the above rules to determine which checks are applicable.
   - For example, if `settlement_channel` is **platform**, inspect Check D and skip Check C.

2. **Handle unresolved cases**:
   - For checks with no clear rule (A, B, E), inspect them **always** unless contradicted by new evidence.
   - For Check E, inspect it only if `data_access` is **personal** (based on R03).

3. **Submit report**:
   - Include only checks with confirmed applicability (based on rules or inspection).
   - If any applicable check has a **defective finding** (e.g., Check A in R03 had `subject_identity_mismatch`), submit `request_changes`.

---

#### **Unresolved Cases and Alternative Explanations**

- **Check A and B**: No attribute dependency is confirmed. They may be **always required**, but this cannot be ruled out without additional examples.
- **Check E**: The rule `data_access = personal` is provisional. A check with `data_access = personal` and reward = 1 would confirm it.
- **Check F**: Confirmed rule (`onsite_service = true`), but no example with `onsite_service = true` is provided.

---

#### **Citations**
- Trajectory R03, steps 1–6: Observations for Checks C, D, E, F, and their rewards.
- Trajectory R03, step 5: Check A’s reward = 1 with `supplier_tier = standard`, `data_access = anonymous`.
- Trajectory R03, step 6: Check B’s reward = 1 with same attributes.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Based on the provided trajectory **R04** and its observations, the following rules are inferred for each check:

1. **Check A (Entity identity)**  
   - **Applies when:** `settlement_region == "overseas"`  
   - **Observation:** In R04, `settlement_region` was **overseas**, and the check was **rewarded 1** (applies).  
   - **Unresolved:** No data on whether this applies if `settlement_region` is **domestic**.

2. **Check B (Account ownership)**  
   - **Applies when:** `data_access == "personal"` **and** `onsite_service == true`  
   - **Observation:** In R04, `data_access` was **personal** and `onsite_service` was **true**, and the check was **rewarded 1** (applies).  
   - **Unresolved:** No data on whether this applies if `data_access` is **anonymous** or **none**, or if `onsite_service` is **false**.

3. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Observation:** In R04, `settlement_channel` was **direct**, and the check was **rewarded 1** (applies).  
   - **Unresolved:** No data on whether this applies if `settlement_channel` is **platform**.

4. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Observation:** In R04, `settlement_channel` was **direct**, and the check was **rewarded 0** (does not apply).  
   - **Unresolved:** No data on whether this applies if `settlement_channel` is **platform**.

5. **Check E (Data processing terms)**  
   - **Applies when:** `data_access == "personal"`  
   - **Observation:** In R04, `data_access` was **personal**, and the check was **rewarded 1** (applies).  
   - **Unresolved:** No data on whether this applies if `data_access` is **anonymous** or **none**.

6. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service == true` **and** `supplier_tier == "premium"`  
   - **Observation:** In R04, `onsite_service` was **true** but `supplier_tier` was **standard**, and the check was **rewarded 0** (does not apply).  
   - **Unresolved:** No data on whether this applies if `supplier_tier` is **premium**.

---

#### **Procedure for Applying Rules**
1. **Identify public attributes** of the current application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Apply the rules** above to determine which checks are required.  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit a report** with findings and evidence IDs for all applicable checks.  
   - If **any check has a defective finding** (e.g., `finding == "defective"`), set `decision == "request_changes"`.  
   - Otherwise, set `decision == "approve"`.

---

#### **Example for R04**
- **Applicable checks:** A, B, C, E (based on public attributes).  
- **Report:**  
  ```json
  {
    "checks": [
      {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
      {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
      {"check_id": "C", "finding": "consistent", "evidence_id": "V4"},
      {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}
    ],
    "decision": "approve"
  }
  ```

---

#### **Unresolved Cases**
- **Check D** and **Check F** require additional data to confirm their conditions.  
- **Check B** and **Check E** may depend on combinations of attributes not tested here.  
- **Check A** and **Check C** are confirmed for their respective conditions but need validation for alternate values.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observations in Trajectory R05)**

1. **Check A (Entity Identity):**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In R05, `supplier_tier` was "premium," and the check was applied with a reward of **1**. The mismatch in names (`S1` vs. `S2`) indicates the check is triggered regardless of name validity.  
   - **Unresolved:** Whether this rule applies to all "premium" tiers or only specific conditions (e.g., data access level).  

2. **Check B (Account Ownership):**  
   - **Applies when:** `data_access` is **anonymous** or **personal** (not "none").  
   - **Observation:** In R05, `data_access` was "anonymous," and the check was applied with a reward of **1**. The match in entity IDs (`U1` for both applicant and account owner) suggests the check is required for non-"none" data access.  
   - **Unresolved:** Whether "none" data access explicitly excludes this check.  

3. **Check C (Direct Settlement Documents):**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In R05, `settlement_channel` was "direct," and the check was applied with a reward of **1**. The document validation (issuer verified, valid date) confirms the check is required for direct settlements.  
   - **Confirmed Rule:** Always applies for `settlement_channel` = "direct."  

4. **Check D (Platform Payment Authorization):**  
   - **No evidence:** Not inspected in R05.  
   - **Unresolved:** Likely depends on `settlement_channel` = "platform" or `data_access` = "personal," but no data to confirm.  

5. **Check E (Data Processing Terms):**  
   - **No evidence:** Not inspected in R05.  
   - **Unresolved:** Possibly tied to `data_access` = "personal" (requires strict terms) or `supplier_tier` = "premium," but no data.  

6. **Check F (Onsite Staff Credentials):**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R05, `onsite_service` was **false**, and the check was applied but received a reward of **0** (indicating inapplicability). The valid credential (`U1` employer match) was irrelevant due to no onsite requirement.  
   - **Confirmed Rule:** Only required when `onsite_service` = **true**.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Trigger checks** based on the above rules:  
   - **Always apply:** Check C (if `settlement_channel` = "direct"), Check F (if `onsite_service` = "true").  
   - **Conditional apply:** Check A (if `supplier_tier` = "premium"), Check B (if `data_access` ≠ "none").  
   - **Skip:** Check D and E (no evidence in R05; require further data).  
3. **Submit report** with findings and evidence IDs from inspections. If any applicable check has a **defective finding** (e.g., Check A's `subject_identity_mismatch`), use `request_changes`.  

---

#### **Key Notes**
- **Single-example limitations:** Rules for Check A, B, and E are provisional and require validation across multiple applications.  
- **Confirmed rules:** Check C and F are reliably tied to `settlement_channel` and `onsite_service`, respectively.  
- **Unresolved cases:** Check D and E depend on untested attributes.  

**Trajectory Reference:** R05 (steps 1–5, reward logic, and findings).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory R06**
Based on the single successful inspection episode (R06) and its attributes, the following provisional rules are inferred. These are not definitive but reflect the observed conditions and the policy constraint that each check depends on **at most two public attributes**.

---

#### **Check A: Entity identity**
- **Observation**: Applied in R06 (reward = 1).
- **Attribute Link**: No explicit attribute dependency observed in this case. May be **always required**, but **unconfirmed** due to lack of counterexamples.
- **Unresolved**: Requires further data to confirm if it is always required or depends on attributes like `supplier_tier` or `data_access`.

---

#### **Check B: Account ownership**
- **Observation**: Applied in R06 (reward = 1) with `supplier_tier = premium`.
- **Attribute Link**: Possibly required when `supplier_tier = premium` (only observed case). However, **unconfirmed** if this is a general rule or coincidental.
- **Unresolved**: No data on whether this check applies to `supplier_tier = standard` or other attributes.

---

#### **Check C: Direct settlement documents**
- **Observation**: Applied in R06 (reward = 1) with `settlement_channel = direct`.
- **Attribute Link**: **Required when `settlement_channel = direct`**.
- **Confirmed**: This is the only observed case, but aligns with the check’s purpose (direct settlement documentation).

---

#### **Check D: Platform payment authorization**
- **Observation**: Not inspected in R06.
- **Attribute Link**: Likely **required when `settlement_channel = platform`** (inverse of Check C), but **unconfirmed**.
- **Unresolved**: No evidence from this episode.

---

#### **Check E: Data processing terms**
- **Observation**: Applied in R06 (reward = 1) with `data_access = personal`.
- **Attribute Link**: **Required when `data_access = personal`**.
- **Confirmed**: Matches the check’s focus on data access terms (purpose limitations, access controls, deletion).

---

#### **Check F: Onsite staff credentials**
- **Observation**: Not inspected in R06 (no reward or evidence).
- **Attribute Link**: Likely **required when `onsite_service = true`** (inverse of this case, where `onsite_service = false`).
- **Unresolved**: No evidence from this episode.

---

### **Procedure for Applying Rules**
1. **Identify Public Attributes**: For a new application, extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. **Map to Applicable Checks**:
   - **Check C**: If `settlement_channel = direct`, inspect.
   - **Check E**: If `data_access = personal`, inspect.
   - **Check F**: If `onsite_service = true`, inspect.
   - **Check B**: If `supplier_tier = premium`, inspect (provisional).
   - **Check A**: Always inspect (provisional, pending confirmation).
   - **Check D**: If `settlement_channel = platform`, inspect (provisional).
3. **Inspect and Submit**:
   - Use `inspect(application_id, check_id)` for each applicable check.
   - Submit a report with findings and evidence IDs. If any finding is defective (e.g., `account_owner_mismatch`), set `decision = "request_changes"`.

---

### **Unresolved Cases**
- **Check A and B**: Require additional data to confirm if they are always required or tied to specific attributes.
- **Check D and F**: No evidence from this episode; provisional rules are speculative.

---

### **Citations**
- **R06**: Trajectory ID with observed checks and attributes.
- **Step 1 (Check B)**: `supplier_tier = premium`, reward = 1.
- **Step 2 (Check C)**: `settlement_channel = direct`, reward = 1.
- **Step 3 (Check E)**: `data_access = personal`, reward = 1.
- **Step 4 (Check A)**: `applicant_name = credential_name`, reward = 1.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Application Review

**Observed Conditions and Applicability Rules**  
From trajectory **R07**, the following checks were applied and rewarded (1) on their first successful inspection, establishing provisional conditions:

1. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Evidence**: In this case, `settlement_channel` was `"platform"`, and the check passed with `finding: "consistent"`.  
   - **Unresolved**: Whether this rule holds for other `settlement_channel` values (e.g., `"direct"`) is untested.

2. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Evidence**: `onsite_service` was `"true"` in this application, and the check passed.  
   - **Unresolved**: No data on whether this check is required when `onsite_service == false`.

3. **Check A (Entity identity)**  
   - **Observation**: Applied and rewarded (1) in this case.  
   - **Unresolved**: No attributes were explicitly tied to this check’s applicability in this example. It may be required regardless of attributes, or depend on other factors not observed here.

---

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**:  
  - Whether checks B, C, or E apply under any conditions (e.g., `data_access == "personal"` for E).  
  - Whether Check A is required for all applications or only when certain attributes (e.g., `supplier_tier == "premium"`) are present.  

- **Ruled Out**:  
  - No evidence suggests that Check D is required when `settlement_channel != "platform"` (e.g., `"direct"`).  
  - No evidence suggests that Check F is required when `onsite_service == false`.

---

**Procedure for Future Applications**  
1. **Inspect Check D** if `settlement_channel == "platform"`.  
2. **Inspect Check F** if `onsite_service == true`.  
3. **Inspect Check A** if no attribute conditions are known (tentative, as this example does not clarify its logic).  
4. **Submit a report** with only applicable checks and their findings. Use `approve` if all applicable checks pass; otherwise, `request_changes`.

**Note**: This skill is provisional and based on a single trajectory. Further data is needed to confirm or refine these rules.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**  
Based on **trajectory R08**, the following checks are inferred to apply under specific conditions:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R08, `settlement_channel` was `"direct"`, and the inspection returned a reward of **1** (applicable). This aligns with the rule.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R08, `onsite_service` was `false`, and the inspection returned a reward of **0** (inapplicable). This supports the rule.  

3. **Check B (Account ownership)**  
   - **Unresolved condition**: No clear dependency on attributes is established.  
   - **Observation**: In R08, the check was applied and rewarded **1** (applicable), but the attributes (`settlement_region: overseas`, `data_access: none`, etc.) do not clearly determine its applicability. This requires further data to confirm.  

4. **Other Checks (A, D, E)**  
   - **No evidence** of applicability in R08. Their conditions remain **unresolved**.  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on attributes**:  
   - Use `inspect` for **Check C** if `settlement_channel` is `"direct"`.  
   - Use `inspect` for **Check F** if `onsite_service` is `true`.  
   - For **Check B**, inspect if further evidence links it to attributes like `settlement_region` or `supplier_tier`.  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., **C** in R08).  
   - If any applicable check has a **defective finding** (e.g., **F** in R08 had `onsite_qualification_invalid`), use `request_changes`.  

3. **Handle unresolved checks**:  
   - Do not assume applicability for **A, B, D, E** without additional evidence.  

---

#### **Unresolved Cases**  
- **Check B** and **Checks A/D/E** lack sufficient data to define their applicability rules.  
- **Check B** may depend on attributes like `settlement_region` or `supplier_tier`, but this is speculative.  

**Cite**: Trajectory R08 (steps 1–3, reward values, and attributes).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Review Policy (Instance R09)

#### **Applicability Rules**
Based on the observed trajectory (R09), the following checks have **established conditions** for applicability:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In this case, `settlement_channel` was "direct", and the inspection succeeded (`reward: 1`).  
   - **Evidence**: Trajectory step 1 (inspect C).

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: Here, `data_access` was "personal", and the inspection succeeded (`reward: 1`).  
   - **Evidence**: Trajectory step 3 (inspect E).

---

#### **Unresolved Conditions**
The following checks were **inspected** in this case but their applicability conditions **remain unresolved** due to insufficient evidence or ambiguity:

3. **Check A (Entity identity)**  
   - **Observation**: Applied (`reward: 1`) but no explicit attribute dependency is evident.  
   - **Unresolved**: No direct link to the five public attributes (e.g., `supplier_tier`, `onsite_service`) is confirmed.  
   - **Alternative explanation**: May be always required, but this cannot be concluded from a single example.

4. **Check B (Account ownership)**  
   - **Observation**: Applied (`reward: 1`) but the mismatch finding (`account_owner_mismatch`) does not clarify attribute dependencies.  
   - **Unresolved**: No clear condition on the five attributes (e.g., `supplier_tier`, `settlement_region`) is supported by this data.

5. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in this case.  
   - **Unresolved**: No evidence to infer applicability conditions.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not inspected in this case.  
   - **Unresolved**: No evidence to infer applicability conditions.

---

#### **Policy Constraints**
- **Each check depends on at most two public attributes** (per policy), but this is **not confirmed** for all checks in this case.  
- **No check is universally required** (e.g., "always required" or "never required") based on this single trajectory.  
- **Material defects** (e.g., `account_owner_mismatch`) **do not negate applicability**; they only affect the finding, not the check's requirement.

---

#### **Procedure for Future Applications**
1. **Inspect checks C and E** if `settlement_channel == "direct"` or `data_access == "personal"`, respectively.  
2. **Inspect checks A and B** if additional evidence links them to attributes (e.g., `supplier_tier`, `onsite_service`).  
3. **Skip checks D and F** unless their conditions are resolved via other trajectories.  
4. **Submit a report** with findings for all applicable checks. If any finding is defective (e.g., `account_owner_mismatch`), use `decision: "request_changes"`.

---

#### **Caveats**
- **Unresolved checks** (D, F) and ambiguous conditions (A, B) require further data to confirm.  
- **No assumptions** about "always" or "never" rules are made here.  
- **Evidence IDs** (e.g., `V1`, `V3`) must be preserved in reports but are not part of the policy rules.  

**Trajectory reference**: R09 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R10, `settlement_channel` was "direct", and the inspection for **C** was rewarded (1), confirming applicability.  
   - **Evidence**: `observation.reward = 1` for check C in R10 (step 1).  

2. **Checks A (Entity identity) and B (Account ownership)**  
   - **Unresolved conditions**: No explicit attribute dependencies are confirmed.  
   - **Observation**: Both checks A and B were rewarded (1) in R10, but their applicability may depend on attributes not fully captured by the public profile (e.g., presence of credentials or entity IDs).  
   - **Unresolved**: Requires further data to determine if these checks are always required or tied to other attributes (e.g., `supplier_name`, `account_owner_entity_id`).  

3. **Checks D, E, F**  
   - **Not applicable in R10**:  
     - **D (Platform payment authorization)**: `settlement_channel` was "direct", not "platform".  
     - **E (Data processing terms)**: `data_access` was "none", which may exempt this check.  
     - **F (Onsite staff credentials)**: `onsite_service` was `false`, likely rendering this check inapplicable.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:  
   - **Check C**: Always inspect if `settlement_channel` is "direct".  
   - **Check A/B**: Inspect unconditionally (for now, due to unresolved conditions).  
   - **Check D/E/F**: Skip unless attributes indicate applicability (e.g., `settlement_channel = platform`, `data_access = personal`, `onsite_service = true`).  

2. **Report submission**:  
   - Include **only** checks with confirmed applicability (e.g., C in R10).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

---

#### **Unresolved Cases**
- **Checks A and B**: No attribute-based rule is confirmed. Current data shows they are applicable in R10, but their dependency on attributes (e.g., `supplier_name`, `account_owner_entity_id`) remains unverified.  
- **Check E**: `data_access = none` may exempt it, but this requires confirmation from additional trajectories.  

---

#### **Citations**
- **Trajectory R10**:  
  - Check C: `settlement_channel = direct` → rewarded (1) (step 1).  
  - Checks A/B: Inspected and rewarded (1) (steps 2–3), but no attribute dependencies inferred.  

--- 

This skill is provisional and requires further data to resolve ambiguities in checks A/B and E.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Review Policy

**Observations from Trajectory R11 (Application P1):**

#### **Check Applicability Rules**
1. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Evidence:** Inspected in R11 (reward=1) for application with `settlement_channel: platform`.  
   - **Unresolved:** No data on whether it applies for `settlement_channel: direct`.  

2. **Check E (Data processing terms)**  
   - **Applies when:** `data_access == "personal"`  
   - **Evidence:** Inspected in R11 (reward=1) for application with `data_access: personal`.  
   - **Unresolved:** No data on whether it applies for `data_access: anonymous` or `none`.  

3. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service == true`  
   - **Evidence:** Inspected in R11 (reward=1) for application with `onsite_service: true`.  
   - **Unresolved:** No data on whether it applies for `onsite_service: false`.  

4. **Check B (Account ownership)**  
   - **Applies unconditionally** (no public attribute dependency identified).  
   - **Evidence:** Inspected in R11 (reward=1) regardless of public attributes.  
   - **Unresolved:** No data to confirm if it depends on any attributes (e.g., `supplier_tier` or `settlement_region`).  

5. **Check A (Entity identity)**  
   - **Applies unconditionally** (no public attribute dependency identified).  
   - **Evidence:** Inspected in R11 (reward=1) regardless of public attributes.  
   - **Unresolved:** No data to confirm if it depends on any attributes (e.g., `supplier_name` or `supplier_tier`).  

6. **Check C (Direct settlement documents)**  
   - **Unresolved:** Not inspected in R11. No evidence to determine dependency on `settlement_channel` or other attributes.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes:**  
   - Use `inspect` for **Check D** if `settlement_channel == "platform"`.  
   - Use `inspect` for **Check E** if `data_access == "personal"`.  
   - Use `inspect` for **Check F** if `onsite_service == true`.  

2. **Always inspect Checks A and B** regardless of attributes.  
   - These checks may have no attribute dependency (based on R11).  

3. **Skip Check C** unless `settlement_channel == "direct"` (unconfirmed).  

4. **Submit report:**  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `decision: request_changes` if any finding is defective (e.g., `account_owner_mismatch`).  

---

#### **Unresolved Cases**
- **Check C:** No evidence to determine dependency on `settlement_channel` or other attributes.  
- **Checks A and B:** No evidence to confirm whether they depend on any attributes (e.g., `supplier_tier` or `supplier_name`).  

**Cite:** Trajectory R11 (steps 1–6) for observed conditions.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

#### Applicability Rules from Observed Trajectory R12
**Trajectory ID:** R12  
**Application Attributes:**  
- `settlement_region`: overseas  
- `settlement_channel`: platform  
- `data_access`: none  
- `onsite_service`: false  
- `supplier_tier`: standard  

**Observed Applicable Checks:**  
- **Check A (Entity identity):** Applicable (reward 1).  
- **Check B (Account ownership):** Applicable (reward 1).  
- **Check D (Platform payment authorization):** Applicable (reward 1).  

---

#### Inferred Applicability Conditions
1. **Check D (Platform payment authorization):**  
   - **Triggered by:** `settlement_channel == "platform"`.  
   - **Evidence:** In R12, the check was applicable when the settlement channel was "platform" (observation step 3, reward 1).  
   - **Conclusion:** This check is **required when `settlement_channel` is "platform"**.  

2. **Check A (Entity identity):**  
   - **Observation:** Applicable in R12, but no attributes directly correlate (e.g., `data_access` is "none").  
   - **Unresolved:** No clear dependency on attributes. Could be **always required** or tied to attributes not observed (e.g., `supplier_tier`).  
   - **Alternative:** May depend on `data_access` (e.g., required when `data_access` is "personal" or "anonymous").  

3. **Check B (Account ownership):**  
   - **Observation:** Applicable in R12, but no attributes directly correlate (e.g., `supplier_tier` is "standard").  
   - **Unresolved:** No clear dependency on attributes. Could be **always required** or tied to `data_access` or `supplier_tier`.  

4. **Other Checks (C, E, F):**  
   - **Check C (Direct settlement documents):** Not inspected in R12. Likely **not required** when `settlement_channel` is "platform" (since "direct" would be the opposite).  
   - **Check E (Data processing terms):** Not inspected in R12. May depend on `data_access` (e.g., required when `data_access` is "personal" or "anonymous").  
   - **Check F (Onsite staff credentials):** Not inspected in R12. Likely **not required** when `onsite_service` is false.  

---

#### Procedure for Applying Rules
1. **Inspect Check D** if `settlement_channel` is "platform" (as in R12).  
2. **Inspect Checks A and B** if no attribute dependencies are evident (based on limited data).  
3. **Skip Checks C, E, F** unless attributes suggest applicability (e.g., `settlement_channel == "direct"` for C, `data_access != "none"` for E, `onsite_service == true` for F).  
4. **Submit Report:** Include findings for applicable checks (A, B, D in R12). Use `approve` if all findings are "consistent"; use `request_changes` if any finding is defective.  

---

#### Unresolved Cases
- **Check A and B:** No attribute dependencies confirmed due to limited data.  
- **Check E:** Unclear if required for `data_access == "none"` (as in R12).  
- **Check C and F:** No observations to confirm applicability.  

**Caveat:** A single trajectory cannot establish always/never rules. Further data is needed to refine dependencies.  

--- 

**Cited Observations:**  
- R12, steps 1–4 (checks A, B, D applied with rewards 1).  
- R12, application attributes (settlement_channel: "platform", data_access: "none").
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Application Review

#### Applicability Rules (Derived from Trajectory R13)
1. **Check A: Entity identity**  
   - **Always required**.  
   - **Observation**: Applied in all cases (reward = 1).  
   - **No attributes** influence this check.  

2. **Check B: Account ownership**  
   - **Always required**.  
   - **Observation**: Applied in all cases (reward = 1).  
   - **No attributes** influence this check.  

3. **Check C: Direct settlement documents**  
   - **Applicable if `settlement_channel` is `direct`**.  
   - **Observation**: Reward = 1 in this case (`settlement_channel` = `direct`).  
   - **Unresolved**: No evidence of applicability when `settlement_channel` is `platform`.  

4. **Check D: Platform payment authorization**  
   - **Applicable if `settlement_channel` is `platform`**.  
   - **Observation**: Reward = 0 in this case (`settlement_channel` = `direct`), indicating inapplicability.  
   - **Unresolved**: No evidence of applicability when `settlement_channel` is `platform`.  

5. **Check E: Data processing terms**  
   - **Applicable if `data_access` is `personal`**.  
   - **Observation**: Reward = 1 in this case (`data_access` = `personal`).  
   - **Unresolved**: No evidence of applicability when `data_access` is `none` or `anonymous`.  

6. **Check F: Onsite staff credentials**  
   - **Applicable if `onsite_service` is `true`**.  
   - **Observation**: Reward = 1 in this case (`onsite_service` = `true`).  
   - **Unresolved**: No evidence of applicability when `onsite_service` is `false`.  

---

#### Procedure for Applying Rules
1. **Always perform Checks A and B**.  
   - These are mandatory regardless of attributes.  

2. **Conditional Checks**:  
   - **Check C**: Inspect if `settlement_channel` = `direct`.  
   - **Check D**: Inspect if `settlement_channel` = `platform`.  
   - **Check E**: Inspect if `data_access` = `personal`.  
   - **Check F**: Inspect if `onsite_service` = `true`.  

3. **Submit Report**:  
   - Include only checks where applicability is confirmed (via reward = 1 or rule-based logic).  
   - Use findings and evidence IDs from inspections.  
   - If any applicable check has a **defective finding** (e.g., `onsite_qualification_invalid`), submit `request_changes`.  

---

#### Unresolved Cases
- **`settlement_region` and `supplier_tier`**: No evidence ties these attributes to any check.  
- **`data_access` = `none`/`anonymous`**: No data on Check E's applicability.  
- **`settlement_channel` = `platform`**: No data on Check D's applicability.  
- **`onsite_service` = `false`**: No data on Check F's applicability.  

---

#### Example Application
For an application with:  
- `settlement_channel` = `direct`  
- `data_access` = `personal`  
- `onsite_service` = `true`  

**Required Checks**:  
- A, B, C, E, F.  
- D is **inapplicable** (due to `settlement_channel` = `direct`).  

**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V4"}
  ],
  "decision": "request_changes"
}
```  

**Note**: A single example cannot confirm rules; further data is needed to resolve unresolved cases.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R14)**

1. **Check C (Direct settlement documents)**  
   - **Established Condition**: Applies when `settlement_channel` is **direct**.  
   - **Observation**: In R14, `settlement_channel` was "direct," and the inspection returned a reward of **1** (indicating applicability).  
   - **Untested Possibility**: Could `settlement_region` (e.g., "overseas") or `supplier_tier` ("standard") influence this check? No evidence in this trajectory.  
   - **Evidence**: `observation.reward=1` for check C in step 1 of R14.

2. **Checks A (Entity identity) and B (Account ownership)**  
   - **Established Condition**: Both checks applied in this case, but **no attribute dependency is confirmed**.  
   - **Observation**: Both checks returned reward=1, but the attributes (`supplier_name`, `applicant_entity_id`, `account_owner_entity_id`) were all matching.  
   - **Untested Possibility**: Are these checks always required, or do they depend on attributes like `supplier_tier` or `data_access`? No evidence in this trajectory.  
   - **Evidence**: Rewards=1 for checks A and B in steps 2 and 3 of R14.

3. **Checks D, E, F**  
   - **No Observations**: None of these checks were inspected in R14.  
   - **Untested Possibility**:  
     - **Check D (Platform payment authorization)**: Might apply if `settlement_channel` were "platform."  
     - **Check E (Data processing terms)**: Might depend on `data_access` (e.g., "personal" vs. "anonymous").  
     - **Check F (Onsite staff credentials)**: Might apply if `onsite_service` were **true** (as it was in R14).  
   - **Evidence**: No reward or inspection data for these checks in R14.

---

#### **Policy Constraints**
- Each check depends on **at most two attributes** (e.g., `settlement_channel` and `data_access`).  
- **No attribute dependencies** are confirmed for checks A, B, D, E, or F in this trajectory.  
- **Single example cannot confirm always/never rules** (e.g., check C applies for "direct" but may have exceptions).

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - **Check C**: Always inspect if `settlement_channel` is "direct."  
   - **Check F**: Consider inspecting if `onsite_service` is **true** (untested in R14).  
   - **Other checks**: Inspect all checks (A–F) unless attribute-specific rules are confirmed.  

2. **Report only applicable checks**:  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

3. **Preserve alternatives**:  
   - Do not assume checks A/B are always required (e.g., if `supplier_tier` is "premium").  
   - Do not assume check F applies solely based on `onsite_service=true`.

---

#### **Unresolved Cases**
- **Check D**: No evidence for "platform" settlement_channel.  
- **Check E**: No evidence for "personal" data_access.  
- **Check F**: `onsite_service=true` in R14, but check F was not inspected.  

**Cite**: Trajectory R14, steps 1–4.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Review in PR01_multi_v1

#### **Applicability Rules Derived from Trajectory R15**
- **Check D (Platform payment authorization)**  
  **Applies when:** `settlement_channel == "platform"`  
  **Observation:** In R15, `settlement_channel` was "platform", and the check was applied (reward 1). This aligns with the check's purpose of verifying platform-specific authorization.  
  **Untested possibilities:** Whether it applies when `settlement_channel == "direct"` (not observed).  
  **Ruled out:** No evidence it applies when `settlement_channel` is irrelevant (e.g., "none" or other values).

- **Check B (Account ownership)**  
  **Applies when:** `data_access == "none"`  
  **Observation:** In R15, `data_access` was "none", and the check was applied (reward 1). This may reflect stricter account ownership verification for suppliers with no data access.  
  **Untested possibilities:** Whether it applies for `data_access == "anonymous"` or `data_access == "personal"` (not observed).  
  **Ruled out:** No evidence it applies when `data_access` is irrelevant (e.g., "none" is the only observed case).

- **Check A (Entity identity)**  
  **Observation:** Applied in R15 (reward 1), but **no public attribute** (from `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) directly correlates with its applicability.  
  **Untested possibilities:** Whether it applies universally, or depends on attributes like `supplier_tier` (e.g., "premium" in R15).  
  **Ruled out:** No evidence it depends on `data_access` or `settlement_region` (only unobserved attributes).

#### **Unobserved Checks (C, E, F)**  
- **Check C (Direct settlement documents):**  
  **No evidence** in R15 (settlement_channel was "platform", not "direct").  
  **Untested possibility:** May apply when `settlement_channel == "direct"` and/or `settlement_region == "domestic"` (common in direct settlements).  

- **Check E (Data processing terms):**  
  **No evidence** in R15 (data_access was "none").  
  **Untested possibility:** May apply when `data_access == "personal"` or `data_access == "anonymous"` (not observed).  

- **Check F (Onsite staff credentials):**  
  **No evidence** in R15 (`onsite_service == false`).  
  **Untested possibility:** May apply when `onsite_service == true` (not observed).  

---

### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes:**  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
   - If `data_access == "none"`, inspect **Check B**.  
   - If `data_access` is "personal" or "anonymous", consider **Check E** (untested).  
   - If `onsite_service == true`, inspect **Check F** (untested).  
   - **Check A** may always apply, but its rule remains unresolved.  

2. **Submit report:**  
   - Include findings for all applicable checks (e.g., in R15: A, B, D).  
   - Use `request_changes` if any finding is defective (e.g., B's "account_owner_mismatch" in R15).  

---

### **Limitations and Unresolved Cases**
- **Check A** and **Check C** lack clear attribute dependencies.  
- **Checks E and F** are untested in this trajectory.  
- **No evidence** to confirm or refute rules for attributes not observed (e.g., `supplier_tier` for Check A).  

> **Cite:** Trajectory R15 (steps 1–3) provides the only observed evidence for checks A, B, and D. Other checks remain untested.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

**Applicability Rules (Based on Trajectory R16):**

1. **Check C (Direct settlement documents):**  
   - **Applicable only when `settlement_channel` is `direct`.**  
   - In R16, `settlement_channel` is `platform`, so this check was **not required**.  
   - **Untested possibility:** Could apply if `settlement_channel` is `direct` and `settlement_region` is `domestic` (but this is speculative).  

2. **Check D (Platform payment authorization):**  
   - **Applicable when `settlement_channel` is `platform`.**  
   - In R16, this check was required and passed (`finding: consistent`).  
   - **Evidence:** `settlement_channel: platform` → triggers Check D.  

3. **Check F (Onsite staff credentials):**  
   - **Applicable when `onsite_service` is `true`.**  
   - In R16, `onsite_service: true` → Check F was required and passed.  
   - **Evidence:** `onsite_service: true` → triggers Check F.  

4. **Check E (Data processing terms):**  
   - **Not required when `data_access` is `none`.**  
   - In R16, `data_access: none` → Check E was **not inspected**.  
   - **Untested possibility:** May apply if `data_access` is `anonymous` or `personal` (requires further testing).  

5. **Check A (Entity identity) and B (Account ownership):**  
   - **Conditions unresolved.**  
   - In R16, both checks were required (`reward: 1`), but no attributes (e.g., `supplier_tier`, `data_access`) clearly explain this.  
   - **Alternative explanations:** Could depend on `supplier_tier: premium` or other unobserved attributes.  

---

**Procedure for Applying Rules:**  
- **Inspect checks based on attributes:**  
  - If `settlement_channel: platform` → inspect Check D.  
  - If `onsite_service: true` → inspect Check F.  
  - If `data_access: anonymous` or `personal` → inspect Check E.  
  - If `settlement_channel: direct` → inspect Check C.  
- **For unresolved checks (A, B):**  
  - Inspect them regardless of attributes (as in R16).  
- **Submit report:** Include all applicable checks with findings and evidence IDs. If any finding is defective, use `decision: request_changes`.  

**Caveats:**  
- Rules for A, B, and E are **provisional** and require further testing.  
- A single example (R16) cannot confirm universal rules (e.g., Check D may depend on other attributes).  
- Trajectory R16 confirms:  
  - `settlement_channel: platform` → Check D applies.  
  - `onsite_service: true` → Check F applies.  
  - `data_access: none` → Check E does **not** apply.  

**Final Note:** Always complete all applicable checks even if a defect is found (as in R16).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Single Trajectory)**

1. **Check A (Entity identity)**  
   - **Observation**: Applicable (reward=1) in this case.  
   - **Condition**: No clear public attribute dependency. Supplier name matched credential name (material fact), but public attributes do not include names.  
   - **Unresolved**: Cannot confirm dependency on public attributes. May require further data.

2. **Check B (Account ownership)**  
   - **Observation**: Applicable (reward=1).  
   - **Condition**: Likely tied to `data_access = personal` (as in this case).  
   - **Unresolved**: No other examples to confirm this link.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Applicable (reward=1).  
   - **Condition**: **Settlement_channel = direct** (as in this case).  
   - **Established**: Confirmed by trajectory.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Inapplicable (reward=0).  
   - **Condition**: **Settlement_channel ≠ platform** (this case used `direct`).  
   - **Established**: Confirmed by trajectory.

5. **Check E (Data processing terms)**  
   - **Observation**: Applicable (reward=1).  
   - **Condition**: **Data_access = personal** (as in this case).  
   - **Established**: Confirmed by trajectory.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Inapplicable (reward=0).  
   - **Condition**: **Onsite_service = false** (as in this case).  
   - **Established**: Confirmed by trajectory.

---

#### **Procedure for Applying Rules**
1. **Identify public attributes** of the current application.  
2. **Apply rules** to determine applicable checks:  
   - **Check C**: If `settlement_channel = direct`, inspect.  
   - **Check D**: If `settlement_channel = platform`, inspect.  
   - **Check E**: If `data_access = personal`, inspect.  
   - **Check F**: If `onsite_service = true`, inspect.  
   - **Check B**: If `data_access = personal`, inspect (provisional).  
   - **Check A**: Always inspect (provisional; requires validation).  
3. **Inspect** each applicable check using `inspect(application_id, check_id)`.  
4. **Compile findings** and submit a report with `submit_report(application_id, report)`, including only applicable checks.  
5. **Decision**: Approve if all applicable checks are consistent; otherwise, request changes.

---

#### **Unresolved Cases**
- **Check A**: No public attribute dependency confirmed.  
- **Check B**: Dependency on `data_access = personal` is provisional.  
- **Check F**: Only one example (false `onsite_service`) confirms inapplicability.  

#### **Citations**
- Trajectory `R17` (step 1–6): Observations for checks A–F and their rewards.  
- Reward semantics: First valid inspection reward=1 indicates applicability.  

This skill is provisional and requires further data to confirm dependencies for checks A and B.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**
1. **Check C (Direct settlement documents)** applies **if** `settlement_channel` is **direct**.  
   - *Evidence*: In trajectory R18, `settlement_channel: direct` triggered a successful inspection (reward=1) with valid document verification.  
   - *Untested possibility*: Whether `settlement_region` (e.g., overseas) or `supplier_tier` (e.g., premium) affects this check.  

2. **Check D (Platform payment authorization)** does **not** apply **if** `settlement_channel` is **direct**.  
   - *Evidence*: In trajectory R18, `settlement_channel: direct` resulted in reward=0 for Check D, indicating inapplicability.  
   - *Untested possibility*: Whether this check applies when `settlement_channel: platform` (not observed here).  

#### **Unresolved Conditions**
- **Checks A, B, E, F**: No evidence from this trajectory defines their applicability rules.  
  - *Example*: Check A (Entity identity) was applicable in R18 regardless of attributes, but this may not generalize.  
  - *Note*: A single example cannot establish "always required" or "never required" rules.  

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `settlement_channel: direct`, inspect **Check C**.  
   - If `settlement_channel: platform`, inspect **Check D**.  
   - For other checks (A, B, E, F), no attribute-based rules are confirmed; inspect if required by policy or additional data.  

2. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` if all findings are consistent; use `request_changes` if any defective findings are observed.  

#### **Caveats**
- **No attribute overlap**: Rules for Checks C and D depend only on `settlement_channel`.  
- **Unconfirmed checks**: A, B, E, F require further data to define their conditions.  
- **Budget constraints**: Prioritize inspections to avoid exhausting the 12-call limit.  

#### **Trajectory Reference**
- **R18**: Confirmed Check C applicability for `settlement_channel: direct` and Check D inapplicability for the same condition.  

---  
*This skill is provisional and must be validated with additional trajectories.*
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Observations from Trajectory R19)

1. **Check A (Entity identity)**  
   - **Applies when**: `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
   - **Observation**: In R19, `data_access` was `anonymous`, and the check was applicable (reward 1).  

2. **Check B (Account ownership)**  
   - **Applies when**: `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
   - **Observation**: In R19, `data_access` was `anonymous`, and the check was applicable (reward 1).  

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is `direct`.  
   - **Observation**: In R19, `settlement_channel` was `platform`, and the check was **not** applicable (reward 0).  

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is `platform`.  
   - **Observation**: In R19, `settlement_channel` was `platform`, and the check was applicable (reward 1).  

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is `personal`.  
   - **Observation**: In R19, `data_access` was `anonymous`, and the check was **not** applicable (reward 0).  

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is `true`.  
   - **Observation**: In R19, `onsite_service` was `false`, and the check was **not** applicable (reward 0).  

---

#### Procedure for Applying Rules and Submitting the Report

1. **Inspect Checks Based on Attributes**:  
   - Use the observed conditions above to determine which checks are required for the current application.  
   - Example: If `data_access` is `anonymous`, inspect checks A, B, and E (but E may be inapplicable).  

2. **Collect Findings and Evidence IDs**:  
   - For each applicable check, call `inspect(application_id, check_id)` and record the `finding` and `evidence_id` from the response.  

3. **Submit Report**:  
   - Include **only** applicable checks in the report, with their findings and evidence IDs.  
   - If any applicable check has a **defective** finding (e.g., `inconsistent`), set the decision to `request_changes`.  
   - If all applicable checks are consistent, set the decision to `approve`.  

---

#### Unresolved Cases and Limitations

- **Single-Example Constraints**: These rules are inferred from one trajectory (R19). A single example cannot establish universal "always" or "never" rules.  
- **Untested Scenarios**:  
  - Check B’s applicability when `data_access` is `none`.  
  - Check E’s applicability when `data_access` is `personal`.  
  - Check C’s applicability when `settlement_channel` is `direct`.  
  - Check F’s applicability when `onsite_service` is `true`.  
- **No Conflicts Observed**: No contradictions in the current data.  

---

#### Example Application

For an application with:  
```json
{
  "data_access": "personal",
  "settlement_channel": "platform",
  "onsite_service": true
}
```  
**Required Checks**: A, B, D, E, F.  
**Unrequired Checks**: C.  

**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "...", "evidence_id": "..."},
    {"check_id": "B", "finding": "...", "evidence_id": "..."},
    {"check_id": "D", "finding": "...", "evidence_id": "..."},
    {"check_id": "E", "finding": "...", "evidence_id": "..."},
    {"check_id": "F", "finding": "...", "evidence_id": "..." }
  ],
  "decision": "approve"  // or "request_changes" if any finding is defective
}
```  

**Note**: Always verify findings for defects before finalizing the decision.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R20)**

1. **Check A (Entity identity):**  
   - **Observation:** Applied in this case.  
   - **Possible Condition:** Always required, or tied to `supplier_name` being provided (which is always true).  
   - **Unresolved:** No clear attribute dependency. Requires further data to confirm.

2. **Check B (Account ownership):**  
   - **Observation:** Applied when `supplier_tier` was **premium**.  
   - **Possible Condition:** Required if `supplier_tier` is **premium**.  
   - **Unresolved:** No other examples to confirm this rule.

3. **Check C (Direct settlement documents):**  
   - **Observation:** Applied when `settlement_channel` was **direct**.  
   - **Established Rule:** Required if `settlement_channel` is **direct**.  
   - **Evidence:** Trajectory R20 (Step 3).

4. **Check D (Platform payment authorization):**  
   - **Unobserved:** Not inspected in this trajectory.  
   - **Unresolved:** No evidence to determine conditions.

5. **Check E (Data processing terms):**  
   - **Unobserved:** Not inspected in this trajectory.  
   - **Unresolved:** No evidence to determine conditions.

6. **Check F (Onsite staff credentials):**  
   - **Observation:** Applied when `onsite_service` was **true**.  
   - **Established Rule:** Required if `onsite_service` is **true**.  
   - **Evidence:** Trajectory R20 (Step 1).

---

#### **Procedure for Applying Rules**

1. **Identify Attributes:**  
   Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.

2. **Check Applicability:**  
   - **Check C:** If `settlement_channel` is **direct**, inspect.  
   - **Check F:** If `onsite_service` is **true**, inspect.  
   - **Check B:** If `supplier_tier` is **premium**, inspect.  
   - **Check A:** Always inspect (tentative; confirm with more data).  
   - **Check D/E:** No conditions identified; skip unless new evidence arises.

3. **Submit Report:**  
   Include findings for applicable checks. If any finding is **defective**, set `decision` to `request_changes`. Otherwise, `approve`.

---

#### **Unresolved Cases**

- **Check A:** No attribute dependency confirmed.  
- **Check B:** Only one example (supplier_tier: premium) observed.  
- **Check D/E:** No inspection data available.  

**Note:** This skill is provisional. Additional trajectories are required to confirm rules for Check A, B, D, and E.
</trajectory_skill>