<trajectory_skill id="R01">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Confirmed by Observations)**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In trajectory R01, `settlement_channel` was `"direct"` and the check was rewarded `1` (applies). The finding was `direct_settlement_material_invalid`, confirming the check was required and inspected.  
   - **Evidence**: `observation.reward == 1` for step 3 (check C).

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In trajectory R01, `data_access` was `"personal"` and the check was rewarded `1` (applies). The finding was `consistent`, confirming the check was required.  
   - **Evidence**: `observation.reward == 1` for step 6 (check E).

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In trajectory R01, `onsite_service` was `false` and the check was rewarded `0` (does not apply). The finding was `consistent`, but the reward indicates the check was not required.  
   - **Evidence**: `observation.reward == 0` for step 1 (check F).

---

#### **Unresolved Applicability (Need More Data)**
1. **Check A (Entity identity)**  
   - **Observation**: Rewarded `1` in trajectory R01 (applies), but no public attribute (e.g., `supplier_name`) was explicitly tied to the check. The check compared `applicant_name` and `credential_name`, which are not part of the public attributes.  
   - **Unresolved**: Whether this check is always required or depends on attributes like `supplier_tier` (which was `"premium"` in this case).  

2. **Check B (Account ownership)**  
   - **Observation**: Rewarded `1` in trajectory R01 (applies), but the check compared `applicant_entity_id` and `account_owner_entity_id`, which are not public attributes.  
   - **Unresolved**: Whether this check is always required or depends on attributes like `supplier_tier` or `settlement_region`.

3. **Check D (Platform payment authorization)**  
   - **Observation**: Rewarded `0` in trajectory R01 (does not apply), as `settlement_channel` was `"direct"`.  
   - **Confirmed**: The check likely applies only when `settlement_channel == "platform"`.  
   - **Evidence**: `observation.reward == 0` for step 5 (check D).

---

#### **Untested Possibilities**
- **Check A and B**: Could be always required or conditionally required based on attributes like `supplier_tier`. No evidence yet rules out these possibilities.  
- **Check D**: Confirmed to not apply for `settlement_channel == "direct"`, but untested for `settlement_channel == "platform"`.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:  
   - Run **Check C** if `settlement_channel == "direct"`.  
   - Run **Check E** if `data_access == "personal"`.  
   - Run **Check F** if `onsite_service == true`.  
   - Run **Check D** if `settlement_channel == "platform"`.  

2. **Handle unresolved checks (A, B)**:  
   - Inspect **Check A** and **Check B** for all applications, as their applicability is not yet tied to public attributes.  

3. **Submit report**:  
   - Include all checks with findings and evidence IDs from successful inspections.  
   - Use `request_changes` if any required check (e.g., C, E) has a defective finding (e.g., `direct_settlement_material_invalid`).  

---

#### **Key Citations**
- **Check C**: Trajectory R01, step 3 (`observation.reward == 1`).  
- **Check E**: Trajectory R01, step 6 (`observation.reward == 1`).  
- **Check F**: Trajectory R01, step 1 (`observation.reward == 0`).  
- **Check D**: Trajectory R01, step 5 (`observation.reward == 0`).  

**Note**: A single example cannot establish always/never rules for A or B. Further data is needed to resolve their conditions.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

**Observed Applicability Rules**  
Each check applies based on the following conditions, derived from the trajectory R02 (steps 1–7):

---

#### **Check A: Entity identity**  
- **Observation**: Applied in this case (reward 1).  
- **Established**: No public attribute directly determines applicability. The check was performed regardless of the supplier’s attributes.  
- **Unresolved**: Whether this check is always required or depends on attributes like `supplier_tier` or `data_access` remains untested.  

---

#### **Check B: Account ownership**  
- **Observation**: Applied in this case (reward 1).  
- **Established**: No public attribute directly determines applicability. The check was performed regardless of the supplier’s attributes.  
- **Unresolved**: Whether this check is always required or depends on attributes like `supplier_tier` or `data_access` remains untested.  

---

#### **Check C: Direct settlement documents**  
- **Observation**: Not applicable (reward 0).  
- **Established**: Applies **only when** `settlement_channel` is **"direct"**.  
- **Evidence**: In this case, `settlement_channel` was **"platform"**, so the check was not required.  

---

#### **Check D: Platform payment authorization**  
- **Observation**: Applied in this case (reward 1).  
- **Established**: Applies **only when** `settlement_channel` is **"platform"**.  
- **Evidence**: In this case, `settlement_channel` was **"platform"**, so the check was required.  

---

#### **Check E: Data processing terms**  
- **Observation**: Applied in this case (reward 1).  
- **Established**: Applies **when** `data_access` is **"anonymous"** or **"personal"**.  
- **Unresolved**: Whether it also applies when `data_access` is **"none"** is untested.  
- **Evidence**: In this case, `data_access` was **"anonymous"**, and the check was required.  

---

#### **Check F: Onsite staff credentials**  
- **Observation**: Not applicable (reward 0).  
- **Established**: Applies **only when** `onsite_service` is **true**.  
- **Evidence**: In this case, `onsite_service` was **false**, so the check was not required.  

---

### **Procedure for Applying the Rules**  
1. **Identify attributes** from the application:  
   - `settlement_channel`, `data_access`, `onsite_service`.  
2. **Apply checks conditionally**:  
   - **Check C**: If `settlement_channel` is **"direct"**, inspect.  
   - **Check D**: If `settlement_channel` is **"platform"**, inspect.  
   - **Check E**: If `data_access` is **"anonymous"** or **"personal"**, inspect.  
   - **Check F**: If `onsite_service` is **true**, inspect.  
   - **Check A** and **B**: Always inspect (no attribute dependency observed).  
3. **Submit report** with findings for all applicable checks.  
   - If any check has a **defective finding** (e.g., "account_owner_mismatch"), request changes.  
   - Otherwise, approve.  

---

### **Unresolved Cases**  
- **Check A** and **B**: No attribute dependency confirmed; may be always required or conditionally required.  
- **Check E**: Unclear if applicable when `data_access` is **"none"**.  

**Cite**: Trajectory R02 (steps 1–7) provides evidence for the above rules.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R03)**
1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Observation:** In R03, `settlement_channel` was "direct", and Check C was inspected with a "consistent" finding.  
   - **Evidence:** Trajectory R03, step 3 (`observation.reward == 1`).

2. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service == true`  
   - **Observation:** In R03, `onsite_service` was "false", and Check F was not inspected.  
   - **Evidence:** Trajectory R03, no inspection for F (unobserved).

3. **Check B (Account ownership)**  
   - **Applies when:** `settlement_channel == "direct"` (tentative)  
   - **Observation:** In R03, `settlement_channel` was "direct", and Check B was inspected with a "consistent" finding.  
   - **Unresolved:** No counterexamples; requires more data to confirm dependency on `settlement_channel`.

4. **Check A (Entity identity)**  
   - **Applies when:** Always (tentative)  
   - **Observation:** In R03, Check A was inspected with a "consistent" finding.  
   - **Unresolved:** No attributes explicitly tied to this check; requires more data.

5. **Check E (Data processing terms)**  
   - **Applies when:** `data_access != "none"` (tentative)  
   - **Observation:** In R03, `data_access` was "none", and Check E was not inspected.  
   - **Unresolved:** No direct evidence; inferred from absence of inspection.

6. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"` (tentative)  
   - **Observation:** Not inspected in R03 (no evidence).  
   - **Unresolved:** No data to confirm or refute.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes:**  
   - Use the five attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine which checks apply.  
   - Example: If `settlement_channel == "direct"`, inspect Check C and B. If `onsite_service == true`, inspect Check F.  

2. **Submit report with findings:**  
   - Include only applicable checks (based on above rules).  
   - Use `submit_report` with findings and evidence IDs from inspections.  
   - Decision: `approve` if all applicable checks are "consistent"; `request_changes` if any finding is defective.  

3. **Preserve alternatives:**  
   - Rules for Checks A, D, E are provisional; require further validation.  
   - Do not assume universal applicability from a single example.  

---

#### **Unresolved Cases**
- **Check A:** No attribute explicitly tied to its applicability.  
- **Check D:** No evidence of applicability in R03.  
- **Check E:** Inferred from absence of inspection when `data_access == "none"`; requires confirmation.  

**Cite:** Trajectory R03 (steps 1–4) for observed conditions.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R04)**

1. **Check A (Entity Identity)**  
   - **Observation**: Applied when `supplier_name` matches the credential's name (`"S1"`).  
   - **Rule Hypothesis**: Required when `supplier_name` is explicitly provided and matches the credential name.  
   - **Unresolved Conditions**: No evidence ties this to any of the five public attributes (e.g., `data_access`, `supplier_tier`). Further data needed to confirm dependency.  

2. **Check B (Account Ownership)**  
   - **Observation**: Applied when `applicant_entity_id` matches `account_owner_entity_id` (`"U1"`).  
   - **Rule Hypothesis**: Required regardless of public attributes (always required).  
   - **Unresolved Conditions**: No attribute linkage observed. Could be a universal check, but this single example cannot confirm.  

3. **Check D (Platform Payment Authorization)**  
   - **Observation**: Applied when `settlement_channel` is `"platform"`.  
   - **Rule Hypothesis**: Required if `settlement_channel` is `"platform"`.  
   - **Unresolved Conditions**: No other `settlement_channel` values tested. Could be conditional on `settlement_channel` and/or `supplier_tier`.  

4. **Checks C, E, F**  
   - **Status**: Uninspected in this trajectory.  
   - **Unresolved Conditions**: No evidence to infer applicability rules.  

---

#### **Procedure for Applying Rules**

1. **Inspect Checks Based on Attributes**:  
   - **Check D**: Call `inspect(P1, D)` if `settlement_channel` is `"platform"`.  
   - **Check A**: Call `inspect(P1, A)` if `supplier_name` is provided and matches credential data.  
   - **Check B**: Call `inspect(P1, B)` universally (tentative).  

2. **Submit Report**:  
   - Include findings from applicable checks (e.g., A, B, D in R04).  
   - Use `submit_report` with `decision: "approve"` if all findings are `"consistent"`; otherwise, `request_changes`.  

3. **Handle Uncertainty**:  
   - For untested checks (C, E, F), defer to further inspections if attributes suggest relevance (e.g., `data_access: "personal"` for E).  

---

#### **Key Notes**  
- **Evidence**: Trajectory R04 confirms Check D applies when `settlement_channel: "platform"` (step 2).  
- **Limitations**: Single-example rules (e.g., Check B) are unproven. Avoid assuming "always/never" rules without additional data.  
- **Budget**: Prioritize inspections for attributes observed in this case (e.g., `settlement_channel`, `supplier_name`).  

**Cite**: Trajectory R04 (steps 1–4) for observed conditions.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### Applicability Rules
**Check A (Entity identity):**  
- **Observation:** Applied in this case (reward 1).  
- **Conditions:** No attribute dependency observed. May be **always required** (but requires further data to confirm).  
- **Unresolved:** No evidence of inapplicability.  

**Check B (Account ownership):**  
- **Observation:** Applied (reward 1) with `data_access = personal` and `supplier_tier = premium`.  
- **Conditions:** Likely **required when `data_access = personal` AND `supplier_tier = premium`** (tentative).  
- **Unresolved:** No other examples to confirm dependency.  

**Check C (Direct settlement documents):**  
- **Observation:** Not applied in this case (`settlement_channel = platform`).  
- **Conditions:** **Required only when `settlement_channel = direct`**.  
- **Evidence:** Not applied here (`settlement_channel = platform`), aligns with rule.  

**Check D (Platform payment authorization):**  
- **Observation:** Applied (reward 1) with `settlement_channel = platform`.  
- **Conditions:** **Required when `settlement_channel = platform`**.  
- **Evidence:** Applied here, consistent with rule.  

**Check E (Data processing terms):**  
- **Observation:** Applied (reward 1) with `data_access = personal`.  
- **Conditions:** **Required when `data_access = personal`**.  
- **Evidence:** Applied here, consistent with rule.  

**Check F (Onsite staff credentials):**  
- **Observation:** Applied (reward 1) with `onsite_service = true`.  
- **Conditions:** **Required when `onsite_service = true`**.  
- **Evidence:** Applied here, consistent with rule.  

---

#### Procedure for Applying Rules
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on rules:  
   - **Always apply Check D** if `settlement_channel = platform`.  
   - **Always apply Check E** if `data_access = personal`.  
   - **Always apply Check F** if `onsite_service = true`.  
   - **Apply Check C** only if `settlement_channel = direct`.  
   - **Apply Check B** if `data_access = personal` AND `supplier_tier = premium` (tentative).  
   - **Apply Check A** (tentatively always required, but unresolved).  

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Compile findings** with `evidence_id` from observations.  
5. **Submit report** with `submit_report` using findings. If any check has a **defective finding** (e.g., `account_owner_mismatch`), set `decision = request_changes`.  

---

#### Notes
- **Unresolved Cases:**  
  - Check A and B require more data to confirm if they are always required or conditional.  
  - Check C is ruled out in this case due to `settlement_channel = platform`.  
- **No Contradictions:** All observed checks align with the inferred rules.  
- **Trajectory Reference:** Trajectory `R05` (steps 1–6) confirms the above conditions.  

Use this skill to guide future reviews, ensuring compliance with the inferred policy.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Review in PR01_multi_v1

#### **Applicability Rules (Observed Conditions)**
Based on the trajectory **R06**, the following checks are **required** under the observed conditions:

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In trajectory R06, `settlement_channel` was "platform", and inspection of D returned a reward of **1**. The evidence confirmed the authorization entity matched the applicant.  
   - **Unresolved**: Whether this rule applies if `settlement_channel` is "direct" (not tested in this trajectory).

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **anonymous** or **personal**.  
   - **Observation**: In trajectory R06, `data_access` was "anonymous", and inspection of E returned a reward of **1**. The evidence confirmed all required terms were present.  
   - **Unresolved**: Whether this rule applies if `data_access` is "none" (not tested in this trajectory).

3. **Check A (Entity identity)**  
   - **Applies when**: Always required (no attribute dependency observed).  
   - **Observation**: Inspection of A returned a reward of **1**, with a "consistent" finding. The check compared the supplier name with the credential name.  
   - **Unresolved**: No attributes were explicitly tied to this check in the policy, but further data is needed to confirm if it is universally required.

4. **Check B (Account ownership)**  
   - **Applies when**: Always required (no attribute dependency observed).  
   - **Observation**: Inspection of B returned a reward of **1**, with a finding of "account_owner_mismatch". The check compared the applicant's entity ID with the account owner's.  
   - **Unresolved**: No attributes were explicitly tied to this check in the policy, but further data is needed to confirm if it is universally required.

---

#### **Untested Checks (No Observations in R06)**
- **Check C (Direct settlement documents)**:  
  - **Unresolved**: No inspection was performed in R06. Likely depends on `settlement_region` or `settlement_channel`, but this remains unconfirmed.  
- **Check F (Onsite staff credentials)**:  
  - **Unresolved**: No inspection was performed in R06. Likely depends on `onsite_service` (which was "false" here), but this remains unconfirmed.

---

#### **Procedure for Applying Rules**
1. **Inspect checks D and E** based on the observed attributes (`settlement_channel` and `data_access`).  
2. **Always inspect checks A and B** (no attribute dependency observed).  
3. **For untested checks (C, F)**:  
   - If `settlement_channel` is "direct", inspect C.  
   - If `onsite_service` is "true", inspect F.  
4. **Submit a report** with all applicable checks, their findings, and evidence IDs. Use `request_changes` if any finding is defective (e.g., B’s "account_owner_mismatch" in R06).

---

#### **Key Notes**
- A single trajectory (R06) does not confirm universal rules. For example, Check A and B may be required in all cases, but this requires validation across other trajectories.  
- **Do not assume** that untested attributes (e.g., `data_access` = "none") rule out checks. Only the evidence from R06 confirms applicability for D and E.  
- **Preserve alternative explanations** for checks C and F until further data is available.  

**Cite**: Trajectory R06, steps 1–5 (evidence IDs V1–V4).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Review Policy

#### **Applicability Rules for Checks**
Based on observations in trajectory **R07** (application `P1` with attributes: `settlement_region=domestic`, `settlement_channel=platform`, `data_access=personal`, `onsite_service=false`, `supplier_tier=premium`), the following provisional rules are inferred:

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel = "platform"`  
   - **Observation**: Inspected successfully with finding `"consistent"` (evidence `V1`). The check was triggered by the `platform` settlement channel.  
   - **Supported by**: Trajectory R07, step 1.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access = "personal"` or `"anonymous"`  
   - **Observation**: Inspected successfully with finding `"consistent"` (evidence `V3`). The `personal` data access level likely triggered this check.  
   - **Supported by**: Trajectory R07, step 3.  

3. **Check B (Account ownership)**  
   - **Applies always** (no attribute condition identified).  
   - **Observation**: Inspected with finding `"account_owner_mismatch"` (evidence `V4`). The check was performed regardless of attributes.  
   - **Note**: No attribute condition is evident; further data is needed to confirm if this is always required.  
   - **Supported by**: Trajectory R07, step 4.  

4. **Check A (Entity identity)**  
   - **Applies always** (no attribute condition identified).  
   - **Observation**: Inspected successfully with finding `"consistent"` (evidence `V2`). The check was performed regardless of attributes.  
   - **Note**: No attribute condition is evident; further data is needed to confirm if this is always required.  
   - **Supported by**: Trajectory R07, step 2.  

5. **Check C (Direct settlement documents)**  
   - **Unresolved**: Not inspected in this trajectory. No evidence of applicability conditions.  
   - **Note**: Requires further inspection to determine if tied to `settlement_region = "domestic"` or other attributes.  

6. **Check F (Onsite staff credentials)**  
   - **Unresolved**: Not inspected in this trajectory. No evidence of applicability conditions.  
   - **Note**: May depend on `onsite_service = true`, but this was `false` in the current application.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - For `settlement_channel = "platform"`, inspect **Check D**.  
   - For `data_access = "personal"` or `"anonymous"`, inspect **Check E**.  
   - Always inspect **Check B** and **Check A** (based on current evidence).  

2. **Report findings**:  
   - Include only applicable checks (e.g., **D**, **E**, **B**, **A** in this case).  
   - Use findings and evidence IDs from inspections (e.g., `V1`, `V2`, etc.).  
   - If any finding is defective (e.g., **B**'s `account_owner_mismatch`), submit `request_changes`.  

3. **Handle unresolved checks**:  
   - **C** and **F** may be skipped unless attributes suggest applicability (e.g., `onsite_service = true` for **F**).  

---

#### **Unresolved Cases**
- **Check C** and **F** require further inspection to determine conditions (e.g., `settlement_region = "domestic"` for **C**, `onsite_service = true` for **F**).  
- **Check A** and **B** may be always required, but this cannot be confirmed with a single trajectory.  

**Cite**: Trajectory R07 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Review Policy

#### **Applicability Rules (Established from Trajectory R08)**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: Reward = 1 in R08 (settlement_channel = direct).  
   - **Evidence**: `settlement_channel` directly triggers this check.  

2. **Check D (Platform payment authorization)**  
   - **Does not apply when**: `settlement_channel` is **direct**.  
   - **Observation**: Reward = 0 in R08 (settlement_channel = direct).  
   - **Evidence**: This check is likely required only when `settlement_channel` is **platform** (untested in this case).  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: Reward = 1 in R08 (data_access = personal).  
   - **Evidence**: The presence of personal data access necessitates verification of terms.  

4. **Check B (Account ownership)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: Reward = 1 in R08 (data_access = personal).  
   - **Evidence**: Personal data access likely requires account ownership verification.  

5. **Check A (Entity identity)**  
   - **Applies when**: Supplier name matches credential name (independent of attributes).  
   - **Observation**: Reward = 1 in R08 (names matched).  
   - **Unresolved**: No attribute dependency confirmed; may be always required.  

6. **Check F (Onsite staff credentials)**  
   - **Unresolved**:  
     - **Tested condition**: `onsite_service` = true, `supplier_tier` = standard, `data_access` = personal.  
     - **Observation**: Reward = 0 (check was applied but deemed inapplicable).  
     - **Possibility 1**: May apply only when `onsite_service` = true **and** `supplier_tier` = premium (untested).  
     - **Possibility 2**: May not apply when `data_access` = personal (contradicts intuition; requires further data).  

---

#### **Procedure for Applying Rules**

1. **Identify Application Attributes**:  
   - Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  

2. **Select Applicable Checks**:  
   - **Always apply**: Check A (entity identity), Check C (direct settlement), Check E (personal data).  
   - **Conditional checks**:  
     - Check B (account ownership) if `data_access` = personal.  
     - Check D (platform authorization) if `settlement_channel` = platform.  
     - Check F (onsite staff) if `onsite_service` = true **and** `supplier_tier` = premium (unconfirmed).  

3. **Submit Report**:  
   - Include only checks with confirmed applicability (e.g., Check C, E, A in R08).  
   - Use findings and evidence IDs from inspections.  
   - **Decision**:  
     - `approve` if all applicable checks are "consistent".  
     - `request_changes` if any applicable check is "defective".  

---

#### **Unresolved Cases**  
- **Check F**: No clear attribute dependency; requires additional data to confirm conditions.  
- **Check A**: No attribute dependency inferred; may be always required or tied to `data_access` (unconfirmed).  

#### **Citations**  
- Trajectory R08, steps 1–6: Rewards and findings for checks A–F.  
- Policy constraints: Each check depends on ≤2 attributes (no ID or material quality dependencies).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### Applicability Rules Inferred from Trajectory R09
**Check D: Platform payment authorization**  
- **Applies when**: `settlement_channel == "platform"`  
- **Observation**: In R09, the application had `settlement_channel: platform`, and the first inspection of Check D was rewarded with 1, confirming applicability.  
- **Untested cases**: Whether this check applies when `settlement_channel == "direct"` (no evidence in this trajectory).

**Check B: Account ownership**  
- **Applies when**: Unresolved (no attributes directly tied to this check in this trajectory).  
- **Observation**: The check was inspected and rewarded with 1, but the attributes (`settlement_region`, `settlement_channel`, etc.) did not provide a clear condition.  
- **Untested cases**: Whether this check depends on `data_access` or `supplier_tier` (not determined here).

**Check F: Onsite staff credentials**  
- **Applies when**: `onsite_service == true`  
- **Observation**: The application had `onsite_service: true`, and the first inspection of Check F was rewarded with 1.  
- **Untested cases**: Whether this check applies when `onsite_service == false` (no evidence in this trajectory).

**Check A: Entity identity**  
- **Applies when**: Unresolved (no attributes directly tied to this check in this trajectory).  
- **Observation**: The check was inspected and rewarded with 1, but no attribute combination was explicitly linked.  
- **Untested cases**: Whether this check depends on `data_access` or `supplier_tier` (not determined here).

**Checks C and E**  
- **No evidence**: These checks were not inspected in this trajectory. Their applicability conditions remain untested.

---

#### Procedure for Applying Rules and Submitting Reports
1. **Identify attributes** from the application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Apply inferred rules**:  
   - **Check D**: If `settlement_channel == "platform"`, inspect it.  
   - **Check F**: If `onsite_service == true`, inspect it.  
   - **Checks A and B**: No attribute-based rule confirmed; inspect if required by policy (but unresolved in this data).  
   - **Checks C and E**: No evidence for conditions; inspect only if other rules or policy require it.  
3. **Collect findings and evidence IDs** from successful inspections.  
4. **Submit report**:  
   - Include only applicable checks (based on observed conditions).  
   - Use `approve` if all findings are consistent; use `request_changes` if any finding is defective.  

---

#### Notes on Limitations
- **Unresolved conditions**: Rules for Checks A, B, C, and E depend on attributes not confirmed by this trajectory.  
- **Single example caveat**: These rules are provisional and require validation across multiple applications.  
- **Evidence IDs**: Use the returned `evidence_id` from inspections (e.g., `V1` for Check D in R09).  

**Cited Trajectory**: R09 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R10)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Rule**: Likely always required, but no attributes explicitly trigger it.  
   - **Unresolved**: Cannot confirm dependency on attributes (e.g., `data_access`, `supplier_tier`).  

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward=1).  
   - **Rule**: Likely required when `onsite_service = true` (as in this case).  
   - **Unresolved**: Not confirmed if `supplier_tier` or other attributes also influence this.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Inapplicable (reward=0).  
   - **Rule**: Required **only when** `settlement_channel = direct`.  
   - **Evidence**: This case used `platform`, so the check was not required.  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (reward=1).  
   - **Rule**: Required **when** `settlement_channel = platform`.  
   - **Evidence**: This case used `platform`, so the check was required.  

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (reward=1).  
   - **Rule**: Required **when** `data_access ≠ none` (e.g., `anonymous` or `personal`).  
   - **Evidence**: This case used `anonymous`, so the check was required.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (reward=1).  
   - **Rule**: Required **when** `onsite_service = true`.  
   - **Evidence**: This case had `onsite_service = true`, so the check was required.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select checks** based on attributes:  
   - **Always apply**: Check A (tentative).  
   - **Apply if**:  
     - Check B: `onsite_service = true`  
     - Check C: `settlement_channel = direct`  
     - Check D: `settlement_channel = platform`  
     - Check E: `data_access ≠ none`  
     - Check F: `onsite_service = true`  

3. **Inspect selected checks** using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and evidence IDs.  
   - **Decision**: `approve` if all applicable checks are `consistent`.  
   - **Decision**: `request_changes` if any applicable check is `defective`.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed; requires more data.  
- **Check B**: Unclear if `supplier_tier` or other attributes influence applicability.  

#### **Citations**
- **Trajectory R10**:  
  - Check C: `settlement_channel = platform` → reward=0 (inapplicable).  
  - Check D: `settlement_channel = platform` → reward=1 (applied).  
  - Check E: `data_access = anonymous` → reward=1 (applied).  
  - Check F: `onsite_service = true` → reward=1 (applied).  

**Note**: These rules are provisional and derived from a single trajectory. Additional data is needed to confirm dependencies for Check A and Check B.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

#### Applicability Rules Derived from Trajectory R11

1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **"direct"**.  
   - **Observation**: In trajectory R11, `settlement_channel` was "direct", and the check was applicable (reward = 1).  
   - **Evidence**: The inspection for check C returned a "consistent" finding with valid document data.  
   - **Unresolved**: No other conditions (e.g., `settlement_region`) were tested for this check in this episode.

2. **Check A (Entity identity)** and **Check B (Account ownership)**:  
   - **Observation**: Both checks were applicable in this episode, but their applicability is **not tied to any tested public attributes** (e.g., `data_access` was "none", `supplier_tier` was "standard").  
   - **Unresolved**: No attribute conditions were observed to determine their applicability. These checks may be **always required**, but this cannot be confirmed from a single episode.

3. **Checks D, E, F**:  
   - **Unresolved**: No inspections or observations were recorded for these checks in this trajectory. Their applicability conditions remain unknown.

#### Procedure for Applying Rules and Submitting Reports

- **Step 1**: Inspect checks based on observed attribute conditions:  
  - Use **Check C** when `settlement_channel` is "direct".  
  - For other checks (A, B, D, E, F), **inspect all** if no attribute conditions are known.  

- **Step 2**: Collect findings and evidence IDs from successful inspections.  
  - Example: For Check C, use `evidence_id` "V2" (from trajectory R11).  

- **Step 3**: Submit a report with **only applicable checks** (those with reward = 1 or defective material).  
  - Decision:  
    - **Approve** if all applicable checks have "consistent" findings.  
    - **Request changes** if any applicable check has a "defective" finding.  

#### Notes on Unresolved Cases

- **Check A and B**: Require further data to determine if their applicability depends on attributes like `data_access`, `supplier_tier`, or others.  
- **Checks D, E, F**: Need additional trajectories to infer their conditions.  

#### Cited Evidence

- Trajectory R11, steps 1–3:  
  - Check C applied when `settlement_channel` was "direct" (reward = 1).  
  - Checks A and B were applicable without clear attribute links.  

This skill preserves alternative explanations and avoids overgeneralization from limited data.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**  
Based on the trajectory **R12** (application **P1**), the following checks were **applicable** and rewarded with `1` during their first successful inspection:  

1. **Check E (Data processing terms):**  
   - **Applicable when** `data_access` is **not** `none`.  
   - In this case, `data_access` was `anonymous`, and the check passed (`finding: consistent`).  
   - **Unresolved:** Does this rule apply if `data_access` is `personal`? No evidence here.  

2. **Check A (Entity identity):**  
   - **Applicable** regardless of public attributes (no attributes explicitly tied to this check).  
   - The check passed (`finding: consistent`) when the applicant’s name matched the credential.  
   - **Unresolved:** Is this check always required? No evidence of exceptions.  

3. **Check C (Direct settlement documents):**  
   - **Applicable when** `settlement_channel` is `direct`.  
   - In this case, `settlement_channel` was `direct`, and the check passed (`finding: consistent`).  
   - **Unresolved:** Does this apply if `settlement_channel` is `platform`? No evidence here.  

---

#### **Untested Checks**  
The following checks were **not inspected** in this trajectory and remain untested:  
- **B (Account ownership):** No evidence of applicability conditions.  
- **D (Platform payment authorization):** No evidence of applicability conditions.  
- **F (Onsite staff credentials):** No evidence of applicability conditions.  

---

#### **Policy Constraints**  
- Each check depends on **at most two attributes** (e.g., `settlement_channel` and `data_access`).  
- **No check** is tied to `supplier_name` or `material_handles` (e.g., `M1`, `M5`).  
- **Single example** cannot confirm "always" or "never" rules.  

---

#### **Procedure for Future Applications**  
1. **Inspect checks** based on observed conditions:  
   - **Check E** if `data_access` is `anonymous` or `personal`.  
   - **Check A** always.  
   - **Check C** if `settlement_channel` is `direct`.  
2. **Ignore untested checks** (B, D, F) unless new evidence emerges.  
3. **Submit report** with findings and evidence IDs for applicable checks.  
4. **Decision:**  
   - `approve` if all applicable checks are `consistent`.  
   - `request_changes` if any applicable check is `defective`.  

---

#### **Caveats**  
- **No evidence** for checks B, D, F.  
- **Ambiguity** in Check A’s dependency (always required?).  
- **Single trajectory** limits generalization; more data needed for certainty.  

---  
**Trajectory Reference:** R12 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Each check is evaluated based on **two public attributes** (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). The following rules are derived from **trajectory R13**:

---

#### **Check A: Entity Identity**
- **Applicable always** (independent of attributes).  
  - **Observation**: Inspected in R13 with reward `1` (applies). No attributes correlate with this check.  
  - **Evidence**: Step 5, reward `1`.

---

#### **Check B: Account Ownership**
- **Applicable always** (independent of attributes).  
  - **Observation**: Inspected in R13 with reward `1` (applies). No attributes correlate with this check.  
  - **Evidence**: Step 1, reward `1`.

---

#### **Check C: Direct Settlement Documents**
- **Applicable if `settlement_channel` is `direct`**.  
  - **Observation**: In R13, `settlement_channel` is `platform`, and check C was **not included** in the report (reward `0`).  
  - **Evidence**: Step 4, reward `0`.

---

#### **Check D: Platform Payment Authorization**
- **Applicable if `settlement_channel` is `platform`**.  
  - **Observation**: In R13, `settlement_channel` is `platform`, and check D was **included** in the report (reward `1`).  
  - **Evidence**: Step 6, reward `1`.

---

#### **Check E: Data Processing Terms**
- **Applicable if `data_access` is `anonymous` or `personal`** (i.e., not `none`).  
  - **Observation**: In R13, `data_access` is `anonymous`, and check E was **included** in the report (reward `1`).  
  - **Evidence**: Step 3, reward `1`.

---

#### **Check F: Onsite Staff Credentials**
- **Unresolved**:  
  - **Observation**: In R13, `onsite_service` is `false`, but check F was **included** in the report (reward `0`). This contradicts the expected rule (`onsite_service: true` → applicable).  
  - **Evidence**: Step 2, reward `0`.  
  - **Unresolved Case**: Whether `data_access` or other attributes influence this check is unclear. Requires further data.

---

### **Procedure for Future Applications**
1. **Inspect checks A and B always** (no attribute conditions).  
2. **Inspect check C if `settlement_channel` is `direct`**.  
3. **Inspect check D if `settlement_channel` is `platform`**.  
4. **Inspect check E if `data_access` is `anonymous` or `personal`**.  
5. **Inspect check F only if `onsite_service` is `true`** (but verify with additional data due to unresolved conflict in R13).  

### **Report Submission**
- Include **only checks with reward `1`** (applies) or **defective findings** (e.g., inconsistent data).  
- Use findings and evidence IDs from inspections.  
- **Decision**:  
  - `approve` if all applicable checks are consistent.  
  - `request_changes` if any defective finding is found in applicable checks.

---

### **Unresolved Cases**
- **Check F**: Requires further data to confirm whether `onsite_service` or other attributes determine applicability.  
- **Check C**: Confirmed rule (`settlement_channel: direct` → applies), but no counterexamples in the provided data.  

**Cite**: Trajectory R13, steps 1–7.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Review Checks

#### **Established Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In trajectory **R14**, `settlement_channel` was `"platform"` and the first inspection of **C** returned `reward=0`, indicating inapplicability. This aligns with the rule that **C** is required only when the settlement channel is direct.  
   - **Evidence**: Step 1 of R14 (`reward=0` for **C** on application `P1` with `settlement_channel="platform"`).

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R14, `settlement_channel` was `"platform"` and the first inspection of **D** returned `reward=1`, confirming applicability.  
   - **Evidence**: Step 3 of R14 (`reward=1` for **D** on application `P1` with `settlement_channel="platform"`).

---

#### **Unresolved Applicability**
3. **Check B (Account ownership)**  
   - **Observation**: In R14, **B** was applicable (`reward=1`) for an application with `supplier_tier="premium"` and `data_access="none"`.  
   - **Unresolved conditions**:  
     - **Possibility 1**: Always required (no attribute dependency).  
     - **Possibility 2**: Required when `supplier_tier="premium"` (tentative, based on this single example).  
     - **Possibility 3**: Required when `data_access != "none"` (contradicted here, as `data_access="none"`).  
   - **No evidence** rules out any of these. Further data is needed.

4. **Checks A, E, F**  
   - **No observations** in R14. Applicability conditions remain **untested**.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - For **C**: Only inspect if `settlement_channel == "direct"`.  
   - For **D**: Only inspect if `settlement_channel == "platform"`.  
   - For **B**: Tentatively inspect if `supplier_tier == "premium"` (but validate with additional data).  
   - For **A, E, F**: No rules established; inspect only if future evidence defines dependencies.

2. **Submit report**:  
   - Include findings for **C** and **D** based on `settlement_channel`.  
   - Include **B** if `supplier_tier == "premium"` (tentative).  
   - Exclude other checks unless new evidence defines their conditions.  
   - Decision: `approve` if all applicable checks are consistent; `request_changes` if any defective findings are observed.

---

#### **Limitations and Open Questions**  
- **Check B's dependency** is unresolved; requires more examples to confirm.  
- **Checks A, E, F** lack any observational basis in this trajectory.  
- **No evidence** for attribute dependencies involving `data_access`, `onsite_service`, or `supplier_tier` beyond tentative speculation.  

**Cite**: Trajectory **R14** (steps 1–3) for confirmed rules.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Review Checks

#### **Inferred Applicability Rules**
Based on the observed trajectory **R15** (application `P1` with attributes: `settlement_region=overseas`, `settlement_channel=platform`, `data_access=none`, `onsite_service=false`, `supplier_tier=standard`), the following provisional rules are derived for each check:

1. **Check A (Entity identity)**  
   - **Applicable**: Always required, regardless of attributes.  
   - **Observation**: Reward `1` in R15, even though `data_access=none`. No counterexamples in this data.

2. **Check B (Account ownership)**  
   - **Applicable**: When `settlement_region=overseas`.  
   - **Observation**: Reward `1` in R15 (overseas settlement). Unconfirmed for other regions.

3. **Check C (Direct settlement documents)**  
   - **Unobserved**: Not inspected in R15.  
   - **Hypothesis**: Likely applicable only when `settlement_channel=direct` (not platform).  
   - **Unresolved**: No evidence to confirm or refute.

4. **Check D (Platform payment authorization)**  
   - **Applicable**: When `settlement_channel=platform`.  
   - **Observation**: Reward `1` in R15 (platform channel). Consistent with this rule.

5. **Check E (Data processing terms)**  
   - **Applicable**: When `data_access ≠ none` (i.e., `anonymous` or `personal`).  
   - **Observation**: Reward `0` in R15 (`data_access=none`). This aligns with the rule.

6. **Check F (Onsite staff credentials)**  
   - **Unobserved**: Not inspected in R15.  
   - **Hypothesis**: Likely applicable only when `onsite_service=true`.  
   - **Unresolved**: No evidence to confirm or refute.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on inferred conditions**:
   - **Always inspect A** (entity identity).
   - **Inspect B** if `settlement_region=overseas`.
   - **Inspect D** if `settlement_channel=platform`.
   - **Inspect E** if `data_access ≠ none`.
   - **Inspect C** if `settlement_channel=direct`.
   - **Inspect F** if `onsite_service=true`.

2. **Submit report**:
   - Include only checks where applicability is confirmed (e.g., via reward `1` or inferred rules).
   - Use findings and evidence IDs from inspections.
   - **Decision**:
     - `approve` if all applicable checks are "consistent".
     - `request_changes` if any applicable check is "defective".

---

#### **Unresolved Cases**
- **Check C** and **Check F** lack observations to confirm rules.
- **Check A** may have exceptions not tested here (e.g., `data_access=none`).
- **Check B** requires additional data to confirm its dependency on `settlement_region`.

---

#### **Citations**
- **R15, step 1 (check D)**: Reward `1` for `settlement_channel=platform`.
- **R15, step 2 (check E)**: Reward `0` for `data_access=none`.
- **R15, step 3 (check B)**: Reward `1` for `settlement_region=overseas`.
- **R15, step 4 (check A)**: Reward `1` despite `data_access=none`.

> **Note**: These rules are provisional. A single trajectory cannot confirm universal conditions. Repeated testing is required to validate exceptions or refine rules.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R16)
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R16, `settlement_channel` was **platform**, and the first inspection of C returned **reward 0**, indicating inapplicability. This aligns with the rule that C is only required for direct settlements.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R16, `settlement_channel` was **platform**, and the first inspection of D returned **reward 1**, confirming applicability.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R16, `data_access` was **personal**, and the first inspection of E returned **reward 1**, confirming applicability.

4. **Check A (Entity identity)**  
   - **Observation**: In R16, the first inspection of A returned **reward 1**, but no clear attribute condition is evident. This may apply under **all cases** or depend on **data_access** and **onsite_service** (both true in R16). Further data is needed to resolve this.

5. **Check B (Account ownership)**  
   - **Observation**: In R16, the first inspection of B returned **reward 1**, but no clear attribute condition is evident. This may apply under **data_access = personal** (as in R16) or other conditions. Further data is needed.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: In R16, **no inspection** was performed for F. Since `onsite_service` was **true**, but F was not included in the report, its applicability is **unresolved**. It may depend on `onsite_service` and `supplier_tier` (e.g., **premium**), but this is speculative.

---

#### Procedure for Applying Rules
1. **Inspect checks based on attributes**:
   - **C**: Only if `settlement_channel` is **direct**.
   - **D**: Only if `settlement_channel` is **platform**.
   - **E**: Only if `data_access` is **personal**.
   - **A, B, F**: Require further data to resolve conditions (see unresolved cases below).

2. **Submit report**:
   - Include checks **C, D, E** if their attributes match.
   - Include **A, B, F** only if their conditions are resolved (e.g., via additional trajectories or rules).

---

#### Unresolved Cases
- **Check A**: No attribute rule confirmed. May apply universally or depend on `data_access` and `onsite_service`.
- **Check B**: No attribute rule confirmed. May apply when `data_access` is **personal**.
- **Check F**: Applicability unknown. May depend on `onsite_service` and `supplier_tier`.

---

#### Example from R16
- **Attributes**: `settlement_channel = platform`, `data_access = personal`, `onsite_service = true`.
- **Applicable checks**: A, B, D, E (C and F not applicable per observed rewards and conditions).
- **Report**: Include checks A, B, D, E with findings and evidence IDs (as in R16). Decision: **approve** (all findings were consistent).  

**Caveat**: The task_success in R16 was **false**, but this may relate to incomplete checks (e.g., F was untested). Future reviews must ensure all applicable checks are inspected.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
From the provided trajectory **R17**, the following observations establish conditions for check applicability:

1. **Check D (Platform payment authorization)**  
   - **Required when**: `settlement_channel == "platform"`  
   - **Evidence**: In R17, the application had `settlement_channel: platform`, and the check was inspected with a reward of `1`. No evidence contradicts this rule in this case.

2. **Check A (Entity identity)**  
   - **Observed as applicable** in R17, but **no attributes** (e.g., `data_access`, `supplier_tier`) were explicitly tied to its applicability.  
   - **Unresolved**: The rule for Check A is not determined from this single example. It may be always required or depend on unobserved attributes.

3. **Check B (Account ownership)**  
   - **Observed as applicable** in R17, but **no attributes** were explicitly tied to its applicability.  
   - **Unresolved**: Similar to Check A, the rule for Check B is not determined from this single example.

4. **Check F (Onsite staff credentials)**  
   - **Untested possibility**: The application had `onsite_service: true`, but the check was not inspected.  
   - **Hypothesis**: May be required when `onsite_service: true`, but this remains unconfirmed.

5. **Check C (Direct settlement documents)**  
   - **Ruled out**: The application had `settlement_channel: platform`, and the check was not inspected.  
   - **Hypothesis**: Likely inapplicable when `settlement_channel != "direct"`, but this is speculative based on the absence of inspection.

6. **Check E (Data processing terms)**  
   - **Ruled out**: The application had `data_access: none`, and the check was not inspected.  
   - **Hypothesis**: Likely inapplicable when `data_access == "none"`, but this is speculative.

---

#### **Procedure for Applying Rules**
1. **Inspect Check D** if `settlement_channel == "platform"` (as in R17).  
2. **Inspect Check A and B** if their applicability is confirmed by additional evidence (not determined here).  
3. **Inspect Check F** if `onsite_service == true` (even though untested in R17).  
4. **Skip Check C** if `settlement_channel != "direct"`.  
5. **Skip Check E** if `data_access == "none"`.  

---

#### **Unresolved Cases**
- **Check A and B**: No attributes were tied to their applicability in R17. Further data is needed to confirm their rules.  
- **Check F**: Untested in this case despite `onsite_service: true`.  
- **Check C and E**: Ruled out based on attributes, but this is speculative due to limited data.  

---

#### **Report Submission**
- Include **only applicable checks** (e.g., Check D in R17).  
- If any applicable check has a **defective finding**, submit `request_changes`.  
- Use the `evidence_id` from successful inspections (e.g., `V1` for Check D in R17).  

**Caveat**: A single example cannot establish universal rules. Always verify with additional data.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R18)**  
Each check applies based on the following conditions, inferred from the first successful inspection for the current application (P1). These rules are provisional and require further validation with additional data.

---

**Check A: Entity identity**  
- **Applies when**: `supplier_tier` is **premium** (observed in this case).  
- **Observation**: Applied in this instance (reward=1).  
- **Unresolved**: No other examples to confirm if this is a fixed condition or if other attributes (e.g., `data_access`) might also influence applicability.

---

**Check B: Account ownership**  
- **Applies when**: `data_access` is **personal** (observed in this case).  
- **Observation**: Applied in this instance (reward=1).  
- **Unresolved**: No evidence of other conditions (e.g., `settlement_region`) affecting applicability.

---

**Check C: Direct settlement documents**  
- **Applies when**: `settlement_channel` is **direct** (observed in this case).  
- **Observation**: Applied in this instance (reward=1).  
- **Unresolved**: No evidence of other conditions (e.g., `supplier_tier`) affecting applicability.

---

**Check D: Platform payment authorization**  
- **No inspection** in this trajectory.  
- **Unresolved**: Cannot determine applicability conditions. Requires further testing.

---

**Check E: Data processing terms**  
- **Applies when**: `data_access` is **personal** (observed in this case).  
- **Observation**: Applied in this instance (reward=1).  
- **Unresolved**: No evidence of other conditions (e.g., `onsite_service`) affecting applicability.

---

**Check F: Onsite staff credentials**  
- **Applies when**: `onsite_service` is **true** (observed in this case).  
- **Observation**: Applied in this instance (reward=1).  
- **Unresolved**: No evidence of other conditions (e.g., `settlement_region`) affecting applicability.

---

### **Procedure for Applying Rules**  
1. **Identify attributes** of the current application (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Select applicable checks** based on the above rules:  
   - **Always apply** checks for which the observed conditions match (e.g., if `data_access` is **personal**, apply **B** and **E**).  
   - **Skip checks** for which no conditions are met (e.g., **D** if `settlement_channel` is not **platform**).  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit a report** with all applicable checks, their findings, and evidence IDs. If any finding is **defective**, set the decision to **request_changes**.  

---

### **Limitations**  
- **Single-Example Constraints**: Rules are provisional and based on one trajectory (R18).  
- **Unresolved Cases**:  
  - **Check D** requires further testing.  
  - **Check A** and **Check B** may depend on additional attributes not tested here.  
- **No Always/Never Rules**: A single example cannot confirm universal conditions.  

---

### **Example Report Structure**  
For an application with:  
- `data_access`: **personal**  
- `settlement_channel`: **direct**  
- `onsite_service`: **true**  
- `supplier_tier`: **premium**  

**Applicable Checks**: A, B, C, E, F  
**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "...", "evidence_id": "..."},
    {"check_id": "B", "finding": "...", "evidence_id": "..."},
    {"check_id": "C", "finding": "...", "evidence_id": "..."},
    {"check_id": "E", "finding": "...", "evidence_id": "..."},
    {"check_id": "F", "finding": "...", "evidence_id": "..."}
  ],
  "decision": "request_changes"  // If any finding is defective
}
```  

**Note**: Replace `...` with actual findings and evidence IDs from inspections.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R19)**
- **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
  - Observed in R19: `settlement_channel: direct` → Check C was rewarded **1** (applicable).  
  - **Evidence ID**: `V3` (certificate valid, issuer verified, valid on application date).  

- **Check E (Data processing terms)** applies when `data_access` is **anonymous**.  
  - Observed in R19: `data_access: anonymous` → Check E was rewarded **1** (applicable).  
  - **Evidence ID**: `V4` (terms for purpose limitation, access control, and deletion present).  

- **Check F (Onsite staff credentials)** applies when `onsite_service` is **true**.  
  - Observed in R19: `onsite_service: true` → Check F was rewarded **1** (applicable).  
  - **Evidence ID**: `V1` (staff employer matches, but qualification invalid).  

- **Check A (Entity identity)** and **Check B (Account ownership)**:  
  - Applicability **not determined** from this trajectory.  
  - Both were rewarded **1** (applicable), but their conditions are **unresolved** (no attributes directly link to their applicability in this case).  

- **Check D (Platform payment authorization)**:  
  - **Untested** in this trajectory. No inspections or rewards recorded.  

---

#### **Observations and Unresolved Cases**
- **Established Conditions**:  
  - Checks C, E, and F are tied to attributes `settlement_channel`, `data_access`, and `onsite_service`, respectively.  
  - These checks are **required** when their respective attributes match the observed values.  

- **Unresolved Possibilities**:  
  - Check A and B may depend on attributes not tested here (e.g., `supplier_tier` or `settlement_region`), or they may be **always required**.  
  - Check D’s conditions remain unknown due to lack of inspection.  

- **Alternative Explanations**:  
  - A single example cannot confirm always/never rules. For instance, Check A might apply only when `supplier_tier: premium` (as in R19), but this is speculative.  
  - Check B’s applicability might depend on `settlement_region` (e.g., `domestic` in R19), but this is unproven.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** in the current application:  
   - `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`, `settlement_region`.  

2. **Trigger checks** based on observed conditions:  
   - **Check C** if `settlement_channel: direct`.  
   - **Check E** if `data_access: anonymous`.  
   - **Check F** if `onsite_service: true`.  

3. **Handle unresolved checks** (A, B, D):  
   - Inspect **Check A** and **B** regardless of attributes (tentative assumption).  
   - Inspect **Check D** if `settlement_channel: platform` (hypothetical, untested).  

4. **Submit report**:  
   - Include all applicable checks (with findings and evidence IDs).  
   - Use `request_changes` if any finding is defective (e.g., Check F’s `onsite_qualification_invalid`).  

---

#### **Citations**  
- **Trajectory R19**:  
  - Steps 1–5: Valid inspections for checks A, B, C, E, F with rewards **1**.  
  - Step 6: Report submitted with `request_changes` due to Check F’s invalid finding.  

- **Unresolved**:  
  - Check D’s conditions remain untested.  
  - Check A/B’s dependency on attributes is speculative.  

This skill is provisional and must be validated with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R20)**

1. **Check A (Entity identity):**  
   - **Observations:** Applied in R20 where `supplier_name` matched `credential_name`.  
   - **Rule:** Likely **always required** (no attributes explicitly tied), but **untested** in this case.  
   - **Unresolved:** No evidence of conditional applicability; further data needed to confirm if this is a universal requirement.

2. **Check B (Account ownership):**  
   - **Observations:** Applied in R20 where `applicant_entity_id` matched `account_owner_entity_id`.  
   - **Rule:** **Possibly required when `supplier_tier` is "premium"** (as in R20).  
   - **Unresolved:** No other attributes (e.g., `data_access`) are confirmed to influence this check; alternative conditions (e.g., `onsite_service`) remain untested.

3. **Check C (Direct settlement documents):**  
   - **Observations:** Applied in R20 where `settlement_channel` was "direct".  
   - **Rule:** **Required when `settlement_channel` is "direct"**.  
   - **Evidence:** Valid inspection (reward=1) confirmed applicability under this condition.  
   - **Unresolved:** No evidence for other conditions (e.g., "platform" channel).

4. **Check D (Platform payment authorization):**  
   - **Observations:** Not inspected in R20 (no call made).  
   - **Rule:** **Possibly required when `settlement_channel` is "platform"** (inverse of Check C).  
   - **Unresolved:** No evidence in this trajectory; remains untested.

5. **Check E (Data processing terms):**  
   - **Observations:** Applied in R20 where `data_access` was "personal".  
   - **Rule:** **Required when `data_access` is "personal"**.  
   - **Evidence:** Valid inspection (reward=1) confirmed applicability under this condition.  
   - **Unresolved:** No evidence for "anonymous" or "none" data access cases.

6. **Check F (Onsite staff credentials):**  
   - **Observations:** Not inspected in R20 (no call made).  
   - **Rule:** **Possibly required when `onsite_service` is true** (inverse of R20's `onsite_service`=false).  
   - **Unresolved:** No evidence in this trajectory; remains untested.

---

#### **Procedure for Applying Rules**

1. **Identify Attributes:**  
   For the current application, extract:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Select Applicable Checks:**  
   - **Check C:** If `settlement_channel` is "direct".  
   - **Check E:** If `data_access` is "personal".  
   - **Check B:** If `supplier_tier` is "premium" (provisional).  
   - **Check A:** Always inspect (provisional).  
   - **Check D/F:** Skip unless `settlement_channel` is "platform" or `onsite_service` is true (untested).

3. **Inspect and Submit:**  
   - Call `inspect` for each applicable check.  
   - Include findings and evidence IDs in the report.  
   - Submit with `submit_report` using `approve` if all findings are "consistent"; otherwise, `request_changes`.

---

#### **Notes**
- **R20** confirms Check C and E are required under their respective conditions.  
- **Check A and B** require further validation to determine if they are always or conditionally required.  
- **Check D and F** remain untested in this trajectory; their rules are inferred as inverses of C and E but lack confirmation.  
- **No attribute combinations** (e.g., `supplier_tier` + `data_access`) are resolved due to limited data.
</trajectory_skill>