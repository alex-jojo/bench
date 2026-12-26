<trajectory_skill id="R01">


### Provisional Skill for Supplier Application Review

**Applicability Rules (Based on Trajectory R01):**

1. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** In trajectory R01, the application had `settlement_channel: platform`, and check D was successfully inspected with a reward of 1. This establishes a direct link between `settlement_channel` and check D's applicability.  
   - **Untested Possibility:** Could check D also apply for `settlement_channel: direct`? (No evidence to confirm or rule out.)  

2. **Check B (Account ownership)**  
   - **Applies when:** Unknown (only one inspection in trajectory R01).  
   - **Observation:** Check B was inspected in R01, but no attributes directly correlate to its trigger (e.g., `supplier_tier: premium` or `data_access: none`). No evidence rules out other conditions.  
   - **Untested Possibility:** May depend on `supplier_tier` or `data_access` (speculative).  

3. **Check A (Entity identity)**  
   - **Applies when:** Always required?  
   - **Observation:** Check A was inspected in R01, but the attributes (`supplier_name: S1`) do not map to the policy’s requirement of relying on up to two of the five public attributes. No evidence rules out this possibility.  
   - **Untested Possibility:** May depend on `supplier_name` matching `credential_name` (not a public attribute).  

4. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R01, `onsite_service: false`, and check F was **not** inspected. This aligns with the rule that checks are skipped when conditions are not met.  
   - **Evidence Rules Out:** Check F is not required when `onsite_service: false`.  

5. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In R01, `settlement_channel: platform`, and check C was **not** inspected. This supports the hypothesis that check C is tied to `settlement_channel: direct`.  
   - **Untested Possibility:** Could check C apply for `settlement_region: overseas`? (No evidence.)  

6. **Check E (Data processing terms)**  
   - **Applies when:** `data_access` is **anonymous** or **personal**.  
   - **Observation:** In R01, `data_access: none`, and check E was **not** inspected. This supports the hypothesis that check E is skipped when `data_access: none`.  
   - **Untested Possibility:** May also apply for `data_access: anonymous` or `personal` (speculative).  

---

### Procedure for Applying Rules  
1. **Identify attributes** from the application (e.g., `settlement_channel`, `onsite_service`, `data_access`).  
2. **Trigger checks** based on the above rules:  
   - If `settlement_channel: platform`, inspect **D**.  
   - If `settlement_channel: direct`, inspect **C**.  
   - If `data_access: anonymous` or `personal`, inspect **E**.  
   - If `onsite_service: true`, inspect **F**.  
   - Check **A** and **B** are unresolved; inspect them if no other evidence rules them out.  
3. **Submit a report** with findings for all applicable checks. Use `request_changes` if any finding is defective.  

---

### Notes on Limitations  
- **Unresolved Conditions:** Rules for checks A and B are not confirmed due to limited data.  
- **Single Example Constraint:** No always/never rules can be definitively established from this trajectory alone.  
- **Evidence IDs:** Use the returned `evidence_id` from inspections (e.g., `V1` for check D in R01).  

**Cited Trajectory:** R01 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observations from Trajectory R02)**

1. **Check A (Entity identity)**  
   - **Observations**: Applied when `data_access` is **personal** (as in this case).  
   - **Unresolved**: No data on whether this applies when `data_access` is `none` or `anonymous`.  
   - **Rule**: Likely required when `data_access` is **personal**, but this is provisional (only one example).

2. **Check B (Account ownership)**  
   - **Observations**: Applied when `supplier_tier` is **premium** (as in this case).  
   - **Unresolved**: No data on whether this applies to `standard` tier.  
   - **Rule**: Likely required when `supplier_tier` is **premium**, but untested for other tiers.

3. **Check C (Direct settlement documents)**  
   - **Observations**: Applied when `settlement_channel` is **direct** (as in this case).  
   - **Rule**: Required when `settlement_channel` is **direct**.  
   - **Confirmed**: Supported by this example.

4. **Check D (Platform payment authorization)**  
   - **Observations**: Not applied (reward 0) when `settlement_channel` is **direct**.  
   - **Rule**: Likely required when `settlement_channel` is **platform** (untested in this case).  
   - **Unresolved**: No evidence for `platform` channel.

5. **Check E (Data processing terms)**  
   - **Observations**: Applied when `data_access` is **personal** (as in this case).  
   - **Rule**: Required when `data_access` is **personal**.  
   - **Confirmed**: Supported by this example.

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Not applied (reward 0) when `onsite_service` is **false**.  
   - **Rule**: Likely required when `onsite_service` is **true** (untested in this case).  
   - **Unresolved**: No evidence for `true` value.

---

### **Procedure for Applying Rules and Submitting Reports**

1. **Identify Attributes**: For the current application, note the values of:  
   - `settlement_region`  
   - `settlement_channel`  
   - `data_access`  
   - `onsite_service`  
   - `supplier_tier`  

2. **Determine Applicable Checks**:  
   - **Check A**: Apply if `data_access` is **personal**.  
   - **Check B**: Apply if `supplier_tier` is **premium**.  
   - **Check C**: Apply if `settlement_channel` is **direct**.  
   - **Check D**: Apply if `settlement_channel` is **platform**.  
   - **Check E**: Apply if `data_access` is **personal**.  
   - **Check F**: Apply if `onsite_service` is **true**.  

3. **Inspect and Report**:  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Include findings and evidence IDs in the report.  
   - Submit with `submit_report` only if all applicable checks are consistent (i.e., no defective findings).  

4. **Decision Logic**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any defective findings are present (e.g., missing terms, mismatched IDs).  

---

### **Unresolved Cases and Limitations**  
- **Check A/B**: Rules are provisional due to limited data (only one example).  
- **Check D/F**: No evidence for `platform` or `true` conditions.  
- **Check B**: Tier dependency untested for `standard`.  

**Cite**: Trajectory R02, steps 1–6 (evidence IDs V1–V6).  
**Note**: A single example cannot establish an always/never rule. Re-evaluate with additional data.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R03)
Each check is evaluated based on the **public attributes** of the application:  
- `settlement_region` (domestic/overseas)  
- `settlement_channel` (direct/platform)  
- `data_access` (none/anonymous/personal)  
- `onsite_service` (true/false)  
- `supplier_tier` (standard/premium)  

---

#### **Check A: Entity identity**  
- **Observation**: Applied in this case (reward = 1).  
- **Unresolved Condition**: No clear dependency on public attributes.  
- **Possibility**: May always apply or depend on `supplier_tier` (premium in this case).  
- **Untested**: Cannot confirm an "always" or "never" rule with limited data.  

---

#### **Check B: Account ownership**  
- **Observation**: Applied in this case (reward = 1).  
- **Dependency**: Likely triggered by `data_access = personal` (as in this case).  
- **Evidence**: Check B was required when `data_access` was personal.  

---

#### **Check C: Direct settlement documents**  
- **Observation**: Applied in this case (reward = 1).  
- **Dependency**: Required when `settlement_channel = direct` (as in this case).  
- **Evidence**: Direct settlement checks are mandatory for direct payment channels.  

---

#### **Check D: Platform payment authorization**  
- **Observation**: Not required (reward = 0).  
- **Dependency**: Likely required only when `settlement_channel = platform`.  
- **Evidence**: Not triggered in this case (`settlement_channel = direct`).  

---

#### **Check E: Data processing terms**  
- **Observation**: Applied in this case (reward = 1).  
- **Dependency**: Required when `data_access = personal` (as in this case).  
- **Evidence**: Data processing checks are mandatory for personal data access.  

---

#### **Check F: Onsite staff credentials**  
- **Observation**: Not required (reward = 0).  
- **Dependency**: Likely required only when `onsite_service = true`.  
- **Evidence**: Not triggered in this case (`onsite_service = false`).  

---

### Procedure for Applying the Rules  
1. **Inspect checks based on public attributes**:  
   - **Check C**: If `settlement_channel = direct`, inspect.  
   - **Check D**: If `settlement_channel = platform`, inspect.  
   - **Check B & E**: If `data_access = personal`, inspect.  
   - **Check F**: If `onsite_service = true`, inspect.  
   - **Check A**: Inspect (applicability unresolved; assume required unless evidence rules it out).  

2. **Submit Report**:  
   - Include all applicable checks (with findings and evidence IDs).  
   - Use `request_changes` if any finding is defective (e.g., `direct_settlement_material_invalid`).  

---

### Unresolved Cases  
- **Check A**: Applicability not determined by attributes; requires further data.  
- **Check B**: Confirmed for `data_access = personal`, but no other attribute dependencies tested.  

---

### Example Application (Trajectory R03)  
- **Checks Applied**: A, B, C, E (due to `data_access = personal` and `settlement_channel = direct`).  
- **Defect Found**: Check C failed (`valid_on_application_date = false`).  
- **Decision**: `request_changes` due to defective material.  

**Cited Trajectory**: R03 (steps 1–7).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules**
- **Check C (Direct settlement documents)** applies **if** `settlement_channel` is **direct**.  
  - **Evidence**: In trajectory **R04**, the application had `settlement_channel: direct`, and the first inspection of **C** received a **reward of 1**, confirming its applicability.  
  - **Observation**: The check was performed and found consistent, aligning with the rule that direct settlement requires document verification.

---

#### **Unresolved Applicability Conditions**
- **Check A (Entity identity)**:  
  - **Observation**: Applied in **R04** (reward 1), but no attributes explicitly link to its requirement.  
  - **Possibility**: May depend on `supplier_tier` or `onsite_service`, but **untested**.  
  - **Alternative**: Could be universally required, but this cannot be confirmed from one example.

- **Check B (Account ownership)**:  
  - **Observation**: Applied in **R04** (reward 1), but no attributes directly correlate.  
  - **Possibility**: May depend on `supplier_tier` or `onsite_service`, but **untested**.

- **Check E (Data processing terms)**:  
  - **Observation**: Not inspected in **R04**.  
  - **Possibility**: May depend on `data_access` (e.g., required if `data_access: personal`), but **untested**.

- **Check F (Onsite staff credentials)**:  
  - **Observation**: Not inspected in **R04**.  
  - **Possibility**: May depend on `onsite_service: true`, but **untested**.

---

#### **Policy Constraints**
- Each check applies based on **at most two** of the five attributes:  
  `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
- **No check** is universally required or prohibited; all depend on attribute combinations.

---

#### **Procedure for Future Applications**
1. **Inspect Check C** if `settlement_channel: direct` (established rule).  
2. **Inspect other checks** (A, B, D, E, F) only if their attributes align with unresolved conditions (e.g., `onsite_service: true` for F, `data_access: personal` for E).  
3. **Avoid assuming** universal applicability for any check.  
4. **Submit a report** with findings for all inspected checks, and decide:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any defective material is found (e.g., inconsistent findings).  

---

#### **Caveats**
- **R04** provides **only one example**; rules inferred here may not generalize.  
- **Unresolved checks** (A, B, D, E, F) require further data to confirm their conditions.  
- **Do not infer** always/never rules from single observations.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R05**
Based on the inspection outcomes and attributes of application `P1` (settlement_region: domestic, settlement_channel: platform, data_access: anonymous, onsite_service: true, supplier_tier: standard), the following rules are provisionally established:

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Evidence**: Observed in trajectory R05 (step 1), where `settlement_channel: platform` triggered a valid inspection with reward=1.  
   - **Unresolved**: No evidence yet for `settlement_channel: direct` (check C not inspected here).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: Observed in trajectory R05 (step 4), where `onsite_service: true` triggered a valid inspection with reward=1.  
   - **Unresolved**: No evidence for `onsite_service: false` (unknown if check is skipped in that case).

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Evidence**: Not inspected in R05 (settlement_channel: platform), but this trajectory does not rule out the condition.  
   - **Unresolved**: No direct evidence for `settlement_channel: direct` (requires additional data).

4. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: Not inspected in R05 (data_access: anonymous), but this trajectory does not rule out the condition.  
   - **Unresolved**: No direct evidence for `data_access: personal` (requires additional data).

5. **Check A (Entity identity)**  
   - **Unresolved**: No attribute dependency identified. Inspected in R05 (reward=1), but no attributes directly tied to its applicability.  
   - **Possibility**: May always apply or depend on attributes not observed (e.g., credential validity).  

6. **Check B (Account ownership)**  
   - **Unresolved**: No attribute dependency identified. Inspected in R05 (reward=1), but no attributes directly tied to its applicability.  
   - **Possibility**: May always apply or depend on attributes not observed (e.g., entity ID matching).

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `settlement_channel: platform`, inspect **D**.  
   - If `onsite_service: true`, inspect **F**.  
   - If `settlement_channel: direct`, inspect **C**.  
   - If `data_access: personal`, inspect **E**.  

2. **Always inspect A and B** unless evidence rules them out (unconfirmed).  

3. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` if all findings are consistent; `request_changes` if any defective material is found.  

---

#### **Unresolved Cases**
- **Check A and B**: No attribute dependency confirmed. Requires additional trajectories to determine if they are always required or conditional.  
- **Check C and E**: No evidence for `settlement_channel: direct` or `data_access: personal` in this trajectory.  

**Cite**: Trajectory R05 (steps 1–5) for observed conditions and rewards.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on R06 Trajectory)**

1. **Check D (Platform Payment Authorization)**  
   - **Observation**: Applied in R06 where `settlement_channel == "platform"`.  
   - **Rule**: Likely **required when `settlement_channel` is "platform"**.  
   - **Evidence**: Reward = 1 on first inspection (step 4), with `authorized_entity_id` and `signature_verified` validated.  
   - **Untested**: Whether this applies if `settlement_channel` is "direct".  
   - **Ruled Out**: Not required for `settlement_channel == "direct"` (no evidence here).

2. **Check E (Data Processing Terms)**  
   - **Observation**: Applied in R06 where `data_access == "personal"`.  
   - **Rule**: Likely **required when `data_access` is "personal"**.  
   - **Evidence**: Reward = 1 on first inspection (step 2), with all three terms (`purpose_limitation`, `access_control`, `deletion`) present.  
   - **Untested**: Whether this applies for `data_access == "anonymous"` or `"none"`.  
   - **Ruled Out**: Not required for `data_access == "none"` (no evidence here).

3. **Check A (Entity Identity)**  
   - **Observation**: Applied in R06 (reward = 1), but no attributes directly tied to its applicability.  
   - **Rule**: **Possibly always required** (no attribute conditions observed).  
   - **Untested**: Whether it applies when `data_access == "none"` or `onsite_service == false`.  
   - **Note**: Cannot confirm "always" due to limited data.

4. **Check B (Account Ownership)**  
   - **Observation**: Applied in R06 (reward = 1), but no attributes directly tied to its applicability.  
   - **Rule**: **Possibly always required** (no attribute conditions observed).  
   - **Untested**: Whether it applies when `supplier_tier == "premium"` or `onsite_service == false`.  
   - **Note**: Cannot confirm "always" due to limited data.

5. **Checks C and F**  
   - **Observation**: Not inspected in R06.  
   - **Rule**: **Unknown**.  
   - **Untested**: All conditions.  
   - **Note**: Requires further data to infer rules.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:
   - If `settlement_channel == "platform"`, inspect **Check D**.
   - If `data_access == "personal"`, inspect **Check E**.
   - Always inspect **Checks A and B** (tentatively).
2. **Submit report**:
   - Include only checks with reward = 1 or 0 (no unobserved checks).
   - If any finding is defective, use `decision: request_changes`.

---

#### **Limitations**
- **Single-Example Constraints**: Rules for A, B, C, F are unconfirmed and require more data.
- **No Evidence for Contradictions**: Cannot rule out attribute combinations not tested (e.g., `settlement_channel == "direct"` for Check D).

**Cite**: Trajectory R06 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
From the observed trajectory (R07), the following conditions are inferred for each check:

1. **Check A (Entity identity)**  
   - **Observation**: Applied and rewarded (1) in this case.  
   - **Unresolved**: No explicit dependency on attributes (e.g., `supplier_tier`, `onsite_service`). May be **always required** or conditionally required (e.g., `supplier_tier == premium`).  
   - **Evidence**: Applied for application `P1` with `supplier_tier == premium` (Trajectory R07, Step 2).

2. **Check B (Account ownership)**  
   - **Observation**: Applied and rewarded (1) in this case.  
   - **Unresolved**: No attribute dependency identified. May be **always required** or tied to `onsite_service == true`.  
   - **Evidence**: Applied for application `P1` with `onsite_service == true` (Trajectory R07, Step 4).

3. **Check C (Direct settlement documents)**  
   - **Condition**: Required if `settlement_channel == direct`.  
   - **Observation**: Applied and rewarded (1) for `settlement_channel == direct` (Trajectory R07, Step 3).  
   - **Evidence**: Valid document confirmed for `settlement_channel == direct`.

4. **Check D (Platform payment authorization)**  
   - **Condition**: Required if `settlement_channel == platform`.  
   - **Observation**: Not applied in this case (`settlement_channel == direct`).  
   - **Unresolved**: No evidence of applicability here. May be **never required** for `settlement_channel == direct`.

5. **Check E (Data processing terms)**  
   - **Condition**: Likely required if `data_access == personal`.  
   - **Observation**: Not applied in this case (`data_access == anonymous`).  
   - **Unresolved**: No evidence of applicability here. Cannot confirm dependency.

6. **Check F (Onsite staff credentials)**  
   - **Condition**: Required if `onsite_service == true`.  
   - **Observation**: Applied and rewarded (1) for `onsite_service == true` (Trajectory R07, Step 1).  
   - **Evidence**: Validity check triggered due to `onsite_service == true`.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application (e.g., `settlement_channel`, `onsite_service`, `data_access`).  
2. **Select checks** based on inferred conditions:  
   - Always apply **Check C** if `settlement_channel == direct`.  
   - Always apply **Check F** if `onsite_service == true`.  
   - For **Checks A and B**, apply unconditionally (tentative; unresolved).  
   - Skip **Check D** if `settlement_channel != platform`.  
   - Skip **Check E** if `data_access != personal`.  
3. **Inspect** selected checks using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and evidence IDs. Use `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid`).  

---

#### **Unresolved Cases**
- **Checks A and B**: No attribute dependency confirmed; may be always required or tied to other factors.  
- **Check E**: No evidence for `data_access == personal`; cannot confirm applicability.  
- **Check D**: No evidence for `settlement_channel == platform`; cannot confirm applicability.  

**Note**: This skill is provisional and requires further data to confirm rules for Checks A, B, D, and E.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Application Review

#### Applicability Rules Observed
From the single successful inspection in **trajectory R08** (application P1), the following patterns emerge:

1. **Check C (Direct settlement documents)** applies when **settlement_channel is "direct"**.  
   - Observed in R08: `settlement_channel: "direct"` → Check C was inspected and found consistent.  
   - **Untested possibility**: If `settlement_channel` were "platform", Check C would be inapplicable.  

2. **Check E (Data processing terms)** applies when **data_access is "personal"**.  
   - Observed in R08: `data_access: "personal"` → Check E was inspected and found consistent.  
   - **Untested possibility**: If `data_access` were "none" or "anonymous", Check E might be inapplicable.  

3. **Checks A (Entity identity) and B (Account ownership)** were applied in R08, but their conditions are **unresolved**.  
   - No explicit attribute dependencies are observed in this example.  
   - **Untested possibility**: These checks may be required for all applications or depend on other attributes (e.g., `supplier_tier`).  

4. **Checks D (Platform payment authorization) and F (Onsite staff credentials)** were **not inspected** in R08.  
   - **Check D** is likely inapplicable when `settlement_channel` is "direct" (as in R08).  
   - **Check F** is likely inapplicable when `onsite_service` is false (as in R08).  

---

#### Procedure for Applying Rules
1. **Inspect checks based on observed attributes**:  
   - If `settlement_channel: "direct"`, inspect **Check C**.  
   - If `data_access: "personal"`, inspect **Check E**.  
   - For **Checks A, B, D, F**, additional data is needed to determine applicability.  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., C and E in R08).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

3. **Handle unresolved cases**:  
   - Do not assume applicability for untested checks (e.g., D or F).  
   - Use the 12-call budget to inspect ambiguous checks if new attributes suggest relevance.  

---

#### Notes
- **No always/never rules** are established from this single trajectory.  
- **Check C and E** are provisionally tied to `settlement_channel` and `data_access`, respectively.  
- **Checks A and B** require further observations to determine their conditions.  
- **Unresolved cases** (e.g., D and F) should be prioritized in future inspections if attributes change.  

Cite: Trajectory R08 (steps 1–5) for observed conditions.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules**
Based on the trajectory **R09**, the following checks apply under the observed conditions:

1. **Check A (Entity identity)**  
   - **Applies when**: Always required (no attributes explicitly trigger it, but it was applied in this case).  
   - **Observation**: Applied despite no clear attribute linkage.  
   - **Evidence**: `{"applicant_name": "S1", "credential_name": "S2"}` (mismatch found).  

2. **Check B (Account ownership)**  
   - **Applies when**: `settlement_region == "overseas"`.  
   - **Observation**: Applied here (`settlement_region: overseas`).  
   - **Evidence**: `{"applicant_entity_id": "U1", "account_owner_entity_id": "U1"}` (match found).  

3. **Check C (Direct settlement documents)**  
   - **Unobserved**: Not inspected in this trajectory.  
   - **Possibility**: May apply when `settlement_channel == "direct"` (untested).  

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`.  
   - **Observation**: Applied here (`settlement_channel: platform`).  
   - **Evidence**: `{"authorized_entity_id": "U1", "signature_verified": true}` (consistent).  

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`.  
   - **Observation**: Applied here (`data_access: personal`).  
   - **Evidence**: Terms `["purpose_limitation", "access_control", "deletion"]` present.  

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`.  
   - **Observation**: Applied here (`onsite_service: true`).  
   - **Evidence**: `{"employer_entity_id": "U1", "qualification_valid": true}` (consistent).  

---

#### **Unresolved Cases**
- **Check A**: No attribute linkage is evident. Requires further data to confirm if it is always required or tied to other attributes (e.g., `data_access` or `supplier_tier`).  
- **Check C**: Unobserved in this trajectory. Needs testing when `settlement_channel == "direct"`.  

---

#### **Procedure for New Applications**
1. **Inspect checks based on attributes**:
   - **Check A**: Always inspect.  
   - **Check B**: If `settlement_region == "overseas"`.  
   - **Check C**: If `settlement_channel == "direct"`.  
   - **Check D**: If `settlement_channel == "platform"`.  
   - **Check E**: If `data_access == "personal"`.  
   - **Check F**: If `onsite_service == true`.  

2. **Submit report**:
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., Check A’s `subject_identity_mismatch`).  

---

#### **Citations**
- **Trajectory R09**:  
  - Step 1: Check E applied (`data_access: personal`).  
  - Step 2: Check A applied (no attribute trigger).  
  - Step 3: Check D applied (`settlement_channel: platform`).  
  - Step 4: Check F applied (`onsite_service: true`).  
  - Step 5: Check B applied (`settlement_region: overseas`).  

**Note**: This skill is provisional and requires validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**
From trajectory **R10**, the following checks were successfully inspected with a **reward of 1**, indicating they applied to the current application:

1. **Check A (Entity identity)**  
   - **Applicable** in this case.  
   - **Observation**: The applicant's name matched the credential name (`"S1"`).  
   - **No attributes** explicitly linked to this check in the example.  
   - **Unresolved**: Whether this check is always required or depends on attributes (e.g., `supplier_tier` or `data_access`) remains untested.

2. **Check C (Direct settlement documents)**  
   - **Applicable** when `settlement_channel` is `"direct"`.  
   - **Observation**: The application had `settlement_channel: "direct"`, and the check passed with valid document data.  
   - **Rule**: This check is required **if** `settlement_channel` is `"direct"`.

3. **Check F (Onsite staff credentials)**  
   - **Applicable** when `onsite_service` is `true`.  
   - **Observation**: The application had `onsite_service: true`, and the check passed with valid staff credentials.  
   - **Rule**: This check is required **if** `onsite_service` is `true`.

---

#### **Untested Possibilities**
The following checks were **not inspected** in this trajectory and their applicability is **undetermined**:
- **Check B (Account ownership)**: No evidence of conditions (e.g., `data_access` or `supplier_tier`) linked to this check.
- **Check D (Platform payment authorization)**: Not tested; likely applies when `settlement_channel` is `"platform"` (but unconfirmed).
- **Check E (Data processing terms)**: Not tested; may depend on `data_access` (e.g., `"personal"` or `"anonymous"`).

---

#### **Policy Constraints**
- Each check depends on **at most two attributes** (e.g., `settlement_channel` for C/D, `onsite_service` for F).  
- **No attribute** (e.g., `supplier_tier`, `settlement_region`) was shown to influence checks A, B, or E in this example.  
- **Unresolved**: Whether checks A, B, or E are always required or conditional on untested attributes.

---

#### **Procedure for Future Applications**
1. **Inspect checks** based on the application’s attributes:
   - **Check C**: If `settlement_channel: "direct"`, inspect.
   - **Check F**: If `onsite_service: true`, inspect.
   - **Check A**: Always inspect (tentative rule; confirm with more data).
2. **For untested checks** (B, D, E), defer to additional evidence or policy clarification.
3. **Submit a report** with findings for all applicable checks and decide:
   - **Approve** if all applicable checks are consistent.
   - **Request changes** if any defective finding is observed.

---

#### **Caveats**
- **Single example limits generalization**: A single trajectory cannot confirm "always" or "never" rules (e.g., check A may not be universal).
- **Unobserved checks** (B, D, E) may require further inspection in future episodes to establish rules.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R11)**

1. **Check A (Entity identity)**  
   - **Applicable:** Always required.  
   - **Observation:** Reward = 1 in this case (applicant name matched credential). No attributes explicitly tied to this check.  
   - **Unresolved:** No evidence of inapplicability. May require further testing.

2. **Check B (Account ownership)**  
   - **Applicable:** Always required.  
   - **Observation:** Reward = 1 (account owner mismatch detected). No attributes explicitly tied to this check.  
   - **Unresolved:** No evidence of inapplicability. May require further testing.

3. **Check C (Direct settlement documents)**  
   - **Applicable:** Only if `settlement_channel` is **direct**.  
   - **Observation:** Reward = 0 in this case (`settlement_channel` = **platform**).  
   - **Evidence:** Not applicable for platform settlements.  
   - **Untested:** Whether it applies to `settlement_channel` = **direct**.

4. **Check D (Platform payment authorization)**  
   - **Applicable:** Only if `settlement_channel` is **platform**.  
   - **Observation:** Reward = 1 in this case (`settlement_channel` = **platform**).  
   - **Evidence:** Authorization and signature verification required for platform payments.  
   - **Untested:** Whether it applies to `settlement_channel` = **direct**.

5. **Check E (Data processing terms)**  
   - **Applicable:** Only if `data_access` is **personal**.  
   - **Observation:** Reward = 1 in this case (`data_access` = **personal**).  
   - **Evidence:** Terms must include purpose limitations, access controls, and deletion.  
   - **Untested:** Whether it applies to `data_access` = **anonymous** or **none**.

6. **Check F (Onsite staff credentials)**  
   - **Applicable:** Only if `onsite_service` is **true**.  
   - **Observation:** Reward = 1 in this case (`onsite_service` = **true**).  
   - **Evidence:** Employer and qualification validity required for onsite staff.  
   - **Untested:** Whether it applies to `onsite_service` = **false**.

---

### **Procedure for Applying Rules**

1. **Inspect all checks** based on the application's attributes:  
   - Use the above rules to determine which checks are required.  
   - For example:  
     - If `settlement_channel` = **platform**, inspect **D** (Platform payment authorization).  
     - If `onsite_service` = **true**, inspect **F** (Onsite staff credentials).  

2. **Submit the report** with only applicable checks:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `request_changes` if any finding is defective (e.g., Check B's `account_owner_mismatch`).  

3. **Reserve one call** for `submit_report`.  

---

### **Unresolved Cases**  
- **Check A and B:** No attributes explicitly govern their applicability. Further data is needed to confirm if they are always required or conditionally applied.  
- **Check C and D:** Only tested for `settlement_channel` = **platform**. Need to verify if they apply to **direct** settlements.  
- **Check E:** Only tested for `data_access` = **personal**. Need to confirm if it applies to **anonymous** or **none**.  
- **Check F:** Only tested for `onsite_service` = **true**. Need to confirm if it applies to **false**.  

---

### **Citations**  
- Trajectory R11:  
  - Check C: Step 3, reward = 0 (`settlement_channel` = **platform**).  
  - Check D: Step 1, reward = 1 (`settlement_channel` = **platform**).  
  - Check E: Step 2, reward = 1 (`data_access` = **personal**).  
  - Check F: Step 6, reward = 1 (`onsite_service` = **true**).  

This skill is provisional and requires further validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Each check's applicability is determined by the following conditions, inferred from **trajectory R12** (application `P1` with attributes: `settlement_region=overseas`, `settlement_channel=platform`, `data_access=personal`, `onsite_service=false`, `supplier_tier=standard`):

1. **Check A (Entity identity)**  
   - **Required** in this case (reward=1).  
   - **Observation**: No attributes explicitly linked to this check in the trajectory.  
   - **Unresolved**: No evidence rules out dependency on attributes. May be **always required** or depend on untested conditions (e.g., `supplier_tier`).

2. **Check B (Account ownership)**  
   - **Required** in this case (reward=1).  
   - **Observation**: No attributes explicitly linked.  
   - **Unresolved**: Same as Check A. May be **always required** or depend on untested conditions (e.g., `supplier_tier`).

3. **Check C (Direct settlement documents)**  
   - **Not required** in this case (reward=0).  
   - **Observation**: `settlement_channel=platform` → **rules out** applicability.  
   - **Tested possibility**: Required only when `settlement_channel=direct`.

4. **Check D (Platform payment authorization)**  
   - **Required** in this case (reward=1).  
   - **Observation**: `settlement_channel=platform` → **confirms** applicability.  
   - **Unresolved**: No evidence for other conditions (e.g., `settlement_region`).

5. **Check E (Data processing terms)**  
   - **Required** in this case (reward=1).  
   - **Observation**: `data_access=personal` → **confirms** applicability.  
   - **Unresolved**: No evidence for other conditions (e.g., `data_access=anonymous`).

6. **Check F (Onsite staff credentials)**  
   - **Not tested** in this trajectory.  
   - **Unresolved**: No evidence for applicability. Likely required when `onsite_service=true` (not tested here).

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - **Always inspect A and B** (no attribute dependency inferred).
   - **Inspect C only if `settlement_channel=direct`**.
   - **Inspect D if `settlement_channel=platform`**.
   - **Inspect E if `data_access=personal`**.
   - **Inspect F if `onsite_service=true`**.

2. **Submit report**:
   - Include findings and evidence IDs for all applicable checks.
   - Use `approve` if all findings are consistent; `request_changes` if any finding is defective.

---

#### **Key Observations**
- **Check C** is ruled out when `settlement_channel=platform` (as in R12).  
- **Check D** is confirmed required when `settlement_channel=platform`.  
- **Check E** is confirmed required when `data_access=personal`.  
- **Checks A and B** have no attribute dependency evidence but were required in R12.  
- **Check F** remains untested in this trajectory.  

**Cite**: Trajectory R12, steps 1–5 (rewards and attributes).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Review Checks

#### **Applicable Rules from Observed Trajectory (R13)**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In trajectory R13, `settlement_channel` was `"platform"`, and the first valid inspection of Check D returned `reward: 1`, confirming applicability.  
   - **Finding**: If `authorized_entity_id` matches `applicant_entity_id` and `signature_verified` is true, the finding is `"consistent"`.

2. **Check B (Account ownership)**  
   - **Observation**: Applied in R13 (`reward: 1`), but no attribute conditions are evident from this single example.  
   - **Unresolved**: Requires further data to determine dependency (e.g., on `supplier_tier`, `data_access`, or other attributes).

3. **Check A (Entity identity)**  
   - **Applies always** (no attribute dependency observed).  
   - **Evidence**: Applied in R13 (`reward: 1`) despite `data_access == "anonymous"` and `supplier_tier == "standard"`.  
   - **Finding**: Mismatch between `applicant_name` and `credential_name` results in `"subject_identity_mismatch"`.

#### **Untested Possibilities vs. Ruled-Out Cases**
- **Ruled out**:  
  - **Check C (Direct settlement documents)**: Not inspected in R13. No evidence to confirm applicability.  
  - **Check E (Data processing terms)**: Not inspected. No dependency on `data_access` (e.g., `"personal"`) is confirmed.  
  - **Check F (Onsite staff credentials)**: Not inspected. No link to `onsite_service == false` is established.  

- **Untested**:  
  - Whether Check B depends on `supplier_tier` or `data_access`.  
  - Whether Check E is required for `data_access == "personal"`.  
  - Whether Check F is required for `onsite_service == true`.

#### **Procedure for New Applications**
1. **Inspect Check D** if `settlement_channel == "platform"`.  
2. **Inspect Check A** unconditionally.  
3. **Inspect Check B** (no attribute rule yet; apply based on organizational policy).  
4. **Skip Checks C, E, F** unless attributes suggest dependency (e.g., `data_access == "personal"` for E, `onsite_service == true` for F).  
5. **Submit report** with findings for applicable checks. Use `request_changes` if any finding is defective (e.g., Check A mismatch).  

#### **Caveats**
- A single trajectory cannot confirm rules for Checks B, C, E, or F.  
- Do not assume Check B is always required; further data is needed.  
- Use `inspect` for all checks if attributes are ambiguous (e.g., `data_access == "anonymous"` might still require Check E).  

**Cited Trajectory**: R13 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R14)

1. **Check A (Entity identity)**  
   - **Observations**: Applied and passed (reward 1).  
   - **Rule**: Likely **always required** (no attribute dependency observed).  
   - **Unresolved**: No evidence to confirm dependency on attributes; requires further testing.

2. **Check B (Account ownership)**  
   - **Observations**: Applied and passed (reward 1).  
   - **Rule**: Likely **always required** (no attribute dependency observed).  
   - **Unresolved**: No evidence to confirm dependency on attributes; requires further testing.

3. **Check C (Direct settlement documents)**  
   - **Observations**: Applied and passed (reward 1).  
   - **Rule**: **Required if `settlement_channel` is `direct`**.  
   - **Evidence**: Trajectory R14, step 2 (reward 1 for `settlement_channel: direct`).

4. **Check D (Platform payment authorization)**  
   - **Observations**: Inspected (reward 0).  
   - **Rule**: **Inapplicable if `settlement_channel` is `direct`**.  
   - **Evidence**: Trajectory R14, step 3 (reward 0 for `settlement_channel: direct`).  
   - **Untested Possibility**: May be required if `settlement_channel` is `platform`.

5. **Check E (Data processing terms)**  
   - **Observations**: Applied and passed (reward 1).  
   - **Rule**: **Required if `data_access` is `personal` or `anonymous`**.  
   - **Evidence**: Trajectory R14, step 6 (reward 1 for `data_access: personal`).

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Applied and passed (reward 1).  
   - **Rule**: **Required if `onsite_service` is `true`**.  
   - **Evidence**: Trajectory R14, step 1 (reward 1 for `onsite_service: true`).

---

#### Procedure for Applying Rules

1. **Check Attributes**:  
   - For the current application, evaluate:  
     - `settlement_channel` (direct/platform)  
     - `data_access` (personal/anonymous/none)  
     - `onsite_service` (true/false)  

2. **Select Applicable Checks**:  
   - **Always required**: A, B (tentative; needs validation).  
   - **Conditional**:  
     - C if `settlement_channel: direct`  
     - D if `settlement_channel: platform`  
     - E if `data_access: personal` or `anonymous`  
     - F if `onsite_service: true`  

3. **Inspect and Submit**:  
   - Use `inspect()` for each applicable check.  
   - Submit report with findings and evidence IDs.  
   - Decision: `approve` if all applicable checks are consistent; `request_changes` if any defective finding is observed.  

---

#### Notes on Unresolved Cases  
- **Checks A and B**: No attribute dependency observed in this trajectory. Further data is needed to confirm if they are always required or conditional.  
- **Check D**: Not tested in this trajectory (reward 0 for `settlement_channel: direct`). Requires testing on a `platform` settlement to confirm applicability.  
- **Single Example Limitation**: No definitive "always" or "never" rules can be established from this trajectory alone.  

--- 

**Cited Trajectory**: R14 (steps 1–7).  
**Unresolved Conditions**: A, B, D (requires additional testing).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Inferred from Trajectory R15**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R15, `settlement_channel` was "direct", and the inspection succeeded (reward=1). This aligns with the check's focus on direct payment documentation.  
   - **Unresolved**: No evidence yet for other conditions (e.g., `settlement_region` or `supplier_tier`).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R15, `onsite_service` was true, and the inspection succeeded (reward=1). The check verifies credentials for onsite staff, which logically depends on whether onsite service is required.  
   - **Unresolved**: No data on whether this rule holds for `onsite_service == false`.

3. **Check A (Entity identity), B (Account ownership), D (Platform payment authorization), E (Data processing terms)**  
   - **No conclusive rule inferred** from R15.  
   - **Observations**:  
     - **Check A** passed with `data_access == "anonymous"` (no direct link to attributes).  
     - **Check B** passed with `supplier_tier == "standard"` (no clear attribute dependency).  
     - **Checks D and E** were untested in R15.  
   - **Unresolved**: These checks may depend on combinations of attributes (e.g., `data_access` and `supplier_tier`) or other conditions not observed here.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - **Always inspect Check C** if `settlement_channel == "direct"`.  
   - **Always inspect Check F** if `onsite_service == true`.  
   - For other checks (A, B, D, E), **inspect if their conditions are unresolved or if attributes suggest relevance** (e.g., `data_access == "personal"` for E).  

2. **Report findings**:  
   - Include only checks with successful inspections (evidence IDs and findings).  
   - Use `approve` unless a defective finding is observed (e.g., inconsistent data).  

3. **Decision logic**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any defective finding (e.g., mismatched entity IDs, invalid credentials) is found.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed (e.g., `data_access` or `supplier_tier`).  
- **Check B**: No attribute dependency confirmed (e.g., `account_owner_entity_id` vs. `supplier_tier`).  
- **Check D**: No evidence for conditions (e.g., `platform` vs. `direct` settlement).  
- **Check E**: No evidence for conditions (e.g., `data_access == "personal"`).  

**Note**: These unresolved checks require additional data to confirm or refute their dependency on attributes. Do not assume applicability based on this single trajectory.  

--- 

**Citations**:  
- Trajectory R15, steps 1–5 (checks C, B, A, F inspected; reward=1 for applicable checks).  
- Policy constraints: Each check depends on at most two attributes (e.g., `settlement_channel` for C, `onsite_service` for F).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Review Policy

#### Applicability Rules (Based on Trajectory R16, Application P1)
1. **Check A (Entity identity)**  
   - **Observation**: Applied (reward=1) when applicant name matched credential.  
   - **Unresolved**: No clear attribute dependency (e.g., `supplier_tier` or `settlement_region`). Requires more data to confirm if always required or conditional.

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward=1) with matching entity IDs.  
   - **Unresolved**: No attribute dependency identified (e.g., `data_access` or `supplier_tier`). Could be always required or conditional on untested attributes.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Inapplicable (reward=0) when `settlement_channel` is **platform**.  
   - **Rule**: Applies **only if** `settlement_channel` is **direct**.  
   - **Untested**: Whether it applies when `settlement_channel` is **direct** (requires new data).

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (reward=1) when `settlement_channel` is **platform**.  
   - **Rule**: Applies **only if** `settlement_channel` is **platform**.  
   - **Untested**: Whether it applies when `settlement_channel` is **direct** (requires new data).

5. **Check E (Data processing terms)**  
   - **Observation**: Inapplicable (reward=0) when `data_access` is **none**.  
   - **Rule**: Applies **only if** `data_access` is **anonymous** or **personal**.  
   - **Untested**: Whether it applies when `data_access` is **anonymous** or **personal** (requires new data).

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (reward=1) when `onsite_service` is **true**.  
   - **Rule**: Applies **only if** `onsite_service` is **true**.  
   - **Untested**: Whether it applies when `onsite_service` is **false** (requires new data).

---

#### Procedure for Applying Rules
1. **Identify Application Attributes**:  
   - Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.

2. **Select Applicable Checks**:  
   - **Check C**: Only if `settlement_channel` is **direct**.  
   - **Check D**: Only if `settlement_channel` is **platform**.  
   - **Check E**: Only if `data_access` is **anonymous** or **personal**.  
   - **Check F**: Only if `onsite_service` is **true**.  
   - **Check A & B**: Unresolved; inspect if no attribute rules are confirmed.

3. **Submit Report**:  
   - Include only applicable checks with their `finding` and `evidence_id`.  
   - Use `approve` if all findings are **consistent**; otherwise, use `request_changes`.

---

#### Key Constraints
- **Evidence-Ruled-Out Cases**:  
  - Check C does **not** apply when `settlement_channel` is **platform** (Trajectory R16, Step 5).  
  - Check E does **not** apply when `data_access` is **none** (Trajectory R16, Step 3).  

- **Untested Possibilities**:  
  - Check C may apply if `settlement_channel` is **direct**.  
  - Check E may apply if `data_access` is **anonymous** or **personal**.  
  - Check A and B require further data to determine dependency on attributes.  

- **No Always/Never Rules**:  
  Single examples cannot establish universal rules (e.g., Check A/B). Alternative explanations must be preserved.  

--- 

**Note**: This skill is provisional and must be validated with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review (Based on Trajectory R17)

#### **Applicability Rules (Inferred from Observations)**

1. **Check D: Platform Payment Authorization**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In trajectory R17, `settlement_channel` was `"platform"`, and the check was successfully inspected with a reward of `1`.  
   - **Unresolved**: No counterexamples provided. Confirm with additional cases where `settlement_channel` is `"direct"` to verify if the check is inapplicable.

2. **Check B: Account Ownership**  
   - **Applies when**: `data_access != "none"`  
   - **Observation**: In R17, `data_access` was `"anonymous"` (not `"none"`), and the check was applicable (reward `1`).  
   - **Unresolved**: No data on whether this rule holds for `data_access == "none"` or if other attributes (e.g., `supplier_tier`) influence it.

3. **Check A: Entity Identity**  
   - **Observation**: Applied in R17 with reward `1`, but no attributes directly tied to its applicability (e.g., `supplier_name` matched `credential_name`).  
   - **Unresolved**: Cannot infer conditions from this single example. May be always required or depend on unobserved attributes.

4. **Check C: Direct Settlement Documents**  
   - **Observation**: Not inspected in R17 (likely inapplicable due to `settlement_channel == "platform"`).  
   - **Unresolved**: No evidence to confirm if it applies only when `settlement_channel == "direct"`.

5. **Check E: Data Processing Terms**  
   - **Observation**: Not inspected in R17.  
   - **Unresolved**: No data to infer conditions (e.g., whether it depends on `data_access` or `supplier_tier`).

6. **Check F: Onsite Staff Credentials**  
   - **Observation**: Not inspected in R17 (`onsite_service == false`).  
   - **Unresolved**: No evidence to confirm if it applies only when `onsite_service == true`.

---

#### **Procedure for Applying Rules**

1. **Identify Attributes**: For the current application, extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Check Applicability**:  
   - **Check D**: If `settlement_channel == "platform"`, inspect.  
   - **Check B**: If `data_access != "none"`, inspect.  
   - **Check A**: Always inspect (tentative; requires validation).  
   - **Other checks**: Inspect only if attributes suggest applicability (e.g., `settlement_channel == "direct"` for C, `onsite_service == true` for F).  
3. **Submit Report**: Include findings for all applicable checks. Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch` in R17).

---

#### **Caveats**
- **Single-Example Limitations**: Rules for A, B, C, E, and F are provisional. Additional trajectories are needed to confirm or refute these conditions.  
- **No Contradictions**: No evidence in R17 contradicts the proposed rules.  
- **Budget Constraints**: Always prioritize inspecting checks with confirmed conditions (e.g., D) before uncertain ones to avoid exhausting the 12-call budget.  

**Cited Trajectory**: R17 (Steps 1–4).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Application Review Policy (PR01_multi_v1)

#### Applicability Rules (Based on Trajectory R18)
Each check's applicability depends on **at most two** of the five public attributes. The following rules are inferred from the first successful inspection of each check in trajectory R18 (application P1):

---

**Check A: Entity identity**  
- **Applies when**: `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
- **Observation**: In R18, `data_access` was `anonymous` (reward 1).  
- **Evidence**: `data_access` ≠ `none` → Check A is required.  

---

**Check B: Account ownership**  
- **Applies when**: `supplier_tier` is `standard`.  
- **Observation**: In R18, `supplier_tier` was `standard` (reward 1).  
- **Evidence**: `supplier_tier` = `standard` → Check B is required.  

---

**Check C: Direct settlement documents**  
- **Applies when**: `settlement_channel` is `direct`.  
- **Observation**: In R18, `settlement_channel` was `platform` (reward 0).  
- **Evidence**: `settlement_channel` ≠ `direct` → Check C is not required.  

---

**Check D: Platform payment authorization**  
- **Applies when**: `settlement_channel` is `platform`.  
- **Observation**: In R18, `settlement_channel` was `platform` (reward 1).  
- **Evidence**: `settlement_channel` = `platform` → Check D is required.  

---

**Check E: Data processing terms**  
- **Applies when**: `data_access` is `personal`.  
- **Observation**: In R18, `data_access` was `anonymous` (reward 0).  
- **Evidence**: `data_access` ≠ `personal` → Check E is not required.  

---

**Check F: Onsite staff credentials**  
- **Applies when**: `onsite_service` is `true`.  
- **Observation**: In R18, `onsite_service` was `false` (reward 0).  
- **Evidence**: `onsite_service` ≠ `true` → Check F is not required.  

---

### Unresolved Cases
- **Check B**: Could depend on a second attribute (e.g., `data_access`). No evidence to confirm or refute this.  
- **Check E**: Only one example (`data_access` = `anonymous`) is available. No data on `data_access` = `personal`.  
- **Check C**: Only one example (`settlement_channel` = `platform`) is available. No data on `settlement_channel` = `direct`.  

---

### Procedure for Future Applications
1. **Identify attributes** of the current application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Apply rules** to determine required checks:  
   - **Always required**: Check A if `data_access` is not `none`.  
   - **Conditional**:  
     - Check B if `supplier_tier` = `standard`.  
     - Check C if `settlement_channel` = `direct`.  
     - Check D if `settlement_channel` = `platform`.  
     - Check E if `data_access` = `personal`.  
     - Check F if `onsite_service` = `true`.  
3. **Inspect all required checks** using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and evidence IDs for all applicable checks.  
   - Use `submit_report(application_id, report)` with:  
     - `decision`: `approve` if all findings are `consistent`.  
     - `request_changes` if any finding is `defective`.  

---

### Notes
- This skill is **provisional** and based on **one trajectory**.  
- **Unresolved conditions** (e.g., Check B with `data_access` = `personal`) require further data.  
- **Do not assume** a check is always required or never required based on this single example.  
- **Cite trajectory R18** for all claims.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R19)**

1. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel == "direct"`  
   - **Observation**: In R19, `settlement_channel` was "direct", and the check was performed with a "consistent" finding.  
   - **Evidence**: Step 2 (reward=1).  

2. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Observation**: In R19, `onsite_service` was true, and the check was performed with an "onsite_qualification_invalid" finding.  
   - **Evidence**: Step 3 (reward=1).  

3. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access == "personal"`  
   - **Observation**: In R19, `data_access` was "personal", and the check was performed with a "consistent" finding.  
   - **Evidence**: Step 5 (reward=1).  

---

#### **Unresolved Conditions (Insufficient Evidence)**

- **Check A (Entity identity)**:  
  - **Observation**: Performed in R19 (reward=1), but no public attributes directly correlate with this check. The `supplier_name` is part of the application but not a public attribute.  
  - **Unresolved**: Cannot determine if this check depends on any of the five public attributes.  

- **Check B (Account ownership)**:  
  - **Observation**: Performed in R19 (reward=1), but no public attributes clearly link to this check. The `applicant_entity_id` and `account_owner_entity_id` are not public attributes.  
  - **Unresolved**: Cannot determine if this check depends on any of the five public attributes.  

- **Check D (Platform payment authorization)**:  
  - **Observation**: Not performed in R19. Since `settlement_channel` was "direct", this check may only apply when `settlement_channel == "platform"`.  
  - **Unresolved**: No evidence of applicability in this trajectory.  

---

#### **Untested Possibilities vs. Ruled-Out Cases**

- **Untested**:  
  - Whether Check A or B depends on any public attributes.  
  - Whether Check D applies when `settlement_channel == "platform"`.  

- **Ruled Out**:  
  - No evidence that Check C applies when `settlement_channel != "direct"`.  
  - No evidence that Check F applies when `onsite_service == false`.  
  - No evidence that Check E applies when `data_access != "personal"`.  

---

#### **Procedure for Future Applications**

1. **Inspect checks based on public attributes**:  
   - If `settlement_channel == "direct"` → **Check C**.  
   - If `onsite_service == true` → **Check F**.  
   - If `data_access == "personal"` → **Check E**.  

2. **For unresolved checks (A, B, D)**:  
   - Perform inspections **only if** additional evidence or policy updates clarify their conditions.  

3. **Submit Report**:  
   - Include only checks with confirmed applicability (C, F, E in this case).  
   - Use findings and evidence IDs from inspections.  
   - If any applicable check has a defective finding (e.g., Check F in R19), submit `request_changes`.  

---

#### **Caveats**  
- A single trajectory cannot confirm or refute always/never rules.  
- Future observations are needed to validate or refine rules for Checks A, B, and D.  
- Maintain separate tracking of **applicability rules**, **material validity**, and **report correctness**.  

**Trajectory Reference**: R19 (Steps 1–6).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R20, `settlement_channel: direct` triggered check C (reward: 1).  
   - **Evidence**: `observation.facts` for check C included valid document details (`valid_on_application_date: true`).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R20, `onsite_service: false` meant check F was **not required** (no inspection).  
   - **Evidence**: No inspection attempt for check F in this case.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal** or **anonymous**.  
   - **Observation**: In trajectory R20, `data_access: none` meant check E was **not required** (no inspection).  
   - **Evidence**: No inspection attempt for check E in this case.

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In trajectory R20, `settlement_channel: direct` meant check D was **not required** (no inspection).  
   - **Evidence**: No inspection attempt for check D in this case.

#### **Unresolved Conditions**
- **Check A (Entity identity)**:  
  - **Observed**: Applied in trajectory R20 (`reward: 1`).  
  - **Unresolved**: No attribute correlation determined. Could be always required or tied to `data_access` (but `data_access: none` here).  
  - **Possibility**: May apply to all applications, but insufficient data to confirm.

- **Check B (Account ownership)**:  
  - **Observed**: Applied in trajectory R20 (`reward: 1`).  
  - **Unresolved**: No attribute correlation determined. Could be always required or tied to `supplier_tier` (but `supplier_tier: standard` here).  
  - **Possibility**: May apply to all applications, but insufficient data to confirm.

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_channel`, `onsite_service`, `data_access`, `supplier_tier`, `settlement_region`.

2. **Select applicable checks** based on observed rules:  
   - **Check C**: If `settlement_channel: direct`, inspect.  
   - **Check F**: If `onsite_service: true`, inspect.  
   - **Check E**: If `data_access: personal` or `anonymous`, inspect.  
   - **Check D**: If `settlement_channel: platform`, inspect.  

3. **For unresolved checks (A, B)**:  
   - **Inspect** as observed in trajectory R20 (no attribute-based rule confirmed).  

4. **Submit report** with findings and evidence IDs from inspections.  
   - **Decision**: `approve` if all applicable checks are consistent; `request_changes` if any defective material is found.

#### **Unresolved Cases**
- **Check A and B**: No attribute-based rule confirmed due to single example. Could be always required or tied to untested conditions (e.g., `supplier_tier: premium`).  
- **Check E and D**: No evidence for `data_access: personal` or `settlement_channel: platform` in this trajectory.  

#### **Citations**
- Trajectory R20, steps 1–4:  
  - Check C applied due to `settlement_channel: direct` (reward: 1).  
  - Check A and B applied without attribute correlation (reward: 1 each).  
  - Checks D, E, F not applied due to attribute values (`settlement_channel: direct`, `data_access: none`, `onsite_service: false`).  

This skill is provisional and must be validated with additional trajectories.
</trajectory_skill>