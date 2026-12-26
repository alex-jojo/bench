<trajectory_skill id="R01">


### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules**
1. **Check E (Data Processing Terms)**  
   - **Required when**: `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
   - **Observation**: In trajectory **R01**, `data_access` was `none`, and the first inspection of **E** earned a **reward of 0**, indicating the check does **not apply**. This aligns with the rule that `data_access = none` excludes **E**.  

2. **Check D (Platform Payment Authorization)**  
   - **Required when**: `settlement_channel` is `platform`.  
   - **Observation**: In **R01**, `settlement_channel` was `direct`, and the first inspection of **D** earned a **reward of 0**, confirming the check does **not apply** when `settlement_channel ≠ platform`.  

---

#### **Unresolved Applicability**
- **Check B (Account Ownership)**  
  - **Observation**: In **R01**, the first inspection of **B** earned a **reward of 1**, indicating the check **applies**. However, the public attributes (`data_access = none`, `onsite_service = false`, `supplier_tier = standard`) do not clearly explain this.  
  - **Possibilities**:  
    - **Always required** (no attribute dependency).  
    - **Depends on** `supplier_tier` (e.g., required for `standard` but not `premium`).  
    - **Depends on** `data_access` (e.g., required when `data_access ≠ none`).  
  - **No evidence** to distinguish these hypotheses.  

- **Checks A, C, F**  
  - **No observations** in **R01**. Applicability conditions remain **untested**.  

---

#### **Procedural Guidance**
1. **Inspect checks** based on the following rules:  
   - **E**: Only if `data_access ≠ none`.  
   - **D**: Only if `settlement_channel = platform`.  
   - **B**: Always inspect (tentative), but **validate** with additional data.  
   - **A, C, F**: No rules established; **inspect if required by other attributes** (e.g., `onsite_service = true` for **F**).  

2. **Submit Report**:  
   - Include **only** checks with **reward = 1** (applies) or **defective findings**.  
   - Use **`request_changes`** if any applicable check has a **defective finding** (e.g., `finding = inconsistent`).  

---

#### **Key Citations**
- **R01**:  
  - **Check E**: `data_access = none` → reward 0 (does not apply).  
  - **Check D**: `settlement_channel = direct` → reward 0 (does not apply).  
  - **Check B**: reward 1 (applies), but no attribute link confirmed.  

**Unresolved**: Rules for **B**, **A**, **C**, and **F** require further data. Do not assume always/never rules from single examples.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Inferred Applicability Rules**
Based on **trajectory R02**, the following rules are supported by the evidence:

1. **Check C (Direct settlement documents)** is **required when `settlement_channel` is `direct`**.  
   - Observed in R02: `settlement_channel: direct` → Check C was inspected and marked *consistent*.  
   - **Evidence**: Step 5 (reward=1) for `check_id: C`.

2. **Check F (Onsite staff credentials)** is **required when `onsite_service` is `true`**.  
   - Observed in R02: `onsite_service: true` → Check F was inspected and marked *onsite_qualification_invalid*.  
   - **Evidence**: Step 2 (reward=1) for `check_id: F`.

3. **Check E (Data processing terms)** is **required when `data_access` is `anonymous` or `personal`**.  
   - Observed in R02: `data_access: anonymous` → Check E was inspected and marked *consistent*.  
   - **Evidence**: Step 4 (reward=1) for `check_id: E`.

4. **Check B (Account ownership)** and **Check A (Entity identity)** were inspected in R02 but **no attribute conditions** were identified due to limited data.  
   - **Unresolved**: No attribute dependencies inferred (e.g., `supplier_tier`, `settlement_region`).  
   - **Observation**: Both checks were applied regardless of the attributes in this case.

5. **Check D (Platform payment authorization)** was **not inspected** in R02.  
   - **Unresolved**: No evidence to determine applicability conditions.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - If `settlement_channel: direct` → **inspect Check C**.
   - If `onsite_service: true` → **inspect Check F**.
   - If `data_access: anonymous` or `personal` → **inspect Check E**.
   - For `Check A` and `Check B`, inspect **unconditionally** (based on R02, but note this may vary in other cases).

2. **Submit report**:
   - Include all applicable checks with their findings and evidence IDs.
   - If any check has a **defective finding** (e.g., `onsite_qualification_invalid`), set `decision: request_changes`.
   - Use `submit_report` after inspecting all applicable checks.

---

#### **Unresolved Cases**
- **Check A** and **Check B** may depend on other attributes (e.g., `supplier_tier`, `settlement_region`) not observed in R02.
- **Check D** applicability is unknown due to no inspection in this trajectory.
- **Check E** may also apply when `data_access: none`, but this is not confirmed (R02 only shows `anonymous`).

---

#### **Caveats**
- A single example (R02) cannot establish **always** or **never** rules. For example, Check C may also apply when `settlement_channel: platform` in other cases.
- **Material validity** (e.g., `qualification_valid: false` in Check F) does not override applicability; it affects the **finding**, not the **requirement** to inspect.
- Always verify **attribute values** against the application profile before inspecting checks.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Conditions)**

| Check ID | Applicability Rule | Evidence from Trajectory R03 (Step) | Notes |
|----------|---------------------|-------------------------------------|-------|
| **A** (Entity identity) | **Unresolved** | Reward: 1 (Step 1) | No attributes link to name matching; cannot infer rule from single example. |
| **B** (Account ownership) | **Supplier_tier = premium** | Reward: 1 (Step 4) | Applicable in this case, but untested for `standard` tier. |
| **C** (Direct settlement documents) | **settlement_channel = direct** | Reward: 1 (Step 5) | Confirmed required for direct payments; untested for `platform`. |
| **D** (Platform payment authorization) | **Untested** | Not inspected in this trajectory | No evidence for applicability conditions. |
| **E** (Data processing terms) | **data_access ≠ none** | Reward: 1 (Step 2) | Required for `anonymous` or `personal`; untested for `none`. |
| **F** (Onsite staff credentials) | **onsite_service = true** | Reward: 1 (Step 3) | Confirmed required for onsite services; untested for `false`. |

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attributes**:
   - **Check C**: Always inspect if `settlement_channel = direct`.
   - **Check E**: Always inspect if `data_access` is `anonymous` or `personal`.
   - **Check F**: Always inspect if `onsite_service = true`.
   - **Check B**: Inspect if `supplier_tier = premium` (provisional).
   - **Check A**: Inspect unconditionally (provisional, but unresolved).
   - **Check D**: Not applicable in this case; untested.

2. **Report findings**:
   - Include all applicable checks (based on attributes) with their findings and evidence IDs.
   - Use `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid` for Check F).
   - Use `approve` if all applicable checks are consistent.

---

#### **Unresolved and Untested Cases**

- **Check A**: No attribute links to name matching; cannot generalize.
- **Check B**: Only tested for `premium` tier; behavior for `standard` is unknown.
- **Check D**: No inspection data; conditions unknown.
- **Check E**: Untested for `data_access = none`.
- **Check F**: Untested for `onsite_service = false`.

---

#### **Example Application**

For an application with:
- `settlement_channel = direct`
- `data_access = anonymous`
- `onsite_service = true`
- `supplier_tier = premium`

**Required checks**:
- **C** (direct settlement), **E** (data access), **F** (onsite), **B** (premium tier), **A** (unresolved, but included as per provisional rule).

**Decision**: `request_changes` if any findings (e.g., Check F) are defective. Otherwise, `approve`.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

**Applicability Rules Derived from Trajectory R04:**

| Check ID | Applicability Condition                     | Evidence from Trajectory R04                                                                 |
|----------|---------------------------------------------|-----------------------------------------------------------------------------------------------|
| **A**    | `data_access ≠ "none"`                      | Applied (reward=1) when `data_access="anonymous"` (not "none").                              |
| **B**    | `settlement_channel = "platform"`           | Applied (reward=1) when `settlement_channel="platform"`.                                     |
| **C**    | `settlement_channel = "direct"`             | Not applied (no inspection). `settlement_channel="platform"` in this case.                  |
| **D**    | `settlement_channel = "platform" AND supplier_tier = "premium"` | Not applied (no inspection). `supplier_tier="standard"` in this case.                        |
| **E**    | `data_access ≠ "none"`                      | Applied (reward=1) when `data_access="anonymous"` (not "none").                              |
| **F**    | `onsite_service = true`                     | Not applied (no inspection). `onsite_service=false` in this case.                             |

---

**Procedure for Applying Rules and Submitting Report:**

1. **Inspect Checks Based on Attributes:**
   - **Check A** and **E**: Inspect if `data_access` is `anonymous` or `personal` (i.e., not `none`).
   - **Check B**: Inspect if `settlement_channel` is `platform`.
   - **Check C**: Inspect if `settlement_channel` is `direct`.
   - **Check D**: Inspect if `settlement_channel` is `platform` **and** `supplier_tier` is `premium`.
   - **Check F**: Inspect if `onsite_service` is `true`.

2. **Report Compilation:**
   - Include only checks with confirmed applicability (based on the above rules).
   - Use findings and evidence IDs from successful inspections.
   - If any applicable check has a **defective finding** (e.g., `subject_identity_mismatch`), submit `request_changes`.

---

**Unresolved Cases:**
- **Check D** and **Check F** are not triggered in this trajectory, so their full applicability conditions remain untested.
- **Check B** is applied here due to `settlement_channel="platform"`, but it is unclear if it is also required for `settlement_channel="direct"` or other tiers.

**Citations:**
- Trajectory R04, steps 1–4: Observations confirm applicability of checks A, B, and E under the conditions noted.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

**Applicability Rules (Based on Observed Trajectory R05):**

1. **Check A (Entity Identity)**  
   - **Applies when:** `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
   - **Observation:** In R05, `data_access = anonymous`, and the check was performed (`reward = 1`).  
   - **Unresolved:** No evidence for `data_access = none` or `supplier_tier = premium`.

2. **Check B (Account Ownership)**  
   - **Applies when:** `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
   - **Observation:** In R05, `data_access = anonymous`, and the check was performed (`reward = 1`).  
   - **Unresolved:** No evidence for `data_access = none` or `supplier_tier = premium`.

3. **Check C (Direct Settlement Documents)**  
   - **Applies when:** `settlement_channel = direct`.  
   - **Observation:** In R05, `settlement_channel = platform`, so the check was **not** performed.  
   - **Unresolved:** No evidence for `settlement_channel = direct`.

4. **Check D (Platform Payment Authorization)**  
   - **Applies when:** `settlement_channel = platform`.  
   - **Observation:** In R05, `settlement_channel = platform`, and the check was performed (`reward = 1`).  
   - **Unresolved:** No evidence for `settlement_channel = direct`.

5. **Check E (Data Processing Terms)**  
   - **Applies when:** `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
   - **Observation:** In R05, `data_access = anonymous`, and the check was performed (`reward = 1`).  
   - **Unresolved:** No evidence for `data_access = none`.

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service = true`.  
   - **Observation:** In R05, `onsite_service = false`, so the check was **not** performed.  
   - **Unresolved:** No evidence for `onsite_service = true`.

---

### Procedure for Applying Rules

1. **Extract Public Attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Determine Applicable Checks** based on the above rules.  
   - Example: If `data_access = anonymous`, perform **A, B, E**.  
   - If `settlement_channel = platform`, perform **D**.  
   - If `onsite_service = true`, perform **F**.

3. **Inspect Each Applicable Check** using the `inspect` tool, collecting `finding` and `evidence_id`.  
   - Example: For R05, checks **A, B, D, E** were performed.

4. **Submit Report** with all applicable checks and findings:  
   - Use `submit_report` with `decision = approve` if all findings are `consistent`.  
   - Use `decision = request_changes` if any finding is `defective`.

---

### Notes on Unresolved Cases

- **Check C and F** require additional trajectories where `settlement_channel = direct` or `onsite_service = true`, respectively.  
- **Check A, B, E** depend on `data_access`, but no evidence exists for `data_access = none`.  
- **Supplier_tier** (standard/premium) is not yet linked to any check’s applicability.  

**Cite:** Trajectory R05 (steps 1–4), where `data_access = anonymous`, `settlement_channel = platform`, and `onsite_service = false`.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R06)**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In trajectory R06, the check was applied and rewarded `1` (applicable) for `settlement_channel: direct`. No other conditions (e.g., `settlement_region`) were observed to influence this check.  
   - **Unresolved**: Whether `settlement_region` affects this check (e.g., only for domestic settlements) remains untested.

2. **Check A (Entity identity)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R06, `data_access: personal` and the check was applied (`reward: 1`). This suggests a link, but no other examples confirm this rule.  
   - **Unresolved**: No evidence yet confirms whether this check applies to `data_access: anonymous` or `none`.

3. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier == "standard"`  
   - **Observation**: In R06, `supplier_tier: standard` and the check was applied (`reward: 1`). No other tiers were tested.  
   - **Unresolved**: Whether this check applies to `supplier_tier: premium` is unknown.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: Not tested in R06 (since `onsite_service: false`). No evidence yet confirms this rule.  
   - **Unresolved**: No data to validate this hypothesis.

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: Not tested in R06. No evidence to confirm or refute this.  
   - **Unresolved**: No data.

6. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: Not tested in R06 (since `settlement_channel: direct`). No evidence.  
   - **Unresolved**: No data.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attribute conditions**:  
   - Use the above rules to determine which checks to inspect. For example, if `settlement_channel: direct`, inspect **Check C**.  
   - If `data_access: personal`, inspect **Checks A and E**.  
   - If `supplier_tier: standard`, inspect **Check B**.  
   - If `onsite_service: true`, inspect **Check F**.  

2. **Submit report**:  
   - Include only checks that were successfully inspected (with `reward: 1` or `reward: 0` from first valid inspection).  
   - If any finding is defective (e.g., `subject_identity_mismatch`), set `decision: request_changes`.  

3. **Reserve one call for submission** (ensure ≤12 total calls).  

---

#### **Limitations and Unresolved Cases**
- **Check A and E**: Only tested with `data_access: personal`. No evidence for `anonymous` or `none`.  
- **Check B**: Only tested with `supplier_tier: standard`. No data for `premium`.  
- **Check F and D**: Not tested in this trajectory. Hypotheses require validation.  
- **No evidence** that any check depends on more than one attribute (e.g., `settlement_region + settlement_channel`).  

**Cite**: Trajectory R06 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory **R07** and the attributes of the application (`settlement_region: overseas`, `settlement_channel: platform`, `data_access: none`, `onsite_service: true`, `supplier_tier: premium`), the following rules are inferred for each check:

| **Check** | **Applicable Conditions** | **Observations** | **Evidence** |
|----------|----------------------------|------------------|--------------|
| **A (Entity identity)** | Always required (tentative). | Reward: **1** (inspection successful). | No attributes explicitly link to this check, but it was applied and marked as applicable. |
| **B (Account ownership)** | `onsite_service: true` | Reward: **1** (inspection successful). | Check was applied when onsite_service was true. |
| **C (Direct settlement documents)** | `settlement_channel: direct` | Reward: **0** (not applicable). | Not required when settlement_channel is platform (as in this case). |
| **D (Platform payment authorization)** | `settlement_channel: platform AND data_access: personal/anonymous` | Reward: **0** (not applicable). | Not required when data_access is `none` (as in this case). |
| **E (Data processing terms)** | `data_access: anonymous OR personal` | Reward: **0** (not applicable). | Not required when data_access is `none` (as in this case). |
| **F (Onsite staff credentials)** | `onsite_service: true` | Reward: **1** (inspection successful). | Check was applied when onsite_service was true. |

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - **Check B** and **F** are always required if `onsite_service: true`.
   - **Check C** is required only if `settlement_channel: direct`.
   - **Check D** is required if `settlement_channel: platform` **and** `data_access: anonymous/personal`.
   - **Check E** is required if `data_access: anonymous/personal`.
   - **Check A** appears to be always required, but this is **tentative** due to limited data.

2. **Submit report**:
   - Include only checks with confirmed applicability (e.g., B, F, and possibly A).
   - Use findings and evidence IDs from successful inspections.
   - If any applicable check has a **defective finding**, submit `request_changes`.

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency is confirmed. Requires more data to determine if it depends on `supplier_tier` or another attribute.
- **Check D**: The rule involving `data_access` is speculative. Needs additional examples to confirm.
- **Check E**: Only one example exists (`data_access: none`). Requires more data to confirm the rule.

---

#### **Citations**
- **Trajectory R07**: 
  - Check B: Step 4, reward **1**.
  - Check F: Step 2, reward **1**.
  - Check C: Step 6, reward **0**.
  - Check D: Step 1, reward **0**.
  - Check E: Step 3, reward **0**.
  - Check A: Step 5, reward **1**.

This skill is provisional and should be validated with additional data for checks A and D.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R08)**  
1. **Check A (Entity identity)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R08, `data_access: personal` → reward 1.  
   - **Unresolved**: No evidence for `data_access: anonymous` or `none`.  

2. **Check B (Account ownership)**  
   - **Applies when**: `data_access` is **personal** **and** `onsite_service` is **true**.  
   - **Observation**: In R08, `data_access: personal` and `onsite_service: true` → reward 1.  
   - **Unresolved**: No evidence for combinations with `data_access: anonymous` or `onsite_service: false`.  

3. **Check C (Direct settlement documents)**  
   - **Does not apply when**: `settlement_channel` is **direct**.  
   - **Observation**: In R08, `settlement_channel: direct` → reward 0.  
   - **Unresolved**: No evidence for `settlement_channel: platform`.  

4. **Check D (Platform payment authorization)**  
   - **Does not apply when**: `settlement_channel` is **direct**.  
   - **Observation**: In R08, `settlement_channel: direct` → reward 0.  
   - **Unresolved**: No evidence for `settlement_channel: platform`.  

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R08, `data_access: personal` → reward 1.  
   - **Unresolved**: No evidence for `data_access: anonymous` or `none`.  

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R08, `onsite_service: true` → reward 1.  
   - **Unresolved**: No evidence for `onsite_service: false`.  

---

#### **Procedure for Applying the Rules**  
1. **Extract attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Determine applicable checks** using the rules above.  
   - Example: If `data_access: personal` and `onsite_service: true`, apply **A, B, E, F**.  
   - If `settlement_channel: direct`, skip **C and D**.  

3. **Inspect each applicable check** with `inspect(application_id, check_id)`.  
   - Record `finding` and `evidence_id` from the response.  

4. **Submit report** with:  
   - All applicable checks (with their `finding` and `evidence_id`).  
   - Decision: `approve` if all findings are consistent; `request_changes` if any finding is defective.  

---

#### **Key Limitations**  
- **Single-example constraints**: Rules are provisional and based on one trajectory (R08). No evidence for combinations like `settlement_channel: platform` or `data_access: anonymous`.  
- **No dependency on `supplier_tier` or `settlement_region`**: These attributes are not mentioned in the observed rules.  
- **Material validity vs. applicability**: A defective material (e.g., invalid certificate) may still earn a reward 1 for applicability.  

---

#### **Example Report for R08**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```  

**Citations**:  
- Check A: R08, step 4 (reward 1).  
- Check B: R08, step 2 (reward 1).  
- Check C: R08, step 5 (reward 0).  
- Check D: R08, step 6 (reward 0).  
- Check E: R08, step 3 (reward 1).  
- Check F: R08, step 1 (reward 1).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R09)**

1. **Check A (Entity identity)**  
   - **Observations**: Applicable when the supplier's name matches the credential name (reward=1).  
   - **Conditions**: No explicit attributes linked in this trajectory. May be universally required or tied to `supplier_tier` (e.g., premium).  
   - **Unresolved**: No evidence to confirm dependency on attributes.  

2. **Check B (Account ownership)**  
   - **Observations**: Applicable when the applicant's entity ID matches the account owner's (reward=1).  
   - **Conditions**: No explicit attributes linked. May be universally required.  
   - **Unresolved**: No evidence to confirm dependency on attributes.  

3. **Check C (Direct settlement documents)**  
   - **Observations**: Not inspected in this trajectory.  
   - **Hypothesis**: Likely applicable when `settlement_channel` is **direct** (as per check name).  
   - **Unresolved**: No direct evidence; requires further testing.  

4. **Check D (Platform payment authorization)**  
   - **Observations**: Reward=0 despite consistent findings.  
   - **Conditions**: **Inapplicable** when `settlement_channel` is **direct** (trajectory had `direct`).  
   - **Rule**: Applicable only if `settlement_channel` is **platform**.  

5. **Check E (Data processing terms)**  
   - **Observations**: Applicable when `data_access` is **anonymous** (reward=1).  
   - **Conditions**: Applicable if `data_access` is **anonymous** or **personal** (but not **none**).  
   - **Unresolved**: No evidence for `personal` case.  

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Not inspected in this trajectory.  
   - **Hypothesis**: Applicable only if `onsite_service` is **true** (trajectory had `false`).  
   - **Unresolved**: No direct evidence; requires further testing.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `settlement_channel` to determine **C** (direct) or **D** (platform).  
   - Use `data_access` to determine **E** (if not "none").  
   - Use `onsite_service` to determine **F** (if true).  
   - **A** and **B** may be universally required (no attribute dependency observed).  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., **E** for `data_access=anonymous`, **C** for `settlement_channel=direct`).  
   - If any applicable check has a **defective finding**, use `decision: request_changes`.  

---

#### **Limitations & Unresolved Cases**
- **A** and **B** lack attribute dependencies; further data needed to confirm universality.  
- **C** and **F** are hypothesized but untested in this trajectory.  
- **D** is ruled out for `settlement_channel=direct` (trajectory R09), but no evidence for `platform`.  

**Cite**: Trajectory R09 (steps 1–5) for observed applicability and reward patterns.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed from Trajectory R10)**

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In R10, the `settlement_channel` was `"platform"`, and the check was successfully inspected with reward `1`. This suggests the check is required for platform-based settlements.  
   - **Unresolved**: No evidence of when this check might be inapplicable (e.g., for `direct` settlements).  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"`  
   - **Evidence**: In R10, `data_access == "anonymous"`, and the check was inspected with reward `1`. The presence of data access (even anonymous) likely triggers this check.  
   - **Unresolved**: No evidence for `data_access == "none"` (e.g., whether the check is skipped in such cases).  

3. **Check B (Account ownership)**  
   - **Observation**: Inspected successfully with reward `1` in R10.  
   - **Unresolved**: No attributes explicitly tied to this check’s applicability (e.g., `supplier_tier`, `settlement_region`). No evidence to confirm if it is always required or conditional.  

4. **Check A (Entity identity)**  
   - **Observation**: Inspected successfully with reward `1` in R10.  
   - **Unresolved**: No attributes explicitly tied to this check’s applicability. The `supplier_tier` was `"premium"` in R10, but no pattern is confirmed.  

5. **Checks C and F**  
   - **Unresolved**: Not inspected in R10. No evidence to infer conditions for applicability.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - For `settlement_channel == "platform"`, inspect **Check D**.  
   - For `data_access != "none"`, inspect **Check E**.  
   - For other checks (A, B, C, F), no attribute-based conditions are confirmed; inspect if required by policy or prior experience.  

2. **Report findings**:  
   - Include only checks with observed applicability (e.g., D and E in R10).  
   - Use findings and evidence IDs from inspections.  
   - If any applicable check has a defective finding (e.g., A’s `subject_identity_mismatch`), submit `request_changes`.  

3. **Handle unresolved checks**:  
   - For checks without confirmed conditions (A, B, C, F), inspect if policy mandates them or if attributes suggest relevance (e.g., `supplier_tier` for A/B).  

---

#### **Unresolved Cases**
- **Check A/B**: No attribute-based conditions confirmed.  
- **Check C/F**: No evidence of applicability.  
- **Check D/E**: Only one example; need more data to confirm exclusivity (e.g., whether D is skipped for `direct` settlements).  

**Cite**: Trajectory R10 (steps 1–5), reward values, and attributes from the application profile.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Inferred from Trajectory R11**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In trajectory R11, `settlement_channel` was `"direct"`, and the check was rewarded with `1` (applicable). This aligns with the check's purpose of verifying direct settlement documentation.  
   - **Unresolved**: Whether other attributes (e.g., `settlement_region`) could also influence this check.  

2. **Check A (Entity identity)**  
   - **Applies when**: Always required?  
   - **Observation**: The check was rewarded with `1` in R11, but no attributes directly correlate to this check (e.g., `supplier_name` matches `credential_name`). The rule could depend on attributes like `supplier_tier` or `data_access`, but this is unconfirmed.  
   - **Unresolved**: No evidence to determine if this check is always required or conditional on specific attributes.  

3. **Check B (Account ownership)**  
   - **Applies when**: Possibly when `data_access == "none"` or `supplier_tier == "standard"`?  
   - **Observation**: In R11, `data_access` was `"none"` and `supplier_tier` was `"standard"`, and the check was rewarded with `1`. However, this is a single example and does not confirm a definitive rule.  
   - **Unresolved**: No evidence to rule out other attribute combinations (e.g., `data_access == "personal"`).  

#### **Untested Checks (No Applicability Evidence in R11)**
- **Check D (Platform payment authorization)**: Not tested in R11. Likely applies when `settlement_channel == "platform"`.  
- **Check E (Data processing terms)**: Not tested in R11. Possibly required when `data_access == "personal"` or `data_access == "anonymous"`.  
- **Check F (Onsite staff credentials)**: Not tested in R11. Likely applies when `onsite_service == true`.  

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `settlement_channel == "direct"`, inspect **Check C**.  
   - If `onsite_service == true`, inspect **Check F**.  
   - If `data_access == "personal"` or `data_access == "anonymous"`, inspect **Check E**.  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
2. **Always inspect Checks A and B** (based on R11, but unresolved conditions may apply).  

#### **Reporting**
- Include only checks with rewarded `1` findings (applicable) in the report.  
- Use `request_changes` if any finding is defective.  
- Example from R11:  
  ```json
  {
    "checks": [
      {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
      {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
      {"check_id": "C", "finding": "consistent", "evidence_id": "V2"}
    ],
    "decision": "approve"
  }
  ```  

#### **Limitations**
- **R11 provides insufficient data** to confirm rules for Checks A, B, D, E, F.  
- **No evidence** to distinguish between attributes (e.g., `supplier_tier` vs. `data_access`) for Checks A and B.  
- **Avoid assumptions** about checks not tested in R11 (e.g., D, E, F).  

Cite: Trajectory R11 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**  
Each check's applicability is determined by the following conditions, inferred from **trajectory R12** and its observations:

1. **Check A (Entity identity)**  
   - **Applies if**: Always required (reward = 1).  
   - **Observation**: Names matched (`applicant_name == credential_name`), but this is not directly tied to public attributes (e.g., `supplier_name` is part of the application, but no public attribute explicitly triggers this check).  
   - **Unresolved**: No clear dependency on public attributes. May be a universal requirement.

2. **Check B (Account ownership)**  
   - **Applies if**: `applicant_entity_id == account_owner_entity_id` (reward = 1).  
   - **Observation**: IDs matched, but this depends on material facts, not public attributes.  
   - **Unresolved**: No direct link to public attributes (e.g., `supplier_tier`, `settlement_region`). May be universally required or tied to unobserved conditions.

3. **Check C (Direct settlement documents)**  
   - **Does not apply if**: `settlement_channel == platform` (reward = 0).  
   - **Observation**: Check was inspected but marked inapplicable.  
   - **Rule**: Excluded when payments are processed via a platform (not direct).

4. **Check D (Platform payment authorization)**  
   - **Applies if**: `settlement_channel == platform` (but reward = 0 in this case).  
   - **Observation**: Check was inspected, but reward = 0 suggests it may not apply here.  
   - **Unresolved**: Conflicting evidence. May depend on another attribute (e.g., `supplier_tier == premium`), but not confirmed.

5. **Check E (Data processing terms)**  
   - **Applies if**: `data_access == personal` (reward = 1).  
   - **Observation**: Terms were present (`purpose_limitation`, `access_control`, `deletion`).  
   - **Rule**: Required when the supplier accesses personal data.

6. **Check F (Onsite staff credentials)**  
   - **Applies if**: `onsite_service == true` (reward = 1).  
   - **Observation**: Staff credential was invalid (`qualification_valid == false`), but the check was required due to onsite service.  
   - **Rule**: Mandatory when onsite service is provided.

---

#### **Procedure for Applying Rules**  
1. **Evaluate public attributes** of the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Select checks** based on the above rules:  
   - **Always required**: A (if unresolved), B (if unresolved).  
   - **Conditional**:  
     - C: Skip if `settlement_channel == platform`.  
     - D: Inspect if `settlement_channel == platform` (but verify with additional data).  
     - E: Required if `data_access == personal`.  
     - F: Required if `onsite_service == true`.  
3. **Inspect checks** using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and evidence IDs, using `submit_report`.  
   - **Decision**: `request_changes` if any applicable check has a defective finding (e.g., Check F in R12).  

---

#### **Unresolved Cases**  
- **Check B and A**: No clear dependency on public attributes.  
- **Check D**: Conflict between `settlement_channel == platform` (which should trigger the check) and reward = 0. Requires further data to resolve.  

**Cite**: Trajectory R12, steps 1–6.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R13)**

1. **Check A (Entity Identity)**  
   - **Applies when**: Always required (observed in this case).  
   - **Evidence**: Inspected in R13 (step 1) with reward `1`.  
   - **Unresolved**: No conditions tested for exceptions.  

2. **Check B (Account Ownership)**  
   - **Applies when**: Applicant's entity ID matches account owner's entity ID (observed in this case).  
   - **Evidence**: Inspected in R13 (step 3) with reward `1`.  
   - **Unresolved**: No data on cases where IDs differ.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is `true` (observed in this case).  
   - **Evidence**: Inspected in R13 (step 2) with reward `1`.  
   - **Unresolved**: No data on cases where `onsite_service` is `false`.  

4. **Checks C, D, E**  
   - **Untested**: No inspections recorded in this trajectory.  
   - **Possibility**: May depend on attributes like `settlement_region`, `settlement_channel`, or `data_access`, but no evidence to confirm.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks A, B, and F** for all applications, as they were required here.  
   - For **A**: Always inspect.  
   - For **B**: Compare `applicant_entity_id` with `account_owner_entity_id`.  
   - For **F**: Only inspect if `onsite_service` is `true`.  

2. **Ignore checks C, D, E** unless new data shows their conditions (e.g., `settlement_region`, `data_access`).  

3. **Submit report** with findings from applicable checks.  
   - If any finding is **defective**, use `request_changes`.  
   - If all findings are **consistent**, use `approve`.  

---

#### **Key Observations**
- **R13 (Trajectory ID)**:  
  - Application attributes: `onsite_service: true`, `supplier_tier: standard`.  
  - Checks A, B, F were required and passed.  
  - No evidence for other checks (C, D, E).  

- **Unresolved Cases**:  
  - No data on when checks C, D, E apply.  
  - No evidence to confirm if checks A/B are conditional (e.g., on `supplier_tier`).  

---

#### **Limitations**
- This skill is **provisional** and based on a single trajectory.  
- Do not assume checks A/B are always required without further testing.  
- Avoid applying rules to attributes not tested (e.g., `settlement_region`).  

**Cite**: Trajectory R13 (steps 1–4) for observed conditions.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

**Observed Conditions and Applicability Rules**  
Based on the trajectory **R14** (application `P1` with attributes: `settlement_region: overseas`, `settlement_channel: platform`, `data_access: anonymous`, `onsite_service: false`, `supplier_tier: premium`), the following rules are provisionally inferred:

1. **Check A (Entity identity)**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Evidence**: Applied successfully (reward `1`) in this case.  
   - **Unresolved**: Not tested for `supplier_tier == "standard"`.

2. **Check B (Account ownership)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: Applied successfully (reward `1`) here.  
   - **Unresolved**: No data on whether it applies for `settlement_channel == "direct"`.

3. **Check D (Platform payment authorization)**  
   - **Does not apply when**: `settlement_channel == "platform"`  
   - **Evidence**: First inspection earned reward `0`, indicating inapplicability.  
   - **Unresolved**: Untested for `settlement_channel == "direct"`.

4. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"` (i.e., `anonymous` or `personal`)  
   - **Evidence**: Applied successfully (reward `1`) with `data_access: "anonymous"`.  
   - **Unresolved**: Not tested for `data_access: "none"`.

5. **Check F (Onsite staff credentials)**  
   - **Unresolved**: Not tested in this case (`onsite_service: false`).  
   - **Hypothesis**: May apply when `onsite_service: true`.

---

**Procedure for Applying Rules**  
1. **Identify public attributes** of the current application.  
2. **Map checks to attributes** using the inferred rules:  
   - If `settlement_channel == "platform"` → apply **Check B**, skip **Check D**.  
   - If `data_access != "none"` → apply **Check E**.  
   - If `supplier_tier == "premium"` → apply **Check A**.  
   - If `onsite_service: true` → apply **Check F**.  
3. **Inspect each applicable check** using the `inspect` tool.  
4. **Submit a report** with findings and evidence IDs, using `submit_report`.  
   - **Decision**: `approve` if all findings are consistent; `request_changes` if any finding is defective.  

**Limitations**  
- Rules are provisional and based on a single trajectory.  
- **Check D** and **Check F** require further testing to confirm their conditions.  
- **Check A** and **Check E** may depend on attributes not fully explored here.  

**Citations**  
- **Check A**: Step 3, reward `1` (R14).  
- **Check B**: Step 1, reward `1` (R14).  
- **Check D**: Step 4, reward `0` (R14).  
- **Check E**: Step 2, reward `1` (R14).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Application Review (Instance R15)

#### **Applicability Rules (Based on Trajectory R15)**
1. **Check A (Entity Identity)**  
   - **Applicable when**: `onsite_service` is **true** (as in this case, where onsite_service = true and the check was applied).  
   - **Observation**: The first successful inspection of A earned a reward of 1, indicating applicability.  
   - **Unresolved**: No data on whether `supplier_tier` (premium) or other attributes influence A.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: Always required? (Reward = 1 here, but no attributes directly linked to B in this case.)  
   - **Observation**: No attributes explicitly tied to B in this instance.  
   - **Unresolved**: No evidence to confirm or reject dependency on attributes like `data_access` or `supplier_tier`.  

3. **Check C (Direct Settlement Documents)**  
   - **Untested possibility**: May be required when `settlement_channel` is **direct** (as in this application).  
   - **Observation**: Not inspected in this episode.  
   - **Evidence rules out**: No reward or inspection attempt for C here, but this does not confirm inapplicability.  

4. **Check D (Platform Payment Authorization)**  
   - **Untested possibility**: May be required when `settlement_channel` is **platform** (not the case here).  
   - **Observation**: Not inspected in this episode.  
   - **Evidence rules out**: No reward or inspection attempt for D here, but this does not confirm inapplicability.  

5. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is **personal** (as in this case, where data_access = personal).  
   - **Observation**: Reward = 1, confirming applicability.  
   - **Unresolved**: No data on whether `supplier_tier` (premium) affects E.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is **true** (as in this case, where onsite_service = true).  
   - **Observation**: Reward = 1, confirming applicability.  
   - **Unresolved**: No data on whether `supplier_tier` (premium) affects F.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Check applicability** per rule:  
   - **A**: If `onsite_service` is true → inspect A.  
   - **E**: If `data_access` is personal → inspect E.  
   - **F**: If `onsite_service` is true → inspect F.  
   - **C/D**: If `settlement_channel` is direct/platform, inspect C/D (untested in this case).  
   - **B**: Always inspect (no attribute dependency confirmed).  
3. **Submit report** with findings for all applicable checks.  
   - If any check has a **defective finding** (e.g., A’s `subject_identity_mismatch`), set decision to `request_changes`.  

---

#### **Unresolved Cases**
- **Check B**: No attribute dependency confirmed.  
- **Check C/D**: Untested in this scenario (settlement_channel = direct).  
- **Check A/E/F**: Dependency on `onsite_service` or `data_access` inferred from one example; need more data to confirm.  

#### **Citations**
- **Trajectory R15, Steps 1–5**: Observations for A, B, E, F.  
- **Reward Logic**: First successful inspection of A, B, E, F earned 1, confirming their applicability under current attributes.  

This skill is provisional and requires validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observations in **trajectory R16**, the following rules are inferred for each check. These are provisional and require validation with additional data.

---

**A. Entity identity**  
- **Observation**: Reward = 1 (applies) when `supplier_name` matches `credential_name`.  
- **Inferred Rule**: Always required.  
- **Unresolved**: No other examples to confirm dependency on attributes.  

**B. Account ownership**  
- **Observation**: Reward = 1 (applies) when `applicant_entity_id` matches `account_owner_entity_id`.  
- **Inferred Rule**: Required when `supplier_tier` is **premium** (as in this case).  
- **Unresolved**: No evidence of dependency on other attributes (e.g., `settlement_region`).  

**C. Direct settlement documents**  
- **Observation**: Reward = 0 (inapplicable) despite valid material.  
- **Inferred Rule**: **Not required** when `settlement_channel` is **direct**.  
- **Unresolved**: Contradicts the check’s name (direct settlement documents), suggesting possible dependency on `settlement_region` (overseas in this case).  

**D. Platform payment authorization**  
- **Observation**: Reward = 0 (inapplicable) when `settlement_channel` is **direct**.  
- **Inferred Rule**: Required only when `settlement_channel` is **platform**.  
- **Confirmed**: Matches the check’s purpose (platform-specific authorization).  

**E. Data processing terms**  
- **Observation**: Reward = 1 (applies) when `data_access` is **personal**.  
- **Inferred Rule**: Required when `data_access` is **personal**.  
- **Confirmed**: Terms must include purpose limitation, access control, and deletion for personal data.  

**F. Onsite staff credentials**  
- **Observation**: Reward = 0 (inapplicable) when `onsite_service` is **false**.  
- **Inferred Rule**: Required only when `onsite_service` is **true**.  
- **Confirmed**: No onsite staff implies no need for credential verification.  

---

#### **Procedure for Applying Rules**
1. **Check Attributes**: For the current application, identify `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Apply Rules**:  
   - **A**: Always inspect.  
   - **B**: Inspect if `supplier_tier` is **premium**.  
   - **C**: Skip if `settlement_channel` is **direct**.  
   - **D**: Skip if `settlement_channel` is **direct**.  
   - **E**: Inspect if `data_access` is **personal**.  
   - **F**: Skip if `onsite_service` is **false**.  
3. **Submit Report**: Include findings and evidence IDs for all applicable checks. Use `approve` if all findings are consistent; otherwise, `request_changes`.  

---

#### **Unresolved Cases**
- **Check A and B**: Dependency on attributes (e.g., `supplier_tier`) is unconfirmed due to limited data.  
- **Check C**: Inapplicability when `settlement_channel` is **direct** conflicts with the check’s name. Further data is needed to confirm if `settlement_region` (overseas) modifies this rule.  

This skill is provisional and must be validated with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R17)**

1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R17, `data_access` was "anonymous", and the check passed (`finding: consistent`).  
   - **Unresolved**: No evidence rules out this condition; other attributes (e.g., `supplier_tier`) are not linked here.

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R17, `onsite_service` was true, and the check passed (`finding: consistent`).  
   - **Unresolved**: No evidence rules out this condition.

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **"direct"**.  
   - **Observation**: In R17, `settlement_channel` was "platform", and the check was **uninspected**.  
   - **Unresolved**: This is an untested possibility; the check was not required here.

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **"platform"**.  
   - **Observation**: In R17, `settlement_channel` was "platform", but the check was **uninspected**.  
   - **Unresolved**: This is an untested possibility; the check was not required here.

5. **Check A (Entity identity)**  
   - **Unresolved**: No conditions inferred. The check was applied in R17 (`reward: 1`), but no attributes (e.g., `supplier_tier`, `settlement_region`) are linked to its applicability.  
   - **Untested possibilities**: May depend on `supplier_tier` or `settlement_region` (e.g., "premium" or "overseas"), but no evidence rules this out.

6. **Check B (Account ownership)**  
   - **Unresolved**: No conditions inferred. The check was applied in R17 (`reward: 1`), but no attributes (e.g., `supplier_tier`, `data_access`) are linked to its applicability.  
   - **Untested possibilities**: May depend on `supplier_tier` or other attributes, but no evidence rules this out.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `inspect` for checks where conditions are met:  
     - **E** if `data_access` is "anonymous" or "personal".  
     - **F** if `onsite_service` is true.  
     - **C** if `settlement_channel` is "direct".  
     - **D** if `settlement_channel` is "platform" (untested, but proceed if no other evidence).  
   - For **A** and **B**, inspect if no other evidence rules them out (e.g., always required).  

2. **Submit report**:  
   - Include all applicable checks with their `finding` and `evidence_id`.  
   - Use `decision: approve` if all findings are "consistent"; otherwise, `request_changes`.  

3. **Handle unresolved conditions**:  
   - If multiple trajectories are available, refine rules based on attribute combinations.  
   - For untested checks (e.g., D in R17), inspect if the attribute condition is met (e.g., `settlement_channel: platform`).  

---

#### **Caveats**
- **Single-episode limitation**: R17 provides only one data point. Rules for A, B, D, and C are untested or unresolved.  
- **No attribute overlap**: A and B’s conditions are not linked to any attributes in R17.  
- **Preserve alternatives**: Uninspected checks (e.g., D) may require further validation.  

**Trajectory reference**: R17 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed Conditions)**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In trajectory `R18`, `onsite_service: true` triggered inspection of Check F, which returned `finding: consistent` and reward `1`.  
   - **Unresolved:** No evidence yet for cases where `onsite_service: false`.  

2. **Check A (Entity Identity)**  
   - **Observation:** Inspected in `R18` with reward `1`, but no direct link to public attributes (e.g., `supplier_name` matches `credential_name`).  
   - **Unresolved:** Cannot confirm dependency on attributes; may be always required or tied to other unobserved factors.  

3. **Check B (Account Ownership)**  
   - **Observation:** Inspected in `R18` with reward `1`, but no clear attribute dependency (e.g., `account_owner_entity_id` matched `applicant_entity_id`).  
   - **Unresolved:** No evidence ties this check to public attributes like `settlement_channel` or `supplier_tier`.  

4. **Checks C, D, E**  
   - **Unresolved:** No inspections or observations in `R18`. Cannot infer applicability rules.  

---

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service: true`.  
2. **Inspect Check A and B** if no attribute conflicts are evident (e.g., name mismatch or entity ID mismatch).  
3. **Skip Checks C, D, E** unless additional attributes (e.g., `data_access: personal`, `settlement_channel: direct`) are present.  
4. **Submit Report** with only applicable checks (e.g., `A`, `B`, `F` in `R18`).  

---

#### **Unresolved Cases**
- **Check A/B:** No attribute-based conditions confirmed; may require further data.  
- **Checks C/D/E:** No observations to infer rules.  
- **Edge Cases:** No evidence for `onsite_service: false` (Check F), `data_access: personal` (Check E), or `settlement_region: domestic` (Check C).  

**Cite:** Trajectory `R18` (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R19**
- **Check A (Entity identity):**  
  **Observation:** Applicable (reward = 1) in this case.  
  **Conditions:** No explicit dependency on attributes identified. May be **always required**, but insufficient evidence to confirm (only one example).  
  **Unresolved:** Requires more data to confirm if always required or tied to attributes like `onsite_service` (false here).  

- **Check B (Account ownership):**  
  **Observation:** Applicable (reward = 1) when `supplier_tier` is **premium**.  
  **Conditions:** Required if `supplier_tier` = **premium**.  
  **Evidence:** Trajectory R19 (step 4, reward = 1).  

- **Check C (Direct settlement documents):**  
  **Observation:** Applicable (reward = 1) when `settlement_channel` = **direct**.  
  **Conditions:** Required if `settlement_channel` = **direct**.  
  **Evidence:** Trajectory R19 (step 5, reward = 1).  

- **Check D (Platform payment authorization):**  
  **Observation:** Inapplicable (reward = 0) when `settlement_channel` = **direct**.  
  **Conditions:** Required if `settlement_channel` = **platform**.  
  **Evidence:** Trajectory R19 (step 2, reward = 0).  

- **Check E (Data processing terms):**  
  **Observation:** Applicable (reward = 1) when `data_access` = **personal**.  
  **Conditions:** Required if `data_access` = **personal**.  
  **Evidence:** Trajectory R19 (step 3, reward = 1).  

- **Check F (Onsite staff credentials):**  
  **Observation:** Inapplicable (reward = 0) when `onsite_service` = **false**.  
  **Conditions:** Required if `onsite_service` = **true**.  
  **Evidence:** Trajectory R19 (step 1, reward = 0).  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select checks** based on the above rules:  
   - **Always include Check A** (tentative rule, pending confirmation).  
   - Include **Check B** if `supplier_tier` = **premium**.  
   - Include **Check C** if `settlement_channel` = **direct**.  
   - Include **Check D** if `settlement_channel` = **platform**.  
   - Include **Check E** if `data_access` = **personal**.  
   - Include **Check F** if `onsite_service` = **true**.  

3. **Inspect selected checks** using the `inspect` tool, recording `finding` and `evidence_id`.  

4. **Submit report** with:  
   - All applicable checks (with `finding` and `evidence_id`).  
   - Decision:  
     - `approve` if all findings are **consistent**.  
     - `request_changes` if any finding is **defective** (e.g., `account_owner_mismatch`).  

---

#### **Unresolved Cases**
- **Check A:** Insufficient data to confirm if always required or tied to attributes.  
- **Check C:** Unclear if dependency is solely on `settlement_channel` or also `settlement_region`.  

#### **Citations**
- Trajectory R19:  
  - Check B (step 4, reward = 1).  
  - Check C (step 5, reward = 1).  
  - Check D (step 2, reward = 0).  
  - Check E (step 3, reward = 1).  
  - Check F (step 1, reward = 0).  

--- 

**Note:** This skill is provisional. Further data is needed to confirm rules for Check A and Check C.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R20**
- **Check A (Entity identity)**:  
  - **Observation**: Applied successfully (reward=1) in this case.  
  - **Attributes**: No direct link to public attributes (supplier_name is in the application, but credential_name is material-specific).  
  - **Unresolved**: Cannot confirm dependency on attributes; may be always required or tied to unobserved conditions (e.g., data_access ≠ "none").  

- **Check B (Account ownership)**:  
  - **Observation**: Applied successfully (reward=1) when `onsite_service=true`.  
  - **Attributes**: Likely triggered by `onsite_service=true` (supplier provides on-site services).  
  - **Unresolved**: No evidence for other conditions (e.g., `onsite_service=false`).  

- **Check F (Onsite staff credentials)**:  
  - **Observation**: Applied successfully (reward=1) when `onsite_service=true`.  
  - **Attributes**: Directly tied to `onsite_service=true` (requires verification of on-site staff).  
  - **Unresolved**: No evidence for `onsite_service=false`.  

#### **Untested Checks**  
- **Check C (Direct settlement documents)**:  
  - **Untested**: Not inspected in this case (settlement_channel="direct", settlement_region="overseas").  
  - **Possibility**: May depend on `settlement_channel="direct"` or `settlement_region="overseas"`.  

- **Check D (Platform payment authorization)**:  
  - **Untested**: Not inspected (settlement_channel="direct").  
  - **Possibility**: May be required when `settlement_channel="platform"`.  

- **Check E (Data processing terms)**:  
  - **Untested**: Not inspected (data_access="none").  
  - **Possibility**: May be required when `data_access="personal"` or `data_access="anonymous"`.  

#### **Procedure for Applying Rules**  
1. **Inspect checks A, B, F** if `onsite_service=true`.  
2. **Inspect checks C, D, E** based on:  
   - `settlement_channel` (C/D) and `data_access` (E).  
3. **Submit report** with findings for all applicable checks.  
4. **Decision**:  
   - `approve` if all applicable checks are "consistent".  
   - `request_changes` if any defective material is found (e.g., inconsistent findings).  

#### **Notes**  
- **No definitive rules** for checks A, B, or E due to limited data.  
- **Unresolved conditions**: Need additional trajectories to confirm dependencies (e.g., `onsite_service=false`, `data_access="personal"`).  
- **Evidence IDs**: Use returned `evidence_id` from `inspect` for reports (e.g., `V1`, `V2`, `V3` in R20).  

**Cited Trajectory**: R20 (steps 1–4).
</trajectory_skill>