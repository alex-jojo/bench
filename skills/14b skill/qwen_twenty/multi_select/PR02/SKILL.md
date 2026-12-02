<trajectory_skill id="R01">


### Provisional Skill for Supplier Review

#### **Applicability Rules Derived from Trajectory R01**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R01, `onsite_service: true` triggered inspection of Check F. The finding was "consistent" with evidence `V1`.  
   - **Unresolved**: No data on whether this rule holds for `onsite_service: false`.

2. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R01, `data_access: personal` triggered inspection of Check E. The finding was "consistent" with evidence `V3`.  
   - **Unresolved**: No data on whether this rule holds for `data_access: anonymous` or `none`.

3. **Check B (Account Ownership)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R01, `data_access: personal` triggered inspection of Check B. The finding was "consistent" with evidence `V2`.  
   - **Unresolved**: No data on whether this rule holds for `data_access: anonymous` or `none`.

4. **Check C (Direct Settlement Documents)**  
   - **No evidence of applicability** in R01.  
   - **Observation**: `settlement_channel: direct` was present, but Check C was not inspected.  
   - **Unresolved**: Could be required for `settlement_channel: direct` or `settlement_region: overseas` (untested).

5. **Check D (Platform Payment Authorization)**  
   - **No evidence of applicability** in R01.  
   - **Observation**: `settlement_channel: direct` was present, and Check D was not inspected.  
   - **Unresolved**: Likely required for `settlement_channel: platform` (untested).

6. **Check A (Entity Identity)**  
   - **No evidence of applicability** in R01.  
   - **Observation**: No inspection was performed.  
   - **Unresolved**: Could depend on `supplier_tier` or `data_access` (untested).

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `onsite_service: true` → inspect **Check F**.  
   - If `data_access: personal` → inspect **Checks B, E**.  
   - If `settlement_channel: platform` → inspect **Checks C, D**.  
   - If `data_access: anonymous` or `none` → **do not** inspect Checks B, E (untested).  

2. **Submit report**:  
   - Include only applicable checks (e.g., F, B, E in R01).  
   - Use findings and evidence IDs from inspections.  
   - Decide **approve** if all applicable checks are "consistent"; otherwise, **request_changes**.  

---

#### **Limitations and Open Questions**
- **Untested possibilities**:  
  - Whether Check B/E applies to `data_access: anonymous` or `none`.  
  - Whether Check C/D applies to `settlement_channel: direct` or `settlement_region: overseas`.  
  - Whether Check A depends on `supplier_tier` or `data_access`.  
- **No evidence** of interactions between attributes (e.g., `data_access: personal` + `supplier_tier: premium`).  

This skill is provisional and must be refined with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R02)**

1. **Check A (Entity identity)**  
   - **Applicable when**: `data_access` is **not** `personal` (i.e., `anonymous` or `none`).  
   - **Observation**: In R02, `data_access` was `anonymous`, and the check was applicable (reward `1`).  
   - **Unresolved**: No evidence for `data_access = personal` or `none` to confirm exclusion.

2. **Check B (Account ownership)**  
   - **Applicable when**: `settlement_channel` is `platform`.  
   - **Observation**: In R02, `settlement_channel` was `platform`, and the check was applicable (reward `1`).  
   - **Unresolved**: No evidence for `settlement_channel = direct` to confirm inapplicability.

3. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is `true`.  
   - **Observation**: In R02, `onsite_service` was `false`, and the check was inapplicable (reward `0`).  
   - **Unresolved**: No evidence for `onsite_service = true` to confirm applicability.

4. **Checks C, D, E**  
   - **Unresolved**: No observations in R02; rules cannot be inferred.

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attribute conditions**:  
   - For **Check A**, inspect only if `data_access` is not `personal`.  
   - For **Check B**, inspect only if `settlement_channel` is `platform`.  
   - For **Check F**, inspect only if `onsite_service` is `true`.  

2. **Submit report**:  
   - Include only checks with confirmed applicability (via above rules).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`. Otherwise, submit `approve`.

---

#### **Key Notes**
- **Unresolved cases**: Rules for checks C, D, E and edge cases (e.g., `data_access = personal`, `settlement_channel = direct`) are not covered by R02.  
- **No assumptions**: A single example cannot establish universal rules.  
- **Cite evidence**: R02 step 1 (Check A), step 3 (Check B), and step 2 (Check F) inform these provisional rules.  

--- 

**Example Application**:  
For an application with `settlement_channel = platform` and `onsite_service = false`, inspect **Check B** (applicable) and skip **Check F** (inapplicable).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

**Applicability Rules (Based on Trajectory R03):**

1. **Check A (Entity Identity):**  
   - **Observation:** Applied (reward 1) when the applicant's name matched the credential name (`"S1"`).  
   - **Unresolved Conditions:** No direct attribute correlation (e.g., `data_access` is `"none"` here). May always apply or depend on other unobserved factors.  
   - **Untested Possibility:** Could be required for all applications.  
   - **Evidence Rules Out:** Not inapplicable due to `data_access` being `"none"` (as it still applied here).

2. **Check B (Account Ownership):**  
   - **Observation:** Applied (reward 1) when the applicant's entity ID matched the account owner's (`"U1"`).  
   - **Unresolved Conditions:** No clear attribute dependency (e.g., `supplier_tier` is `"standard"`). May always apply or depend on other factors.  
   - **Untested Possibility:** Could be required for all applications.  
   - **Evidence Rules Out:** Not inapplicable due to `data_access` being `"none"` (as it still applied here).

3. **Check C (Direct Settlement Documents):**  
   - **Observation:** Did not apply (reward 0) when `settlement_channel` was `"direct"`.  
   - **Inferred Rule:** Likely required only when `settlement_channel` is `"platform"`.  
   - **Untested Possibility:** Could apply if `settlement_region` is `"overseas"` (not tested here).  
   - **Evidence Rules Out:** Inapplicable for `settlement_channel` = `"direct"`.

4. **Check D (Platform Payment Authorization):**  
   - **Observation:** Did not apply (reward 0) when `settlement_channel` was `"direct"`.  
   - **Inferred Rule:** Likely required only when `settlement_channel` is `"platform"`.  
   - **Untested Possibility:** Could apply if `settlement_region` is `"overseas"` (not tested here).  
   - **Evidence Rules Out:** Inapplicable for `settlement_channel` = `"direct"`.

5. **Check E (Data Processing Terms):**  
   - **Observation:** Did not apply (reward 0) when `data_access` was `"none"`.  
   - **Inferred Rule:** Likely required only when `data_access` is `"anonymous"` or `"personal"`.  
   - **Untested Possibility:** Could apply if `supplier_tier` is `"premium"` (not tested here).  
   - **Evidence Rules Out:** Inapplicable for `data_access` = `"none"`.

6. **Check F (Onsite Staff Credentials):**  
   - **Observation:** Did not apply (reward 0) when `onsite_service` was `false`.  
   - **Inferred Rule:** Likely required only when `onsite_service` is `true`.  
   - **Untested Possibility:** Could apply if `supplier_tier` is `"premium"` (not tested here).  
   - **Evidence Rules Out:** Inapplicable for `onsite_service` = `false`.

---

### Procedure for Applying Rules

1. **Identify Attributes:** Use the application's `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Check Applicability:**  
   - **Check A/B:** Always inspect (no clear attribute dependency in this example).  
   - **Check C/D:** Apply only if `settlement_channel` is `"platform"`.  
   - **Check E:** Apply only if `data_access` is `"anonymous"` or `"personal"`.  
   - **Check F:** Apply only if `onsite_service` is `true`.  
3. **Submit Report:** Include all applicable checks with their `finding` and `evidence_id`.  
   - **Decision:** Use `approve` if all findings are `"consistent"`; otherwise, `request_changes`.  

---

### Notes
- **Unresolved Cases:** Rules for checks A/B require further data to confirm if they are always required or depend on other attributes.  
- **Single Example Limitation:** No definitive "always" or "never" rules can be derived from this trajectory alone.  
- **Cite Evidence:** Trajectory R03 (steps 1–6) confirms the above inferences.  

This skill must be validated with additional trajectories to confirm or refine the rules.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Supplier Review Check Applicability Rules (Based on Trajectory R04)

#### **Applicability Rules for Each Check**
1. **Check A (Entity identity)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: Applied in this case (`supplier_tier: premium`).  
   - **Evidence**: Reward = 1 for first inspection.  

2. **Check B (Account ownership)**  
   - **Applies when**: `settlement_channel` is **platform** **and** `data_access` is **anonymous**.  
   - **Observation**: Applied in this case (`settlement_channel: platform`, `data_access: anonymous`).  
   - **Evidence**: Reward = 1 for first inspection.  

3. **Check C (Direct settlement documents)**  
   - **Unresolved**: No inspection or reward data in this trajectory.  
   - **Possibility**: May depend on `settlement_region` being **domestic** or `settlement_channel` being **direct**.  
   - **Note**: Requires further data to confirm.  

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: Applied in this case (`settlement_channel: platform`).  
   - **Evidence**: Reward = 1 for first inspection.  

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: **Did not apply** in this case (`data_access: anonymous`).  
   - **Evidence**: Reward = 0 for first inspection.  

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: Applied in this case (`onsite_service: true`).  
   - **Evidence**: Reward = 1 for first inspection.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Map checks to conditions**:  
   - Use the above rules to determine which checks are applicable.  
   - Example: If `onsite_service: true`, inspect **Check F**.  

3. **Inspect applicable checks** using `inspect(application_id, check_id)`.  
   - Record findings and evidence IDs.  

4. **Submit report** with:  
   - All applicable checks (with findings and evidence IDs).  
   - **Decision**: `approve` if all findings are consistent; `request_changes` if any finding is defective.  

---

#### **Unresolved Cases**
- **Check C**: No data in this trajectory. Cannot confirm conditions.  
- **Check A**: Only one example (`supplier_tier: premium`). Need more data to confirm if this is the sole condition.  
- **Check E**: Only one example (`data_access: anonymous`). Need more data to confirm if `personal` is the sole trigger.  

---

#### **Key Constraints**
- **No check is always/never required**; all depend on attribute combinations.  
- **Material validity** (e.g., defective credentials) does not affect applicability.  
- **Reward = 0** on first inspection **only confirms inapplicability** for that check.  

**Cite**: Trajectory R04, steps 1–5 (rewards and facts).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Observed from Trajectory R05)**

1. **Check A: Entity identity**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Observation**: In this case, `supplier_tier` was "premium", and the check was applicable (reward = 1). The check compared the applicant's name with the credential name.  
   - **Unresolved**: No other examples confirm if this rule holds for "standard" tiers or other attributes.

2. **Check B: Account ownership**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Observation**: The check was applicable (reward = 1) when `supplier_tier` was "premium". The finding was an account owner mismatch.  
   - **Unresolved**: No data on whether this check applies to "standard" tiers or other attributes.

3. **Check C: Direct settlement documents**  
   - **Does not apply when**: `settlement_channel == "direct"`  
   - **Observation**: The check had a reward = 0, and `settlement_channel` was "direct". The check was not performed in this case.  
   - **Unresolved**: No data on whether this check applies to `settlement_channel == "platform"` or other attributes.

4. **Checks D, E, F**  
   - **No evidence**: These checks were not inspected in this trajectory. Applicability rules remain unknown.

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on observed attributes**:  
   - If `supplier_tier == "premium"`, inspect **Check A** and **Check B**.  
   - If `settlement_channel == "platform"`, inspect **Check C** (unconfirmed, but inferred from reward = 0 when `settlement_channel == "direct"`).  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., A and B in this case).  
   - If any applicable check has a defective finding (e.g., B had `account_owner_mismatch`), submit `request_changes`.  

3. **Reserve calls**:  
   - Use 1 call for submission after inspecting all applicable checks.  

---

#### **Unresolved Cases**  
- **Check C**: No evidence confirms applicability for `settlement_channel == "platform"` or other attributes.  
- **Checks D, E, F**: No data to infer rules.  
- **Check A/B**: No data to confirm if rules apply to `supplier_tier == "standard"`.  

**Cite**: Trajectory R05, steps 1–4 (checks A, B, C).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Inferred from Trajectory R06)**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R06, `onsite_service: true` triggered Check F, which verified staff credentials (employer match and valid qualification).  
   - **Unresolved**: No evidence yet for cases where `onsite_service: false`. Could Check F still apply under other conditions? (Unconfirmed.)

2. **Check B (Account Ownership)**  
   - **Applies when**: Unclear. In R06, `data_access: anonymous` and `supplier_tier: premium` were present, but no direct link to Check B’s requirement.  
   - **Observation**: Check B was inspected and rewarded (1) despite no clear attribute trigger.  
   - **Unresolved**: No evidence yet for conditions where Check B is inapplicable. Could it be universally required? (Unconfirmed.)

3. **Check A (Entity Identity)**  
   - **Applies when**: Unclear. In R06, `settlement_region: domestic` and `supplier_tier: premium` were present, but no direct link to Check A’s requirement.  
   - **Observation**: Check A was inspected and rewarded (1), but no attributes explicitly tied to its applicability.  
   - **Unresolved**: No evidence yet for conditions where Check A is inapplicable. Could it be universally required? (Unconfirmed.)

4. **Checks C, D, E**  
   - **No evidence** in R06 for applicability. No attributes (e.g., `settlement_channel`, `data_access`, or `supplier_tier`) were tested for these checks.  
   - **Unresolved**: Their conditions remain unknown. Could they depend on combinations like `settlement_channel: platform` or `data_access: personal`? (Unconfirmed.)

---

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service: true` (confirmed in R06).  
2. **Inspect Checks A and B** if no other attributes rule them out (current evidence insufficient to exclude them).  
3. **Skip Checks C, D, E** unless attributes like `settlement_channel: platform`, `data_access: personal`, or `supplier_tier: standard` are present (untested in R06).  
4. **Submit Report**: Include all applicable checks (with findings and evidence IDs) and decide `request_changes` if any finding is defective (e.g., Check B’s `account_owner_mismatch` in R06).

---

#### **Key Notes**
- **Ruled Out**: No evidence suggests Check F is inapplicable when `onsite_service: true`.  
- **Untested Possibilities**:  
  - Check A/B may depend on attributes not observed (e.g., `settlement_region`, `supplier_tier`).  
  - Checks C/D/E may depend on `settlement_channel`, `data_access`, or `supplier_tier` combinations.  
- **Preserve Alternatives**: Rules inferred here are provisional. Additional trajectories are needed to confirm or refute dependencies.  

**Cited Trajectory**: R06 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R07)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied and rewarded (1) in this case.  
   - **Condition**: Likely applies when `data_access` is **personal** (as this application had `data_access: personal`).  
   - **Unconfirmed**: No other examples to confirm this rule. Could apply under other conditions (e.g., `supplier_tier: premium`).

2. **Check B (Account ownership)**  
   - **Observation**: Applied and rewarded (1) in this case.  
   - **Condition**: Likely applies when `settlement_region` is **domestic** (as this application had `settlement_region: domestic`).  
   - **Unconfirmed**: No other examples to confirm this rule. Could apply under other conditions (e.g., `supplier_tier: premium`).

3. **Check E (Data processing terms)**  
   - **Observation**: Applied and rewarded (1) in this case.  
   - **Condition**: Likely applies when `data_access` is **personal** (as this application had `data_access: personal`).  
   - **Unconfirmed**: No other examples to confirm this rule. Could apply under other conditions (e.g., `supplier_tier: premium`).

4. **Check F (Onsite staff credentials)**  
   - **Observation**: Did not apply (reward 0).  
   - **Condition**: Likely **inapplicable** when `onsite_service` is **false** (as this application had `onsite_service: false`).  
   - **Unconfirmed**: No evidence that it applies when `onsite_service` is **true**.

5. **Check C (Direct settlement documents)**  
   - **Observation**: Did not apply (reward 0).  
   - **Condition**: Likely **inapplicable** when `settlement_channel` is **direct** (as this application had `settlement_channel: direct`).  
   - **Unconfirmed**: No evidence that it applies when `settlement_channel` is **platform**.

6. **Check D (Platform payment authorization)**  
   - **Observation**: Did not apply (reward 0).  
   - **Condition**: Likely **inapplicable** when `settlement_channel` is **direct** (as this application had `settlement_channel: direct`).  
   - **Unconfirmed**: No evidence that it applies when `settlement_channel` is **platform**.

---

#### **Procedure for Applying Rules**

1. **Review Public Attributes**:  
   - For the current application, identify the values of `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.

2. **Determine Applicable Checks**:  
   - **Check A**: Apply if `data_access` is **personal**.  
   - **Check B**: Apply if `settlement_region` is **domestic**.  
   - **Check E**: Apply if `data_access` is **personal**.  
   - **Check F**: Skip if `onsite_service` is **false**.  
   - **Check C**: Skip if `settlement_channel` is **direct**.  
   - **Check D**: Skip if `settlement_channel` is **direct**.

3. **Submit Report**:  
   - Include only checks determined to apply (based on the above rules).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective** finding (e.g., `data_terms_missing` for Check E), submit `request_changes`. Otherwise, submit `approve`.

---

#### **Unresolved Cases**

- **Check A, B, E**: The observed conditions (e.g., `data_access: personal`, `settlement_region: domestic`) may not be the only triggers. No evidence rules out other combinations (e.g., `supplier_tier: premium` alone).  
- **Check F, C, D**: The observed conditions (e.g., `onsite_service: false`, `settlement_channel: direct`) may not be the only inapplicable triggers. No evidence confirms applicability under alternative conditions.  

**Cite**: Trajectory R07, steps 1–6 (rewards and findings). No further evidence provided.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed Conditions)**
From trajectory **R08**, the following rules are established:

1. **Check C (Direct settlement documents)** applies when **settlement_channel = "direct"**.  
   - **Observation**: In R08, `settlement_channel` was "direct", and the first inspection of **C** earned reward **1** (applies).  
   - **Evidence ID**: `V1` (certificate verified).  
   - **Untested Possibility**: Whether `settlement_channel = "platform"` also triggers **C** (not observed here).

2. **Check D (Platform payment authorization)** does **not** apply when **settlement_channel = "direct"**.  
   - **Observation**: In R08, `settlement_channel` was "direct", and the first inspection of **D** earned reward **0** (does not apply).  
   - **Evidence ID**: `V4` (authorization verified, but check was inapplicable).  
   - **Untested Possibility**: Whether `settlement_channel = "platform"` would trigger **D** (not observed here).

3. **Check B (Account ownership)** applies when **account_owner_entity_id = applicant_entity_id**.  
   - **Observation**: In R08, both IDs matched (`U1`), and **B** earned reward **1** (applies).  
   - **Evidence ID**: `V2` (entity IDs matched).  
   - **Untested Possibility**: Whether mismatched IDs would still require **B** (not observed here).

4. **Check A (Entity identity)** applies regardless of **supplier_name** or **credential_name** (no direct attribute link).  
   - **Observation**: **A** was inspected and earned reward **1** (applies), but the attributes do not include `credential_name`.  
   - **Evidence ID**: `V3` (name mismatch).  
   - **Unresolved**: No attribute explicitly governs **A**; may depend on other unobserved factors.

5. **Checks E and F** (Data processing terms, Onsite staff credentials) were **uninspected** in this trajectory.  
   - **Untested Possibility**: Their applicability depends on attributes like `data_access` (for **E**) or `onsite_service` (for **F**), but no evidence is provided here.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:
   - If `settlement_channel = "direct"`, inspect **C** (required) and skip **D** (not required).  
   - If `account_owner_entity_id = applicant_entity_id`, inspect **B** (required).  
   - If `onsite_service = true`, consider **F** (untested).  
   - If `data_access = "personal"`, consider **E** (untested).  

2. **Submit report**:
   - Include only checks with reward **1** (applies) or **0** (inapplicable but inspected).  
   - If any applicable check has a **defective finding** (e.g., **A** in R08), submit `request_changes`.  

3. **Reserve 1 call** for `submit_report` after all applicable checks are inspected.  

---

#### **Unresolved Cases**
- **Check A**: No attribute explicitly ties to its applicability.  
- **Check E**: No evidence for `data_access`-dependent rules.  
- **Check F**: No evidence for `onsite_service`-dependent rules.  

**Cite**: Trajectory **R08**, steps 1–5.  

--- 

This skill preserves alternative explanations and avoids overgeneralization from single examples.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Review

#### **Applicability Rules**  
Based on the trajectory **R09**, the following checks were performed and their **applicability conditions** are inferred from the observed attributes and first successful inspections:

---

#### **Check A: Entity identity**  
- **Observations**:  
  - Applied to this application (`reward = 1`).  
  - **No public attributes** (e.g., `supplier_tier`, `data_access`, etc.) are explicitly tied to this check in the evidence.  
- **Unresolved**:  
  - No clear dependency on public attributes. Could be **always required** or conditionally required (e.g., `supplier_tier = premium`).  
  - **Cannot confirm** due to insufficient data (only one example).  

---

#### **Check B: Account ownership**  
- **Observations**:  
  - Applied to this application (`reward = 1`).  
  - **No public attributes** are linked to this check in the evidence.  
- **Unresolved**:  
  - No dependency on public attributes identified.  
  - **Cannot confirm** applicability conditions.  

---

#### **Check C: Direct settlement documents**  
- **Observations**:  
  - **Not inspected** in this trajectory.  
  - The application has `settlement_channel = platform`.  
- **Inference**:  
  - Likely **not required** when `settlement_channel = platform`.  
  - **Required if** `settlement_channel = direct` (since this check is for direct payment documents).  

---

#### **Check D: Platform payment authorization**  
- **Observations**:  
  - Applied to this application (`reward = 1`).  
  - The application has `settlement_channel = platform`.  
- **Rule**:  
  - **Required if** `settlement_channel = platform`.  

---

#### **Check E: Data processing terms**  
- **Observations**:  
  - Applied to this application (`reward = 1`).  
  - The application has `data_access = personal`.  
- **Rule**:  
  - **Required if** `data_access = personal`.  

---

#### **Check F: Onsite staff credentials**  
- **Observations**:  
  - Applied to this application (`reward = 1`).  
  - The application has `onsite_service = true`.  
- **Rule**:  
  - **Required if** `onsite_service = true`.  

---

### **Procedure for Applying Rules**  
1. **Identify public attributes** of the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Apply rules**:  
   - **Check D**: If `settlement_channel = platform`, inspect.  
   - **Check E**: If `data_access = personal`, inspect.  
   - **Check F**: If `onsite_service = true`, inspect.  
   - **Check C**: Skip if `settlement_channel = platform`.  
   - **Check A/B**: Inspect (no rule confirmed; may be always required or tier-dependent).  
3. **Submit report**:  
   - Include only checks with confirmed applicability (D, E, F).  
   - For **Check B**, if `account_owner_mismatch` is found, request changes.  

---

### **Unresolved Cases**  
- **Check A/B**: No public attribute dependency confirmed.  
- **Check C**: Only inferred as not required in this case.  

---

### **Example Application**  
For an application with:  
- `settlement_channel = platform`  
- `data_access = personal`  
- `onsite_service = true`  

**Required checks**: D, E, F.  
**Optional checks**: A, B (no rule).  
**Decision**: `request_changes` if any check (e.g., B) has a defect.  

**Cite**: Trajectory R09, steps 1–6.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Based on Trajectory R10)
1. **Check A (Entity identity)**  
   - **Applies always** (reward = 1).  
   - **Observation**: Confirmed in R10 when `supplier_name` matched `credential_name`. No public attributes directly correlate to this check, but it was required regardless of the application's attributes.

2. **Check B (Account ownership)**  
   - **Applies always** (reward = 1).  
   - **Observation**: Confirmed in R10 when `applicant_entity_id` matched `account_owner_entity_id`. Like Check A, no public attributes were linked to its applicability in this case.

3. **Check D (Platform payment authorization)**  
   - **Applies only if `settlement_channel` is "platform"** (reward = 0 in R10, where `settlement_channel` was "direct").  
   - **Observation**: Not required in R10 due to "direct" settlement, but would apply if the channel were "platform".

4. **Check F (Onsite staff credentials)**  
   - **Applies only if `onsite_service` is true** (not applicable in R10, where `onsite_service` was false).  
   - **Observation**: No inspection was needed in R10 due to false `onsite_service`.

5. **Check C (Direct settlement documents)**  
   - **Likely applies if `settlement_channel` is "direct"** (not inspected in R10, but this is a hypothesis based on check name).  
   - **Unresolved**: No evidence in R10 to confirm or refute this rule.

6. **Check E (Data processing terms)**  
   - **Unclear dependency** (not inspected in R10).  
   - **Unresolved**: No evidence to determine conditions for applicability.

---

#### Procedure for Applying Rules
1. **Inspect all checks** that match the application's attributes:  
   - **Always inspect A and B** (no attribute conditions).  
   - **Inspect D** only if `settlement_channel` is "platform".  
   - **Inspect F** only if `onsite_service` is true.  
   - **Inspect C** if `settlement_channel` is "direct" (tentative rule).  
   - **Inspect E** if `data_access` is "personal" or "anonymous" (tentative rule, unconfirmed).

2. **Submit a report** containing:  
   - All checks with findings and evidence IDs from successful inspections.  
   - **Decision**: `approve` if all applicable checks are "consistent"; `request_changes` if any finding is "defective".

3. **Reserve one call** for `submit_report` to avoid budget exhaustion.

---

#### Unresolved Cases
- **Check C and E**: No evidence in R10 to confirm their applicability rules. Further data is needed to determine conditions (e.g., `settlement_channel` for C, `data_access` for E).  
- **Check B and A**: While they applied in R10, their universal applicability is provisional. More trajectories are required to confirm they are always required.  

**Cite**: Trajectory R10 (steps 1–4), reward annotations, and public attributes (`settlement_channel`, `onsite_service`).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

#### Applicability Rules Inferred from Trajectory R11

1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel` is **direct**  
   - **Observation:** In trajectory R11, `settlement_channel` was **platform**, and the first inspection of Check C received a **reward of 0**, indicating inapplicability. This aligns with the rule that Check C is only required for direct settlements.

2. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel` is **platform**  
   - **Observation:** In trajectory R11, `settlement_channel` was **platform**, and the first inspection of Check D received a **reward of 1**, confirming applicability. This supports the rule that Check D is required for platform settlements.

3. **Check B (Account ownership)**  
   - **Unresolved:** No clear dependency on the five public attributes is evident from this trajectory. The reward was **1**, but the check’s condition (matching entity IDs) is not tied to any of the listed attributes. Further data is needed to determine if this check is always required or depends on attributes like `supplier_tier`.

4. **Check E (Data processing terms)**  
   - **Unresolved:** Not inspected in this trajectory. If `data_access` is **personal**, this check might be required, but no evidence is available here.

5. **Check F (Onsite staff credentials)**  
   - **Unresolved:** Not inspected in this trajectory. If `onsite_service` is **true**, this check might be required, but no evidence is available here.

6. **Check A (Entity identity)**  
   - **Unresolved:** Not inspected in this trajectory. No dependency on attributes is evident.

---

#### Procedure for Applying Rules and Submitting Reports

1. **Inspect Checks Based on Attributes:**  
   - For **Check C**, inspect if `settlement_channel` is **direct**.  
   - For **Check D**, inspect if `settlement_channel` is **platform**.  
   - For other checks (A, B, E, F), defer to additional evidence or further trajectories to determine attribute dependencies.

2. **Submit Report:**  
   - Include only checks with confirmed applicability (e.g., Check C for direct settlements, Check D for platform settlements).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`. Otherwise, approve.

---

#### Notes on Unresolved Cases

- **Check B, E, F, A:** No evidence from this trajectory links them to the five public attributes. These checks may require further investigation or additional trajectories to determine their conditions.  
- **Single Example Limitation:** A single trajectory cannot establish "always" or "never" rules. For example, Check B’s reward of **1** in R11 does not confirm it is always required—it may depend on attributes not observed here.  

**Cited Trajectory:** R11 (Steps 1–4).
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R12)**  
**Check D (Platform payment authorization):**  
- **Applies when:** `settlement_channel == "platform"`  
- **Observation:** In R12, `settlement_channel` was `"platform"`, and the first inspection of **D** returned `reward=1`. This suggests the check is **required** when the settlement channel is platform.  
- **Evidence ID:** `V1` (from step 1).  

**Check B (Account ownership):**  
- **Applies when:** `data_access != "none"`  
- **Observation:** In R12, `data_access == "anonymous"`, and the first inspection of **B** returned `reward=1`. This implies the check is **required** when data access is not restricted to "none".  
- **Evidence ID:** `V2` (from step 2).  

**Check A (Entity identity):**  
- **Applies when:** Always required?  
- **Observation:** In R12, the check was inspected and returned `reward=1` despite a mismatch (`"S1" vs "S2"`). This suggests the check is **always required**, regardless of attributes.  
- **Evidence ID:** `V3` (from step 3).  

---

#### **Untested Possibilities**  
- **Checks C, E, F:** Not inspected in this trajectory. Their applicability is **unresolved**.  
- **Check B:** Could depend on other attributes (e.g., `supplier_tier` or `onsite_service`), but no evidence rules this out.  
- **Check A:** Could depend on `supplier_tier` or `settlement_region`, but no data confirms this.  

---

#### **Policy Constraints**  
- Each check depends on **at most two attributes**.  
- **No attribute** (e.g., `onsite_service`, `settlement_region`) was shown to trigger checks in this example.  
- **No "always" or "never" rules** are confirmed due to limited data.  

---

#### **Procedure for Future Applications**  
1. **Inspect Check D** if `settlement_channel == "platform"`.  
2. **Inspect Check B** if `data_access != "none"`.  
3. **Inspect Check A** unconditionally.  
4. **Ignore Checks C, E, F** unless attributes suggest their relevance (e.g., `settlement_region == "domestic"` for C).  
5. **Submit Report** with findings for applicable checks. Use `request_changes` if any finding is defective (e.g., A’s `subject_identity_mismatch`).  

---

#### **Caveats**  
- **R12 is a single example**; these rules are **provisional** and may require refinement with more data.  
- **Check B** and **Check A** may depend on other attributes not tested here.  
- **Check D** is strongly tied to `settlement_channel`, but further validation is needed.  

**Trajectory Reference:** R12 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Review Policy

#### **Applicability Rules Inferred from Trajectory R13**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R13, `settlement_channel` was "platform," and inspection returned reward=1.  
   - **Unresolved**: No evidence for other `settlement_channel` values (e.g., "direct").  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R13, `data_access` was "personal," and inspection returned reward=1.  
   - **Unresolved**: No evidence for `data_access`="anonymous" or "none."  

3. **Check A (Entity identity)**  
   - **Applies**: Always required (no attribute dependency observed).  
   - **Observation**: Inspected and rewarded=1 in R13, but no attributes were explicitly tied to its applicability.  
   - **Unresolved**: No counterexamples; cannot confirm "always required" without additional data.  

4. **Check B (Account ownership)**  
   - **Applies**: Always required (no attribute dependency observed).  
   - **Observation**: Inspected and rewarded=1 in R13, but no attributes were explicitly tied to its applicability.  
   - **Unresolved**: Cannot confirm "always required" without additional data.  

5. **Check C (Direct settlement documents)**  
   - **Untested**: Not inspected in R13.  
   - **Hypothesis**: Likely applies when `settlement_channel` is **direct** (contrary to R13's "platform").  
   - **Unresolved**: No evidence for this or other conditions.  

6. **Check F (Onsite staff credentials)**  
   - **Untested**: Not inspected in R13.  
   - **Hypothesis**: Likely applies when `onsite_service` is **true** (contrary to R13's "false").  
   - **Unresolved**: No evidence for this or other conditions.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `settlement_channel` is **platform**, inspect **Check D**.  
   - If `data_access` is **personal**, inspect **Check E**.  
   - Always inspect **Checks A and B** (tentatively).  
   - If `settlement_channel` is **direct**, inspect **Check C**.  
   - If `onsite_service` is **true**, inspect **Check F**.  

2. **Submit report**:  
   - Include only checks with reward=1 (or confirmed applicability).  
   - Use findings and evidence IDs from inspections.  
   - If any check has a **defective finding**, submit `request_changes`.  

---

#### **Unresolved Cases**
- **Checks A and B**: Cannot confirm "always required" without evidence of inapplicability.  
- **Checks C and F**: No observations to confirm or refute their conditions.  
- **Interactions between attributes**: No data to test combinations (e.g., `data_access` + `supplier_tier`).  

**Cite**: Trajectory R13, steps 1–5.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
From the trajectory **R14**, the following checks are determined to apply based on the **public attributes** and their **first successful inspection rewards**:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: Reward `1` in R14 (step 1).  
   - **Observation**: The check was valid and required due to the direct settlement channel.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: Reward `0` in R14 (step 4). The check was **not applicable** because `settlement_channel` was "direct" in this case.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Evidence**: Reward `1` in R14 (step 3). The check was valid and required due to personal data access.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true AND supplier_tier == "premium"`  
   - **Evidence**: Reward `0` in R14 (step 2). The check was **not applicable** because `supplier_tier` was "standard" (even though `onsite_service` was true).  
   - **Unresolved**: No other data points confirm this rule.

5. **Check A (Entity identity)**  
   - **Unresolved**: No clear attribute dependency. The reward was `1` in R14 (step 5), but no public attribute directly explains this (e.g., name matching is not a public attribute).

6. **Check B (Account ownership)**  
   - **Unresolved**: No clear attribute dependency. The reward was `1` in R14 (step 6), but no public attribute (e.g., entity ID matching) is explicitly tied to this check.

---

#### **Procedure for Applying Rules**
1. **Inspect all checks** based on the public attributes:
   - **Check C**: If `settlement_channel == "direct"`, inspect and include in the report.
   - **Check D**: If `settlement_channel == "platform"`, inspect and include in the report.
   - **Check E**: If `data_access == "personal"`, inspect and include in the report.
   - **Check F**: If `onsite_service == true AND supplier_tier == "premium"`, inspect and include in the report.
   - **Check A & B**: No attribute-based rule inferred; inspect but treat as unresolved unless further data is available.

2. **Submit the report** with:
   - All applicable checks (those with reward `1` or confirmed by attributes).
   - Findings and evidence IDs from the first valid inspection.
   - Decision:  
     - `approve` if all applicable checks are consistent.  
     - `request_changes` if any applicable check is defective.

---

#### **Unresolved Cases**
- **Check A & B**: No attribute-based rule inferred from the single trajectory. Additional data is needed to determine their conditions.
- **Check F**: The rule `onsite_service == true AND supplier_tier == "premium"` is speculative; further data is required to confirm.

---

#### **Example Application**
For the application in **R14**:
- **Applicable checks**: C, E (based on attributes), and possibly A, B (but unresolved).
- **Report**: Include checks C, E, A, and B (as done in the example), but note that A and B require further validation. Decision: `approve` (as in R14), assuming all findings were consistent.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Based on Trajectory R15)
1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
   - Observed in R15: `settlement_channel: direct` → Check C was inspected and marked consistent.  
   - **Evidence**: Trajectory R15, step 4.

2. **Check F (Onsite staff credentials)** applies when `onsite_service` is **true**.  
   - Observed in R15: `onsite_service: true` → Check F was inspected and marked consistent.  
   - **Evidence**: Trajectory R15, step 2.

3. **Check B (Account ownership)** and **Check A (Entity identity)** were inspected in R15 but their conditions remain unresolved.  
   - **Check B** had a reward of 1, but no attribute pattern is evident from this single case (supplier_tier: premium, data_access: anonymous).  
   - **Check A** was inspected but no attribute dependency is clear (e.g., supplier_name vs credential_name).  
   - **Unresolved**: Need more examples to determine if these checks depend on attributes like `supplier_tier` or `data_access`.

4. **Check D (Platform payment authorization)** and **Check E (Data processing terms)** were not inspected in R15.  
   - **Check D** may apply when `settlement_channel` is **platform** (opposite of R15's `direct`).  
   - **Check E** may depend on `data_access` (e.g., required for `personal` or `anonymous` access).  
   - **Unresolved**: No evidence to confirm conditions for these checks in this trajectory.

#### Procedure for Applying Rules
1. **Inspect checks based on attributes**:  
   - If `settlement_channel` is **direct**, inspect **Check C**.  
   - If `onsite_service` is **true**, inspect **Check F**.  
   - For other checks (A, B, D, E), defer to additional data or inspect if attributes suggest relevance (e.g., `data_access: personal` for Check E).  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., C and F in R15).  
   - Use findings and evidence IDs from inspections.  
   - If any applicable check has a **defective finding** (e.g., Check B's `account_owner_mismatch`), submit `request_changes`.  

#### Limitations
- **Single-example constraints**: Rules for Checks A, B, D, E are unresolved due to insufficient data.  
- **No always/never rules**: Avoid assuming universal applicability (e.g., Check A may depend on unobserved attributes).  

#### Cited Evidence
- **Trajectory R15**:  
  - Check C: step 4, reward 1.  
  - Check F: step 2, reward 1.  
  - Check B: step 1, reward 1 (but no attribute pattern).  
  - Check A: step 3, reward 1 (no attribute pattern).  

This skill preserves alternative explanations and avoids overgeneralization. Further data is needed to resolve unresolved checks.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory (R16), the following checks are determined to be required under specific conditions:

1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Observation:** In R16, `settlement_channel` was `"direct"`, and the check was required (reward = 1).  
   - **Evidence:** `{"certificate_number": "C1", "issuer_verified": true, "valid_on_application_date": true}`  

2. **Check E (Data processing terms)**  
   - **Applies when:** `data_access == "personal"`  
   - **Observation:** In R16, `data_access` was `"personal"`, and the check was required (reward = 1).  
   - **Evidence:** `{"terms_present": ["purpose_limitation", "access_control", "deletion"]}`  

3. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Observation:** Not tested in R16 (settlement_channel was `"direct"`).  
   - **Unresolved:** No evidence to confirm applicability for `"platform"`; further data required.  

4. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service == true`  
   - **Observation:** In R16, `onsite_service` was `false`, and the check was not required.  
   - **Unresolved:** No evidence to confirm applicability for `true`; further data required.  

5. **Check A (Entity identity)**  
   - **Observation:** Required in R16 (reward = 1).  
   - **Unresolved:** No public attribute explicitly linked to this check. The check compared `supplier_name` with `credential_name`, but this does not map to the five defined attributes.  

6. **Check B (Account ownership)**  
   - **Observation:** Required in R16 (reward = 1).  
   - **Unresolved:** No public attribute explicitly linked to this check. The check compared `applicant_entity_id` with `account_owner_entity_id`, but these are not part of the defined attributes.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes:**  
   - If `settlement_channel == "direct"`, inspect **Check C**.  
   - If `data_access == "personal"`, inspect **Check E**.  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
   - If `onsite_service == true`, inspect **Check F**.  

2. **Always inspect checks A and B** (no attribute-based rule yet):  
   - These checks were required in R16, but their conditions are unresolved. Further data is needed to determine if they depend on attributes or are always required.  

3. **Submit report:**  
   - Include all applicable checks (e.g., A, B, C, E in R16).  
   - If any finding is defective (e.g., inconsistent terms in E), set `decision = "request_changes"`.  
   - Otherwise, `decision = "approve"`.  

---

#### **Unresolved Cases**
- **Checks A and B:** No public attribute links to their applicability.  
- **Checks D and F:** Only one condition tested (e.g., `settlement_channel == "direct"` for D).  
- **No evidence** of checks being inapplicable (e.g., zero-reward inspections or rejected calls).  

---

#### **Citations**
- **R16, step 1:** Check E required (`data_access == "personal"`).  
- **R16, step 2:** Check B required (no attribute link).  
- **R16, step 3:** Check C required (`settlement_channel == "direct"`).  
- **R16, step 4:** Check A required (no attribute link).  

This skill is provisional and requires further data to resolve unresolved conditions (e.g., checks A, B, D, F).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules**
From **trajectory R17**, the following checks were applied and found applicable based on the observed attributes:

1. **Check D (Platform payment authorization)**  
   - **Condition**: `settlement_channel == "platform"`  
   - **Observation**: Applied in this case (`settlement_channel: "platform"`).  
   - **Evidence**: `inspect(D)` returned `reward: 1` with valid findings.  

2. **Check F (Onsite staff credentials)**  
   - **Condition**: `onsite_service == true`  
   - **Observation**: Applied here (`onsite_service: true`).  
   - **Evidence**: `inspect(F)` returned `reward: 1` with valid findings.  

---

#### **Unresolved Conditions**
The following checks were applied in this trajectory but their conditions remain unresolved due to limited data:

3. **Check A (Entity identity)**  
   - **Observed**: Applied in this case (`supplier_tier: "premium"`).  
   - **Uncertainty**: No clear attribute link (e.g., `supplier_tier` or others) is confirmed.  
   - **Possibility**: May be required for `supplier_tier == "premium"` or always required.  

4. **Check B (Account ownership)**  
   - **Observed**: Applied here (`data_access: "none"`).  
   - **Uncertainty**: No attribute (e.g., `data_access`, `supplier_tier`) is confirmed to trigger this check.  
   - **Possibility**: May be required regardless of attributes or tied to an unobserved condition.  

---

#### **Checks Not Applied in This Trajectory**
5. **Check C (Direct settlement documents)**  
   - **Unobserved**: Not applied here (`settlement_channel: "platform"`).  
   - **Hypothesis**: Likely required when `settlement_channel == "direct"`.  

6. **Check E (Data processing terms)**  
   - **Unobserved**: Not applied here (`data_access: "none"`).  
   - **Hypothesis**: Likely required when `data_access != "none"` (e.g., "anonymous" or "personal").  

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - **Always apply** checks D and F when their conditions (`settlement_channel == "platform"` or `onsite_service == true`) are met.  
   - **Test checks A and B** in new applications to determine their conditions (e.g., check if `supplier_tier` or `data_access` influences them).  

2. **Avoid applying checks C and E** unless their respective attributes (`settlement_channel == "direct"` or `data_access != "none"`) are present.  

3. **Submit report** with only applicable checks, findings, and evidence IDs. Use `approve` if all findings are consistent; `request_changes` if any defective findings are found.  

---

#### **Caveats**
- **Single-example limitations**: Rules for checks A, B, C, and E are not confirmed. Additional trajectories are needed to validate these conditions.  
- **No attribute-based rules for A/B**: Current data does not clarify their triggers.  
- **Reserve calls**: Ensure `submit_report` is called within the 12-call budget.  

**Cited Trajectory**: R17 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Established from Trajectory R18)**

1. **Check C: Direct settlement documents**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R18, `settlement_channel` was `"direct"`, and the check was applied (reward = 1).  
   - **Evidence**: The check was performed and found consistent with the material (`evidence_id: V2`).  
   - **Unresolved**: No data on whether this check is also required for `settlement_channel: platform`.

2. **Check A: Entity identity**  
   - **Applies when**: ??? (Unresolved).  
   - **Observation**: The check was applied in R18, but no attributes (e.g., `data_access`, `supplier_tier`) were explicitly tied to its applicability.  
   - **Unresolved**: No other trajectories or attributes are available to infer conditions. Could be always required, or depend on `data_access` (e.g., `personal` vs `anonymous`).

3. **Check B: Account ownership**  
   - **Applies when**: ??? (Unresolved).  
   - **Observation**: The check was applied in R18, but no attributes (e.g., `supplier_tier`, `onsite_service`) were linked to its applicability.  
   - **Unresolved**: No data to distinguish between always required, or conditional on `supplier_tier` (e.g., `premium` vs `standard`).

#### **Procedure for Applying Rules**
1. **Inspect Check C** if `settlement_channel` is `"direct"` (confirmed in R18).  
2. **Inspect Checks A and B** if other trajectories or attributes suggest conditions (currently unresolved).  
3. **Submit Report** with findings for all applicable checks.  
   - **Decision**: `approve` if all findings are `"consistent"`; `request_changes` if any finding is `"defective"`.  

#### **Unresolved Cases**
- **Check A and B**: No attributes or trajectories are available to determine their conditions.  
- **Check D, E, F**: Not inspected in R18; applicability unknown.  

#### **Citations**
- Trajectory R18:  
  - Check C applied when `settlement_channel: direct` (step 2, reward = 1).  
  - Checks A and B applied without attribute-based conditions (steps 3 and 1, rewards = 1).  

#### **Limitations**
- A single trajectory cannot confirm always/never rules.  
- Alternative explanations for A and B (e.g., always required) remain plausible.  

---  
**Note**: Use this skill as a starting point; additional trajectories are required to resolve unresolved conditions.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R19)

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R19, `settlement_channel` was **platform**, and the first inspection of C returned **reward 0** (inapplicable). This confirms that C is not required when `settlement_channel` is **platform**.  

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R19, `settlement_channel` was **platform**, and the first inspection of D returned **reward 1** (applicable). This confirms D is required when `settlement_channel` is **platform**.  

3. **Check A (Entity identity)**  
   - **Observation**: Inspected and returned **reward 1** (applicable) in R19.  
   - **Unresolved**: No attribute dependency is evident from this single example. Could be always required or tied to other attributes (e.g., `supplier_name` matching credential).  

4. **Check B (Account ownership)**  
   - **Observation**: Inspected and returned **reward 1** (applicable) in R19.  
   - **Unresolved**: No attribute dependency is evident. Could be always required or tied to attributes like `supplier_tier` (premium in R19).  

5. **Check E (Data processing terms)**  
   - **Observation**: Not inspected in R19.  
   - **Unresolved**: No evidence of applicability. May depend on `data_access` (e.g., required if `data_access` is **personal** or **anonymous**).  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not inspected in R19.  
   - **Unresolved**: No evidence of applicability. May depend on `onsite_service` (e.g., required if `onsite_service` is **true**).  

---

#### Procedure for Applying Rules  
1. **Determine `settlement_channel`**:  
   - If **direct**, inspect **C**.  
   - If **platform**, inspect **D**.  

2. **Inspect A and B**:  
   - Both were applicable in R19. No attribute dependency observed; inspect both unless further data rules out their applicability.  

3. **Inspect E and F conditionally**:  
   - **E**: Only if `data_access` is **personal** or **anonymous**.  
   - **F**: Only if `onsite_service` is **true**.  

4. **Submit Report**:  
   - Include all applicable checks (e.g., A, B, D in R19).  
   - Use **approve** if all findings are **consistent**; **request_changes** if any finding is **defective**.  

---

#### Notes  
- **Untested possibilities**: A/B applicability may depend on other attributes (e.g., `supplier_tier`).  
- **Evidence ruled out**: C is not required when `settlement_channel` is **platform** (R19, step 1).  
- **Single example limitations**: Cannot confirm always/never rules for A, B, E, or F.  

Cite: Trajectory R19 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R20**, the following rules for check applicability are inferred:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In **R20**, `settlement_channel` was "direct", and the inspection returned **reward 1** (applicable).  
   - **Evidence**: `observation.reward=1` for the first inspection of C in this episode.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In **R20**, `settlement_channel` was "direct", and the inspection returned **reward 0** (inapplicable).  
   - **Evidence**: `observation.reward=0` for the first inspection of D in this episode.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In **R20**, `data_access` was "personal", and the inspection returned **reward 1** (applicable).  
   - **Evidence**: `observation.reward=1` for the first inspection of E in this episode.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In **R20**, `onsite_service` was "true", and the inspection returned **reward 1** (applicable).  
   - **Evidence**: `observation.reward=1` for the first inspection of F in this episode.

---

#### **Unresolved Conditions**
- **Check A (Entity identity)**:  
  - **Observation**: In **R20**, the inspection returned **reward 1** (applicable), but no attributes directly correlate with its applicability.  
  - **Unresolved**: No clear dependency on attributes (e.g., `supplier_tier`, `data_access`). Further data is needed to determine conditions.

- **Check B (Account ownership)**:  
  - **Observation**: In **R20**, the inspection returned **reward 1** (applicable), but no attributes directly correlate with its applicability.  
  - **Unresolved**: No clear dependency on attributes (e.g., `supplier_tier`, `data_access`). Further data is needed to determine conditions.

---

#### **Procedure for Future Applications**
1. **Identify Public Attributes**:  
   For a new application, extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.

2. **Apply Rules**:  
   - **Check C**: If `settlement_channel` is **direct**, inspect.  
   - **Check D**: If `settlement_channel` is **platform**, inspect.  
   - **Check E**: If `data_access` is **personal**, inspect.  
   - **Check F**: If `onsite_service` is **true**, inspect.  
   - **Check A/B**: Perform inspections, but note that their applicability rules are unresolved. Include them in the report if inspected, but their inclusion may require further validation.

3. **Submit Report**:  
   - Include **only applicable checks** (based on observed attributes and resolved rules).  
   - Use findings and evidence IDs from inspections.  
   - If any finding is **defective** (e.g., `onsite_qualification_invalid`), submit `request_changes`. Otherwise, submit `approve`.

---

#### **Key Citations**
- **Check C**: Trajectory **R20**, step 3 (`reward=1`).  
- **Check D**: Trajectory **R20**, step 5 (`reward=0`).  
- **Check E**: Trajectory **R20**, step 4 (`reward=1`).  
- **Check F**: Trajectory **R20**, step 2 (`reward=1`).  

**Unresolved**: Check A and B lack attribute dependencies in the provided data.
</trajectory_skill>