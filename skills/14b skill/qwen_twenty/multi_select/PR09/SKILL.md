<trajectory_skill id="R01">


### Provisional Skill for Supplier Application Review

#### **Observed Applicability Rules (from Trajectory R01)**

1. **Check E (Data processing terms):**  
   - **Applies when** `data_access` is **personal**.  
   - **Evidence:** In R01, `data_access: "personal"` and Check E was applicable (reward = 1).  
   - **Unresolved:** No data on `data_access: "none"` or `"anonymous"` to confirm if Check E is required in those cases.

2. **Check A (Entity identity):**  
   - **Applies unconditionally** (no attributes tested).  
   - **Evidence:** Check A was applicable in R01, but no attributes (e.g., `supplier_tier`, `settlement_region`) were linked to its applicability.  
   - **Unresolved:** No evidence to confirm if Check A is required for all applications or only under specific conditions.

3. **Check B (Account ownership):**  
   - **Applies unconditionally** (no attributes tested).  
   - **Evidence:** Check B was applicable in R01, but no attributes (e.g., `supplier_tier`, `settlement_channel`) were linked to its applicability.  
   - **Unresolved:** No data to determine if Check B depends on attributes like `supplier_tier` or `settlement_channel`.

---

#### **Untested Checks (No Evidence in R01)**  
- **Check C (Direct settlement documents):**  
  - **Possibility:** May depend on `settlement_region` or `settlement_channel`.  
  - **Unresolved:** Not inspected in R01; no data to confirm or rule out dependencies.

- **Check D (Platform payment authorization):**  
  - **Possibility:** May depend on `settlement_channel` (e.g., `platform`).  
  - **Unresolved:** Not inspected in R01; no data to confirm or rule out dependencies.

- **Check F (Onsite staff credentials):**  
  - **Possibility:** May depend on `onsite_service` (e.g., `true`).  
  - **Unresolved:** In R01, `onsite_service: false`, but Check F was not inspected. No data to confirm if it is required when `onsite_service: true`.

---

#### **Procedure for Applying Rules**  
1. **Inspect Check E** if `data_access` is **personal**.  
2. **Inspect Check A** and **Check B** unconditionally.  
3. **For other checks (C, D, F):**  
   - Use the observed attributes (e.g., `settlement_channel: "platform"`, `onsite_service: false`) to hypothesize dependencies, but **do not assume applicability** without further evidence.  
   - Example: If `settlement_channel: "platform"`, consider Check D; if `onsite_service: true`, consider Check F.  

#### **Submission Guidelines**  
- Include **only checks with confirmed applicability** (e.g., E, A, B in R01).  
- If any applicable check has a **defective finding** (e.g., `finding: "inconsistent"`), submit `request_changes`.  
- **Do not include untested checks** (C, D, F) unless their applicability is confirmed by attributes and prior inspections.

---

#### **Caveats**  
- A single trajectory (R01) cannot establish **always/never** rules.  
- Alternative explanations exist (e.g., Check A/B might depend on unobserved attributes).  
- **Preserve uncertainty** for untested checks; avoid assuming their applicability.  

**Trajectory Reference:** R01 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Based on Public Attributes)

1. **Check A (Entity identity)**  
   - **Observation**: Applied successfully (reward 1) in this case.  
   - **Public Attributes**: Not directly tied to any of the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
   - **Unresolved**: No clear rule inferred. May require further data to determine dependency.

2. **Check B (Account ownership)**  
   - **Observation**: Applied successfully (reward 1) when `applicant_entity_id == account_owner_entity_id`.  
   - **Public Attributes**: Not directly tied to any of the five public attributes.  
   - **Unresolved**: No clear rule inferred. May require further data to determine dependency.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not applicable (reward 0) when `settlement_channel == "direct"`.  
   - **Rule**: **Applies only when `settlement_channel == "platform"`**.  
   - **Evidence**: Trajectory R02, step 2 (reward 0 for `settlement_channel == "direct"`).

4. **Check D (Platform payment authorization)**  
   - **Observation**: Not applicable (reward 0) when `settlement_channel == "direct"`.  
   - **Rule**: **Applies only when `settlement_channel == "platform"`**.  
   - **Evidence**: Trajectory R02, step 3 (reward 0 for `settlement_channel == "direct"`).

5. **Check E (Data processing terms)**  
   - **Observation**: Applied successfully (reward 1) when `data_access == "personal"`.  
   - **Rule**: **Applies only when `data_access == "personal"`**.  
   - **Evidence**: Trajectory R02, step 5 (reward 1 for `data_access == "personal"`).

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not applicable (reward 0) when `onsite_service == false`.  
   - **Rule**: **Applies only when `onsite_service == true`**.  
   - **Evidence**: Trajectory R02, step 1 (reward 0 for `onsite_service == false`).

---

### Procedure for Applying Rules

1. **Inspect Checks Based on Public Attributes**:
   - **Check C**: Only if `settlement_channel == "platform"`.
   - **Check D**: Only if `settlement_channel == "platform"`.
   - **Check E**: Only if `data_access == "personal"`.
   - **Check F**: Only if `onsite_service == true`.

2. **Handle Unresolved Checks (A, B)**:
   - **Check A & B**: Always inspect if required by the review policy (no attribute-based rule inferred).  
   - **Note**: These checks may require additional data or context beyond the five public attributes.

3. **Submit Report**:
   - Include findings for all applicable checks (based on above rules).  
   - Use `approve` if all applicable checks are `consistent`.  
   - Use `request_changes` if any applicable check is `defective`.

---

### Key Observations

- **Confirmed Rules**:  
  - `settlement_channel == "platform"` → Check C and D apply.  
  - `data_access == "personal"` → Check E applies.  
  - `onsite_service == true` → Check F applies.

- **Unresolved Cases**:  
  - Check A and B may not depend on public attributes or require further data to define their conditions.  

- **Evidence**: Trajectory R02 (steps 1–6) provides the basis for confirmed rules.  

--- 

### Example Application

For a new application with:  
- `settlement_channel == "direct"`  
- `data_access == "personal"`  
- `onsite_service == false`  

**Required Checks**:  
- **Check E** (data_access == personal)  
- **Check F** (onsite_service == false → not applicable)  
- **Check C/D** (settlement_channel == direct → not applicable)  

**Report**:  
```json
{
  "checks": [
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
```
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R03)**

1. **Check A (Entity identity)**  
   - **Applicable when**: Always required (no attribute dependency observed).  
   - **Evidence**: Performed in R03 (step 3) with reward `1`.  
   - **Unresolved**: No attribute dependency identified; further data needed to confirm if this is a universal requirement.

2. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Evidence**: Performed in R03 (step 2) with reward `1`.  
   - **Unresolved**: No counterexamples; confirm if this rule holds for other `platform` applications.

3. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: Performed in R03 (step 1) with reward `1`.  
   - **Unresolved**: No counterexamples; confirm if this rule holds for other `onsite_service: true` applications.

---

#### **Untested Possibilities vs. Ruled-Out Conditions**

- **Untested**:  
  - Checks **B, C, E** remain unobserved in this trajectory. No evidence to determine their applicability conditions.  
  - Whether **Check A** is always required or depends on attributes like `data_access` or `supplier_tier`.  

- **Ruled Out**:  
  - **Check C (Direct settlement documents)** is not required when `settlement_channel` is **platform** (R03).  
  - **Check B (Account ownership)** was not performed in R03, but no evidence suggests it applies to this configuration.  

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attributes**:  
   - If `onsite_service` is **true**, inspect **Check F**.  
   - If `settlement_channel` is **platform**, inspect **Check D**.  
   - Always inspect **Check A**.  

2. **Submit report**:  
   - Include only checks with confirmed applicability (from above).  
   - Use findings and evidence IDs from inspections.  
   - If any finding is **defective** (e.g., `onsite_qualification_invalid` in R03), set decision to **`request_changes`**.  

---

#### **Citations**

- **Trajectory R03**:  
  - **Check F** (step 1): `onsite_service: true` → reward `1`.  
  - **Check D** (step 2): `settlement_channel: platform` → reward `1`.  
  - **Check A** (step 3): Always performed → reward `1`.  

- **Unresolved**: No data on checks **B, C, E** or attribute dependencies for **Check A**.  

---

#### **Notes**

- A single trajectory cannot confirm universal rules (e.g., **Check A** might depend on other attributes).  
- Do not assume checks are always required unless explicitly supported by multiple trajectories.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### **Check Applicability Rules (Based on Trajectory R04)**

1. **Check F: Onsite Staff Credentials**  
   - **Observation**: Applied when `onsite_service: true` (reward: 1).  
   - **Rule**: Required if `onsite_service: true`.  
   - **Evidence**: Trajectory R04, step 1.  
   - **Unresolved**: No data on whether this rule applies when `onsite_service: false`.

2. **Check A: Entity Identity**  
   - **Observation**: Applied with reward: 1 despite `data_access: none`.  
   - **Rule**: Likely required when `onsite_service: true` (same as Check F).  
   - **Evidence**: Trajectory R04, step 3.  
   - **Unresolved**: No data to confirm if `data_access` or `supplier_tier` influence this check.

3. **Check B: Account Ownership**  
   - **Observation**: Applied with reward: 1 when `data_access: none`.  
   - **Rule**: Possibly required if `data_access: none`.  
   - **Evidence**: Trajectory R04, step 4.  
   - **Unresolved**: No data to confirm if this applies to other `data_access` values.

4. **Check C: Direct Settlement Documents**  
   - **Observation**: Reward: 0 when `settlement_channel: direct` and `settlement_region: overseas`.  
   - **Rule**: Likely not required if `settlement_region: overseas` (even with `settlement_channel: direct`).  
   - **Evidence**: Trajectory R04, step 2.  
   - **Unresolved**: No data to confirm if this applies when `settlement_region: domestic`.

5. **Checks D and E**  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved**: No data to infer applicability rules.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed conditions**:
   - For `onsite_service: true`, inspect **Check A**, **Check F**.
   - For `data_access: none`, inspect **Check B**.
   - For `settlement_channel: direct` and `settlement_region: domestic`, inspect **Check C**.
2. **Submit report**:
   - Include findings for all applicable checks.
   - Use `request_changes` if any finding is defective (e.g., Check A in R04 had `subject_identity_mismatch`).
   - Reserve final call for `submit_report`.

---

#### **Key Notes**
- **Single-example limitations**: Rules are provisional and not generalizable (e.g., Check A's reward: 1 under `data_access: none` and `onsite_service: true` may not hold universally).
- **Untested possibilities**: Check C may apply under `settlement_region: domestic` (unconfirmed). Checks D and E require further data.
- **Material validity**: A defective finding (e.g., Check A's mismatch) can still earn a reward: 1 if the check applies.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R05)**
1. **Check A (Entity identity)**  
   - **Applicable when**: `supplier_tier` is **premium**.  
   - **Observation**: In R05, `supplier_tier` was "premium," and Check A was inspected with a reward of 1. No other attributes (e.g., `data_access`, `onsite_service`) directly correlate here.  
   - **Unresolved**: No evidence for other tiers (e.g., standard). A single example cannot confirm this rule.

2. **Check B (Account ownership)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Observation**: In R05, `settlement_channel` was "platform," and Check B was inspected with a reward of 1.  
   - **Unresolved**: No data on other channels (e.g., direct). Cannot confirm this is a strict condition.

3. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: In R05, `onsite_service` was true, and Check F was inspected with a reward of 1.  
   - **Unresolved**: No evidence for `onsite_service` = false. Cannot rule out other conditions.

4. **Checks C, D, E**  
   - **No observations**: None of these checks were inspected in R05. Cannot infer applicability rules.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `supplier_tier` = **premium**, inspect **Check A**.  
   - If `settlement_channel` = **platform**, inspect **Check B**.  
   - If `onsite_service` = **true**, inspect **Check F**.  

2. **Submit report**:  
   - Include only applicable checks (A, B, F in R05).  
   - Use findings and evidence IDs from inspections.  
   - If all findings are "consistent," decide **approve**.  

---

#### **Unresolved Cases**
- **Check A**: No data for `supplier_tier` = standard.  
- **Check B**: No data for `settlement_channel` = direct.  
- **Checks C, D, E**: No observations in R05.  
- **Interactions**: No evidence of combined attribute conditions (e.g., `settlement_region` + `data_access`).  

**Caveat**: These rules are provisional and derived from a single trajectory. Additional data is needed to confirm or refine them.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed Conditions)**
Based on the trajectory **R06**, the following rules are inferred for each check:

1. **Check A (Entity identity)**  
   - **Applicable** when:  
     - *Unresolved condition*: No explicit attribute dependency observed in this trajectory.  
     - Observed as applicable for this application (supplier_tier: premium, data_access: none).  
   - **Evidence**: Reward 1 on first inspection (step 1).  
   - **Unresolved**: Requires additional data to confirm dependency on attributes like `supplier_tier` or others.

2. **Check B (Account ownership)**  
   - **Applicable** when:  
     - *Unresolved condition*: No explicit attribute dependency observed.  
     - Observed as applicable for this application (settlement_region: domestic, settlement_channel: platform).  
   - **Evidence**: Reward 1 on first inspection (step 2).  
   - **Unresolved**: Need more examples to determine if tied to `settlement_region` or other attributes.

3. **Check C (Direct settlement documents)**  
   - **Applicable** when:  
     - `settlement_channel` is **direct**.  
   - **Evidence**: Not inspected in this case (settlement_channel: platform).  
   - **Untested possibility**: If `settlement_channel` were direct, this check would be required.  
   - **Evidence rules out**: Not required for `platform` channel.

4. **Check D (Platform payment authorization)**  
   - **Applicable** when:  
     - `settlement_channel` is **platform**.  
   - **Evidence**: Reward 1 on first inspection (step 3).  
   - **Confirmed**: Directly tied to `settlement_channel: platform`.

5. **Check E (Data processing terms)**  
   - **Applicable** when:  
     - `data_access` is **personal** or **anonymous**.  
   - **Evidence**: Not inspected in this case (data_access: none).  
   - **Untested possibility**: If `data_access` were personal/anonymous, this check would be required.  
   - **Evidence rules out**: Not required for `none`.

6. **Check F (Onsite staff credentials)**  
   - **Applicable** when:  
     - `onsite_service` is **true**.  
   - **Evidence**: Not inspected in this case (onsite_service: false).  
   - **Untested possibility**: If `onsite_service` were true, this check would be required.  
   - **Evidence rules out**: Not required for `false`.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Apply rules**:  
   - **Check D**: Always required if `settlement_channel` is **platform**.  
   - **Check C**: Always required if `settlement_channel` is **direct**.  
   - **Check E**: Required if `data_access` is **personal** or **anonymous**.  
   - **Check F**: Required if `onsite_service` is **true**.  
   - **Check A/B**: Inspect if unresolved conditions exist (e.g., supplier_tier: premium, settlement_region: domestic).  

3. **Submit report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use **approve** if all applicable checks are consistent; **request_changes** if any finding is defective.  

---

#### **Unresolved Cases**
- **Check A/B**: No attribute dependency confirmed. Requires additional data to determine if tied to `supplier_tier`, `settlement_region`, or other factors.  
- **Check E/F**: Untested possibilities remain for `data_access` (personal/anonymous) and `onsite_service` (true).  

**Cited Trajectory**: R06 (steps 1–4).  
**Note**: A single example cannot establish universal rules. Always validate with new data.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules
Based on trajectory **R07** (application `P1` with attributes: `settlement_region: overseas`, `settlement_channel: platform`, `data_access: none`, `onsite_service: true`, `supplier_tier: standard`):

1. **Check E (Data processing terms)**  
   - **Applicability**: **Inapplicable** when `data_access: none`.  
   - **Observation**: First inspection of E returned `reward: 0` (inapplicable) despite valid material (`terms_present` included all required fields). This suggests the check is **not required** if `data_access` is `"none"`.  

2. **Check F (Onsite staff credentials)**  
   - **Applicability**: **Required** when `onsite_service: true`.  
   - **Observation**: First inspection of F returned `reward: 1` (applicable). The `onsite_service: true` attribute directly triggers this check.  

3. **Check B (Account ownership)**  
   - **Applicability**: **Unresolved**.  
   - **Observation**: First inspection of B returned `reward: 1` (applicable), but no attributes directly link to this check. Further data is needed to determine dependencies (e.g., `data_access`, `supplier_tier`, or other attributes).  

---

#### Untested Possibilities vs. Ruled-Out Conditions
- **Ruled Out**:  
  - Check E is **not required** when `data_access: none` (trajectory R07).  
- **Untested**:  
  - Conditions for checks A, C, D, and unresolved aspects of B.  
  - Whether check B applies when `data_access: personal` or `supplier_tier: premium`.  

---

#### Procedure for Future Applications
1. **Inspect checks based on attributes**:  
   - **Always inspect F** if `onsite_service: true`.  
   - **Skip E** if `data_access: none`.  
   - **Inspect B** (and others) if attributes suggest relevance (e.g., account ownership verification).  

2. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` only if all applicable checks are `consistent`; otherwise, `request_changes`.  

---

#### Notes
- **Single-example limitations**: The above rules are provisional. For example, check B’s applicability may depend on unobserved attributes (e.g., `supplier_tier`).  
- **Trajectory R07** provides no data for checks A, C, or D. Their conditions remain unresolved.  

Cite: Trajectory R07 (steps 1–4), reward annotations, and material facts.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on R08 Trajectory)**

1. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R08, `settlement_channel` was "platform", and inspection returned `reward=1`, confirming applicability.  
   - **Evidence**: `observation.facts.authorized_entity_id == applicant_entity_id` and `signature_verified == true`.  

2. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R08, `onsite_service` was `true`, and inspection returned `reward=1`.  
   - **Evidence**: `observation.facts.employer_entity_id == applicant_entity_id` and `qualification_valid == true`.  

3. **Check C (Direct Settlement Documents)**  
   - **Does not apply** when `settlement_channel != "direct"`  
   - **Observation**: In R08, `settlement_channel` was "platform", and inspection returned `reward=0`, indicating inapplicability.  
   - **Unresolved**: Whether it applies when `settlement_channel == "direct"` and `settlement_region == "domestic"` (requires further data).  

4. **Check B (Account Ownership)**  
   - **Unresolved**: No clear attribute dependency. In R08, `data_access == "anonymous"` and inspection returned `reward=1`, but no rule can be confirmed.  
   - **Possibility**: May apply when `data_access == "anonymous"` or always required (needs more examples).  

5. **Check A (Entity Identity)**  
   - **Unresolved**: No attribute dependency identified. In R08, `supplier_name == credential_name`, but this may not correlate with any attribute.  
   - **Possibility**: May apply for all applications (needs more examples).  

6. **Check E (Data Processing Terms)**  
   - **Unobserved**: Not inspected in R08.  
   - **Possibility**: May apply when `data_access == "personal"` or `data_access == "anonymous"` (requires further data).  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on attributes**:  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
   - If `onsite_service == true`, inspect **Check F**.  
   - If `settlement_channel == "direct"` and `settlement_region == "domestic"`, inspect **Check C** (unconfirmed).  
   - Inspect **Check B** and **Check A** regardless of attributes (unconfirmed rules).  

2. **Submit report**:  
   - Include findings from all applicable checks (e.g., **Check D**, **Check F** in R08).  
   - Use `decision: "request_changes"` if any finding is defective (e.g., **Check C** in R08).  

---

#### **Unresolved Cases**  
- **Check B** and **Check A** lack clear attribute dependencies.  
- **Check C**’s applicability for `settlement_channel == "direct"` is untested.  
- **Check E**’s conditions are unknown.  

**Citations**:  
- R08: Trajectory `R08`, steps 1–5 (inspect calls), step 6 (submit_report).  
- Reward logic: `reward=1` for applicable checks (e.g., **D**, **B**, **F**, **A**), `reward=0` for inapplicable (e.g., **C**).  

**Note**: This skill is provisional. Additional trajectories are needed to confirm rules for **Check B**, **Check A**, and **Check E**.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Established by Observations**
1. **Check C (Direct settlement documents)** applies when **`settlement_channel` is "direct"**.  
   - **Evidence**: In trajectory R09, `settlement_channel` was "direct", and Check C was required (reward=1). The finding was defective ("direct_settlement_material_invalid"), but the reward confirms applicability.  
   - **Observation**: No evidence rules out Check C for other settlement_channel values (e.g., "platform").  

2. **Check F (Onsite staff credentials)** applies when **`onsite_service` is true**.  
   - **Evidence**: In trajectory R09, `onsite_service` was true, and Check F was required (reward=1).  
   - **Observation**: No evidence rules out Check F for `onsite_service` false.  

3. **Check A (Entity identity)** and **Check B (Account ownership)**:  
   - **Observation**: Both checks were required in R09 (reward=1), but their applicability is **untested** for other attribute combinations. No public attributes (e.g., `supplier_tier`, `data_access`) were linked to their conditions in this case.  

#### **Untested Possibilities**
- **Check D (Platform payment authorization)**: Not inspected in R09.  
  - **Possibility**: May apply when `settlement_channel` is "platform" (contrary to Check C's condition).  
  - **Unresolved**: No data confirms or rules out this hypothesis.  

- **Check E (Data processing terms)**: Not inspected in R09.  
  - **Possibility**: May apply when `data_access` is "personal" (contrary to the current "anonymous" value).  
  - **Unresolved**: No data confirms or rules out this hypothesis.  

#### **Unruled-Out Cases**
- **Check A/B**: No evidence confirms they are required only under specific attribute conditions (e.g., `supplier_tier` = "premium").  
- **Check C**: No evidence confirms it is **never** required for `settlement_channel` = "platform".  
- **Check D/E**: No evidence confirms their conditions or inapplicability.  

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `settlement_channel` is "direct", inspect Check C.  
   - If `onsite_service` is true, inspect Check F.  
   - For other checks (A, B, D, E), no attribute-based rules are confirmed; inspect if required by policy or material defects.  

2. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks (e.g., Check C and F in R09).  
   - Use `request_changes` if any finding is defective (e.g., Check C's "direct_settlement_material_invalid").  

#### **Caveats**
- A single trajectory cannot establish "always" or "never" rules.  
- Uninspected checks (e.g., D, E) remain unproven and should not be assumed inapplicable.  

**Trajectory Reference**: R09 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**  
From the trajectory **R10**, the following patterns are observed for check applicability based on public attributes:

---

**A. Entity identity**  
- **Observation**: Applied in this case (finding: *consistent*).  
- **Attribute correlation**: No direct attribute link is evident (applicant name vs. credential name is not tied to the five attributes).  
- **Unresolved**: Cannot determine dependency on attributes; may be universally required or tied to unobserved conditions.  

---

**B. Account ownership**  
- **Observation**: Applied (finding: *account_owner_mismatch*).  
- **Attribute correlation**: The application had `data_access: personal`.  
- **Possibility**: May apply when `data_access` is *personal* (but this is untested—no other examples exist).  
- **Unresolved**: No evidence to confirm or rule out dependency on other attributes (e.g., `supplier_tier`).  

---

**C. Direct settlement documents**  
- **Observation**: Applied (finding: *consistent*).  
- **Attribute correlation**: The application had `settlement_channel: direct`.  
- **Rule**: **Applies when `settlement_channel` is *direct***.  

---

**D. Platform payment authorization**  
- **Observation**: Not inspected in this trajectory.  
- **Unresolved**: No evidence to determine dependency. Likely applies when `settlement_channel` is *platform* (by analogy to C), but this is speculative.  

---

**E. Data processing terms**  
- **Observation**: Applied (finding: *consistent*).  
- **Attribute correlation**: The application had `data_access: personal`.  
- **Rule**: **Applies when `data_access` is *personal* or *anonymous*** (purpose limitations, access controls, and deletion terms are required for non-*none* data access).  

---

**F. Onsite staff credentials**  
- **Observation**: Applied (finding: *consistent*).  
- **Attribute correlation**: The application had `onsite_service: true`.  
- **Rule**: **Applies when `onsite_service` is *true***.  

---

### **Procedure for Applying Rules**  
1. **Check C**: If `settlement_channel` is *direct*, inspect **C**.  
2. **Check E**: If `data_access` is *personal* or *anonymous*, inspect **E**.  
3. **Check F**: If `onsite_service` is *true*, inspect **F**.  
4. **Check B**: If `data_access` is *personal* (tentative), inspect **B**.  
5. **Check A**: Always inspect (unresolved dependency, but applied in this case).  
6. **Check D**: Only inspect if `settlement_channel` is *platform* (untested).  

---

### **Reporting**  
- Include all applicable checks (e.g., **A, C, E, F** in this case).  
- If any finding is *defective* (e.g., **B** here), submit **request_changes**.  
- Use findings and evidence IDs from inspections.  

---

### **Unresolved Cases**  
- **A** and **B** require more data to confirm attribute dependencies.  
- **D** is untested and speculative.  
- No evidence of interaction between attributes (e.g., `supplier_tier` or `settlement_region` influencing checks).  

**Cited Trajectory**: R10 (steps 1–5, submit_report at step 6).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Review Checks

#### **Established Conditions from Trajectory R11**
1. **Check F (Onsite Staff Credentials)**  
   - **Applicable when:** `onsite_service` is **true**.  
   - **Observation:** In this case, `onsite_service: true` and the check was applicable (reward = 1).  
   - **Evidence:** Step 2 (reward 1), `evidence_id: V2`.

2. **Check C (Direct Settlement Documents)**  
   - **Not required when:** `settlement_channel` is **platform**.  
   - **Observation:** `settlement_channel: platform` and the check was inapplicable (reward = 0).  
   - **Evidence:** Step 1 (reward 0), `evidence_id: V1`.

3. **Check E (Data Processing Terms)**  
   - **Not required when:** `data_access` is **none**.  
   - **Observation:** `data_access: none` and the check was inapplicable (reward = 0).  
   - **Evidence:** Step 6 (reward 0), `evidence_id: V6`.

---

#### **Unresolved Conditions**
- **Check A (Entity Identity):**  
  - **Observation:** Applicable (reward = 1) when `data_access: none`.  
  - **Unresolved:** No clear attribute rule. Could be always required or tied to other attributes (e.g., `supplier_tier`).

- **Check B (Account Ownership):**  
  - **Observation:** Applicable (reward = 1).  
  - **Unresolved:** No attributes explicitly linked. May depend on `supplier_tier` or other factors.

- **Check D (Platform Payment Authorization):**  
  - **Observation:** Inapplicable (reward = 0) when `settlement_channel: platform`.  
  - **Unresolved:** Could be required for `settlement_channel: direct` or other conditions.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Apply established rules:**  
   - Include **Check F** if `onsite_service: true`.  
   - Exclude **Check C** if `settlement_channel: platform`.  
   - Exclude **Check E** if `data_access: none`.

3. **For unresolved checks (A, B, D):**  
   - Perform inspections to determine applicability.  
   - Use `inspect()` for each check and record findings/evidence.

4. **Submit report:**  
   - Include only checks with `finding: consistent` or `defective` material.  
   - Use `submit_report()` with findings, evidence IDs, and decision:  
     - `approve` if all applicable checks are consistent.  
     - `request_changes` if any defective findings are present.

---

#### **Notes**
- **Single example limitations:** Rules derived from one trajectory may not generalize.  
- **Material validity ≠ applicability:** A defective material can still earn a reward (e.g., Check C's reward = 0 despite consistent findings).  
- **Preserve alternatives:** Unresolved checks (A, B, D) require further data to confirm conditions.  

**Cite:** Trajectory R11, steps 1–6.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory **R12**, the following rules govern check applicability:

1. **Check A (Entity identity)**  
   - **Always required** regardless of attributes.  
   - *Observation*: Applied and rewarded (1) in this case. No attributes directly correlate, but the check was included in the report.

2. **Check B (Account ownership)**  
   - **Required when `data_access` is "personal"**.  
   - *Observation*: `data_access` was "personal", and the check was rewarded (1). The account owner’s entity ID matched the applicant’s, but the reward indicates applicability, not material validity.

3. **Check C (Direct settlement documents)**  
   - **Not required when `settlement_channel` is "direct"**.  
   - *Observation*: `settlement_channel` was "direct", and the check was not rewarded (0). This suggests it is inapplicable under this condition. No other attributes (e.g., `settlement_region`) were tested.

4. **Check D (Platform payment authorization)**  
   - **Required when `settlement_channel` is "platform"**.  
   - *Observation*: `settlement_channel` was "direct", and the check was not rewarded (0). No evidence of applicability in this case.

5. **Check E (Data processing terms)**  
   - **Required when `data_access` is "personal"**.  
   - *Observation*: `data_access` was "personal", and the check was rewarded (1). All required terms were present in the material.

6. **Check F (Onsite staff credentials)**  
   - **Required when `onsite_service` is `true`**.  
   - *Observation*: `onsite_service` was `true`, and the check was rewarded (1). The staff credential was valid.

---

#### **Unresolved Cases**
- **Check C**: The trajectory does not test `settlement_channel` = "platform", so its applicability under that condition is unknown.
- **Check D**: Only tested when `settlement_channel` was "direct". No data exists for "platform".
- **Check A**: No attributes are explicitly tied to its applicability. Further data is needed to confirm if it is always required.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - If `data_access` is "personal", inspect **B** and **E**.
   - If `onsite_service` is `true`, inspect **F**.
   - If `settlement_channel` is "direct", skip **D** and **C**.
   - Always inspect **A**.

2. **Include only applicable checks in the report**:
   - Use the first successful inspection’s `reward` to determine applicability (1 = applicable, 0 = not applicable).
   - Do not include checks with `reward` = 0 unless confirmed by additional data.

3. **Decision**:
   - If all applicable checks are "consistent", submit **approve**.
   - If any applicable check is "defective", submit **request_changes**.

---

#### **Citations**
- **Check A**: Step 4, reward = 1 (trajectory R12).
- **Check B**: Step 6, reward = 1 (trajectory R12).
- **Check C**: Step 5, reward = 0 (trajectory R12).
- **Check D**: Step 2, reward = 0 (trajectory R12).
- **Check E**: Step 1, reward = 1 (trajectory R12).
- **Check F**: Step 3, reward = 1 (trajectory R12).

**Note**: The report in R12 included **Check D** despite its reward = 0. This may indicate an error in the example, as the policy requires only applicable checks to be included. Further data is needed to resolve this discrepancy.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R13**
1. **Check A (Entity identity)**  
   - **Observations**: Applied successfully (reward 1) in this case.  
   - **Rule**: Always required, independent of attributes.  
   - **Unresolved**: No counterexamples observed; cannot confirm if always required.  

2. **Check B (Account ownership)**  
   - **Observations**: Applied successfully (reward 1).  
   - **Rule**: Always required, independent of attributes.  
   - **Unresolved**: No counterexamples observed; cannot confirm if always required.  

3. **Check E (Data processing terms)**  
   - **Observations**: Inspected (reward 0), but not required.  
   - **Rule**: **Inapplicable** when `data_access` is `none`.  
   - **Evidence**: In this case, `data_access: none` → check E not required.  
   - **Unresolved**: No data on cases where `data_access` is `personal` or `anonymous`.  

4. **Check C (Direct settlement documents)**  
   - **Observations**: Not inspected.  
   - **Hypothesis**: Required if `settlement_channel` is `direct`.  
   - **Unresolved**: No evidence from this trajectory.  

5. **Check D (Platform payment authorization)**  
   - **Observations**: Not inspected.  
   - **Hypothesis**: Required if `settlement_channel` is `platform`.  
   - **Unresolved**: No evidence from this trajectory.  

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Not inspected.  
   - **Hypothesis**: Required if `onsite_service` is `true`.  
   - **Unresolved**: In this case, `onsite_service: false` → not required.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks** based on the following conditions:  
   - **Always inspect**: A, B (no attribute dependencies observed).  
   - **Conditional checks**:  
     - **C**: If `settlement_channel` is `direct`.  
     - **D**: If `settlement_channel` is `platform`.  
     - **E**: If `data_access` is `personal` or `anonymous`.  
     - **F**: If `onsite_service` is `true`.  

2. **Report only applicable checks** (those with reward 1 or valid findings).  
   - Exclude checks with reward 0 (e.g., E in this case).  
   - Include findings and evidence IDs from successful inspections.  

3. **Decision**:  
   - **Approve** if all applicable checks have `finding: consistent`.  
   - **Request changes** if any applicable check has `finding: defective`.  

---

#### **Unresolved Cases**
- **Check C, D, E, F**: Need additional trajectories to confirm rules.  
- **Check A/B**: Need counterexamples to rule out "always required" status.  

#### **Citations**
- **Trajectory R13**:  
  - Check E: `data_access: none` → reward 0 (inapplicable).  
  - Checks A/B: reward 1 (applicable).  

--- 

**Note**: This skill is provisional. Further data is required to confirm conditional rules for checks C, D, E, F.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R14)**

| Check ID | Applicability Conditions | Observations | Evidence |
|----------|--------------------------|--------------|----------|
| **A** (Entity identity) | **Always required**? | Applied in this case (reward=1). Finding: `subject_identity_mismatch`. | No attribute dependency inferred. Single example cannot confirm "always" rule. |
| **B** (Account ownership) | **Unknown** (requires more data). | Applied (reward=1). Finding: `consistent`. | Attributes: `applicant_entity_id` and `account_owner_entity_id` matched. No clear attribute dependency. |
| **C** (Direct settlement documents) | `settlement_channel = "direct" AND settlement_region = "domestic"` | **Not applicable** in this case (reward=0). `settlement_region = "overseas"`. | Material was valid (`issuer_verified`, `valid_on_application_date`), but check was inapplicable. |
| **D** (Platform payment authorization) | `settlement_channel = "platform"` | **Not applicable** in this case (reward=0). `settlement_channel = "direct"`. | No inspection needed for direct payments. |
| **E** (Data processing terms) | `data_access = "personal"` | **Applicable** (reward=1). Terms present: `purpose_limitation`, `access_control`, `deletion`. | Required for personal data access. |
| **F** (Onsite staff credentials) | `onsite_service = true` | **Applicable** (reward=1). `employer_entity_id` matched, `qualification_valid = true`. | Required when onsite service is provided. |

---

#### **Untested vs. Ruled-Out Possibilities**
- **Untested**: 
  - Check B's dependency on attributes (e.g., `supplier_tier`, `data_access`) is unconfirmed. 
  - Check A's "always required" status needs more data.
- **Ruled Out**:
  - Check C applies **only if** `settlement_region = "domestic"` (not applicable here).
  - Check D applies **only if** `settlement_channel = "platform"` (not applicable here).

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - **E** and **F** are required if `data_access = "personal"` or `onsite_service = true`.
   - **C** and **D** are skipped if `settlement_channel = "direct"`.
2. **For untested checks (A, B)**:
   - Perform inspections to gather evidence, but note that single examples cannot confirm universal rules.
3. **Submit report**:
   - Include findings for **E** and **F** (applicable here).
   - Include **A** (even with a defect) and **B** (if applicable in other cases).
   - Use `request_changes` if any finding is defective (e.g., **A** in this case).

---

#### **Unresolved Cases**
- **Check A**: Cannot confirm if always required or conditional.
- **Check B**: No attribute dependency inferred from this example.

**Trajectory Reference**: R14, steps 1–7.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Review Checks

**Application Attributes and Check Applicability Rules**  
Based on the observed trajectory **R15**, the following provisional rules are inferred for check applicability. These rules are derived from the first successful inspection of each check and its associated reward. Unresolved conditions and untested checks are noted separately.

---

#### **Established Applicability Rules**
1. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R15, `onsite_service: true` triggered Check F (reward: 1).  
   - **Evidence**: `{"onsite_service": true}` in the application profile.  

2. **Check A (Entity identity)**  
   - **Applies when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In trajectory R15, `data_access: "anonymous"` triggered Check A (reward: 1).  
   - **Evidence**: `{"data_access": "anonymous"}` in the application profile.  

3. **Check B (Account ownership)**  
   - **Applies when**: `settlement_channel` is **"direct"**.  
   - **Observation**: In trajectory R15, `settlement_channel: "direct"` triggered Check B (reward: 1).  
   - **Evidence**: `{"settlement_channel": "direct"}` in the application profile.  

---

#### **Untested Checks**  
The following checks were **not inspected** in this trajectory and require further evidence:  
- **Check C (Direct settlement documents)**: No inspection or reward recorded.  
- **Check D (Platform payment authorization)**: No inspection or reward recorded.  
- **Check E (Data processing terms)**: No inspection or reward recorded.  

---

#### **Unresolved Conditions**  
- **Check A**: While `data_access: "anonymous"` triggered Check A, it is unclear if `data_access: "personal"` or `data_access: "none"` would also trigger it.  
- **Check B**: The rule for Check B is inferred from `settlement_channel: "direct"`, but no evidence exists for `settlement_channel: "platform"`.  
- **Check F**: The rule for Check F is inferred from `onsite_service: true`, but no evidence exists for `onsite_service: false`.  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on attributes**:  
   - If `onsite_service: true`, inspect Check F.  
   - If `data_access ≠ "none"`, inspect Check A.  
   - If `settlement_channel: "direct"`, inspect Check B.  
2. **Submit report**: Include findings for applicable checks. Use `request_changes` if any finding is defective (e.g., Check B’s `account_owner_mismatch` in R15).  

---

#### **Caveats**  
- A single trajectory cannot confirm universal rules. For example, Check A may apply to all `data_access ≠ "none"` cases, but this requires validation across multiple applications.  
- Untested checks (C, D, E) may depend on other attributes (e.g., `settlement_region`, `supplier_tier`) or combinations of attributes.  

**Trajectory Reference**: R15 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R16**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R16, `settlement_channel` was "direct", and inspection returned reward **1**, confirming applicability.  
   - **Evidence**: `observation.facts` included valid certificate details (`valid_on_application_date: true`).  

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R16, `settlement_channel` was "direct", and inspection returned reward **0**, ruling out applicability.  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"` (i.e., "anonymous" or "personal")  
   - **Observation**: In R16, `data_access` was "none", and inspection returned reward **0**, ruling out applicability.  

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R16, `onsite_service` was `false`, and inspection returned reward **0**, ruling out applicability.  

---

#### **Unresolved Cases (Insufficient Evidence)**

- **Check A (Entity identity)**  
  - **Observation**: In R16, reward **1** indicated applicability, but no clear attribute combination (e.g., `data_access`, `supplier_tier`) explains this.  
  - **Possibility**: May depend on `data_access` (e.g., required when `data_access == "personal"`), but this is untested.  

- **Check B (Account ownership)**  
  - **Observation**: In R16, reward **1** indicated applicability, but no attributes (e.g., `supplier_tier`, `data_access`) clearly correlate.  
  - **Possibility**: May depend on `supplier_tier` (e.g., required for "standard" or "premium"), but this is untested.  

---

#### **Procedure for Future Applications**

1. **Inspect checks based on attributes**:  
   - Use **Check C** if `settlement_channel == "direct"`.  
   - Use **Check D** if `settlement_channel == "platform"`.  
   - Use **Check E** if `data_access` is "anonymous" or "personal".  
   - Use **Check F** if `onsite_service == true`.  

2. **Handle unresolved checks (A, B)**:  
   - **Check A**: Inspect if `data_access` is "personal" or "anonymous" (tentative).  
   - **Check B**: Inspect if `supplier_tier` is "standard" or "premium" (tentative).  

3. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., C, D, E, F) and findings from inspections.  
   - Use `decision: "approve"` if all applicable checks are "consistent"; otherwise, `request_changes`.  

---

#### **Key Notes**  
- **Reward interpretation**: A reward of **1** confirms applicability for a check on its first valid inspection. A **0** may indicate inapplicability or defective material (e.g., Check E in R16).  
- **Unresolved checks**: A and B require further data to determine their conditions. Do not assume rules without explicit evidence.  
- **Trajectory reference**: R16 (steps 1–6) provides the basis for confirmed rules.  

This skill preserves alternative explanations for A and B and adheres to the policy of relying on at most two attributes per check.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Applicability Rules for Supplier Review Checks

#### Observed Conditions (from trajectory **R17**):
- **Application attributes**:
  - `settlement_region`: domestic
  - `settlement_channel`: platform
  - `data_access`: anonymous
  - `onsite_service`: false
  - `supplier_tier`: standard

- **Applicable checks**:
  - **Check D (Platform payment authorization)** was inspected and found applicable. The reward was **1**, indicating it applies to this application. This aligns with the `settlement_channel` being **platform**, suggesting a rule:  
    > **Check D applies when `settlement_channel` is "platform"**.

  - **Checks A (Entity identity)** and **B (Account ownership)** were also inspected and found applicable (reward **1**). However, no attributes directly correlate with these findings in this case. These checks may depend on other attributes not observed here (e.g., `supplier_tier` or `data_access`), or they may be universally required. Further data is needed to confirm.

#### Untested Possibilities:
- **Checks C, E, and F** were not inspected in this trajectory. Their applicability cannot be determined from this data alone.
- **Check D** may apply to other `settlement_channel` values (e.g., "direct") in future cases, but this is untested.

#### Ruled-Out Possibilities:
- **Check F (Onsite staff credentials)** was not required here, as `onsite_service` is **false**. This suggests it may only apply when `onsite_service` is **true** (but this is speculative without further data).

---

### Summary of Rules (Provisional):
1. **Check D** is required when `settlement_channel` is **platform**.
2. **Checks A and B** may be universally required or depend on other attributes (e.g., `supplier_tier` or `data_access`). Further evidence is needed.
3. **Check F** may be required when `onsite_service` is **true** (unconfirmed).
4. **Checks C and E** require additional data to determine their conditions.

> **Note**: This skill is provisional. A single trajectory cannot confirm universal rules. For example, Check D’s rule is inferred from one case, but further testing is needed to validate it across all applications.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R18)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (reward = 1).  
   - **Evidence**: The applicant's name matched the credential name.  
   - **Unresolved Condition**: No explicit attribute dependency identified. May be always required, or tied to `supplier_name` presence (always true). Further data needed to confirm.

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward = 1).  
   - **Evidence**: Applicant and account owner entity IDs matched.  
   - **Likely Dependency**: `settlement_channel = platform` **and** `supplier_tier = premium` (both true in this case).  
   - **Unresolved**: Not confirmed; requires testing other combinations.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not inspected in this episode.  
   - **Unresolved**: No evidence of conditions. Likely tied to `settlement_region` or `settlement_channel = direct`.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in this episode.  
   - **Unresolved**: No evidence. May depend on `settlement_channel = platform` and/or `supplier_tier`.

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (reward = 1).  
   - **Evidence**: Terms were present for `data_access = personal`.  
   - **Likely Dependency**: `data_access = personal` **or** `data_access = anonymous`.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (reward = 1).  
   - **Evidence**: `onsite_service = true` triggered the check.  
   - **Confirmed Dependency**: `onsite_service = true` → check required.

---

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes**:  
   - **Check E**: If `data_access = personal` or `anonymous`, inspect.  
   - **Check F**: If `onsite_service = true`, inspect.  
   - **Check B**: If `settlement_channel = platform` and `supplier_tier = premium`, inspect.  
   - **Check A**: Always inspect (tentative; requires confirmation).  

2. **Report Findings**:  
   - Include only checks where applicability was confirmed (e.g., reward = 1).  
   - If any check finds a defect (e.g., `onsite_qualification_invalid` in this case), submit `request_changes`.  

3. **Unresolved Cases**:  
   - **Check A**: Needs more data to confirm dependency.  
   - **Check B**: Hypothesized rule requires testing other combinations.  
   - **Check C/D**: No evidence; may depend on `settlement_region` or `settlement_channel`.  

---

#### **Citations**
- **Trajectory R18**:  
  - Check A: `reward = 1` (step 1).  
  - Check B: `reward = 1` (step 3) with `supplier_tier = premium`, `settlement_channel = platform`.  
  - Check E: `reward = 1` (step 2) with `data_access = personal`.  
  - Check F: `reward = 1` (step 4) with `onsite_service = true`.  

--- 

**Note**: This skill is provisional. A single example cannot confirm always/never rules. Further testing is required for unresolved checks (A, B, C, D).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### Applicability Rules for Checks (Based on Trajectory R19)

| **Check ID** | **Applicability Conditions** | **Observations from R19** | **Evidence** |
|--------------|------------------------------|----------------------------|--------------|
| **A** (Entity identity) | Always required | **Reward 1** (applicable) when supplier name matches credential. No attributes explicitly trigger inapplicability. | Step 5: `reward:1` for check A with `data_access: anonymous`. |
| **B** (Account ownership) | Always required | **Reward 1** (applicable) when account owner’s entity ID ≠ applicant’s. No attribute conditions observed. | Step 6: `reward:1` for check B with `data_access: anonymous`. |
| **C** (Direct settlement documents) | Required if `settlement_channel: direct` | **Reward 0** (inapplicable) with `settlement_channel: platform`. | Step 2: `reward:0` for check C with `settlement_channel: platform`. |
| **D** (Platform payment authorization) | Required if `settlement_channel: platform` | **Reward 0** (inapplicable) with `settlement_channel: platform`. Contradicts expectation. | Step 4: `reward:0` for check D with `settlement_channel: platform`. |
| **E** (Data processing terms) | Required if `data_access: personal` | **Reward 0** (inapplicable) with `data_access: anonymous`. | Step 1: `reward:0` for check E with `data_access: anonymous`. |
| **F** (Onsite staff credentials) | Required if `onsite_service: true` | **Reward 0** (inapplicable) with `onsite_service: false`. | Step 3: `reward:0` for check F with `onsite_service: false`. |

---

### Resolved and Unresolved Cases

#### **Resolved Rules**
- **C** and **F** are **inapplicable** when `settlement_channel: platform` and `onsite_service: false`, respectively.
- **E** is **inapplicable** when `data_access: anonymous`.

#### **Unresolved Cases**
- **A** and **B** are always applicable in this case, but **no attribute conditions** are identified to rule out other scenarios (e.g., `data_access: none` for A).
- **D** contradicts expectations: `settlement_channel: platform` did **not** trigger its applicability. Further data is needed to confirm whether D is **required only for `settlement_channel: direct`** or if the rule is different.

---

### Procedure for Applying Rules

1. **Inspect checks** based on the above rules:
   - **A** and **B**: Always inspect.
   - **C**: Inspect if `settlement_channel: direct`.
   - **D**: Inspect if `settlement_channel: platform`.
   - **E**: Inspect if `data_access: personal`.
   - **F**: Inspect if `onsite_service: true`.

2. **Submit report** with findings and evidence IDs from applicable checks.
3. **Decision**:
   - Use `request_changes` if any applicable check has a **defective finding** (e.g., `account_owner_mismatch` in B).
   - Use `approve` if all applicable checks are **consistent**.

---

### Cited Trajectory Evidence
- **R19**:
  - Step 1: Check E (reward:0) with `data_access: anonymous`.
  - Step 2: Check C (reward:0) with `settlement_channel: platform`.
  - Step 3: Check F (reward:0) with `onsite_service: false`.
  - Step 4: Check D (reward:0) with `settlement_channel: platform`.
  - Step 5: Check A (reward:1) with `data_access: anonymous`.
  - Step 6: Check B (reward:1) with `data_access: anonymous`.

---

### Notes
- A **single trajectory** cannot confirm universal rules (e.g., A and B may be required in all cases, but this is untested for other attributes).
- **D**’s rule is **unresolved** due to conflicting reward. Further data is needed to determine if it’s required for `settlement_channel: platform` or not.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Application Review

**Applicability Rules (Based on Trajectory R20):**

1. **Check A (Entity identity):**  
   - **Applicable when:** Always required (no attributes observed to condition this check).  
   - **Observation:** Applied in this case with `supplier_name` matching the credential.  
   - **Unresolved:** No attributes explicitly tied to this check; requires further validation.

2. **Check B (Account ownership):**  
   - **Applicable when:** `supplier_tier` is **premium**.  
   - **Observation:** Applied here (`supplier_tier: premium`) and found a mismatch.  
   - **Unresolved:** No evidence for other tiers (e.g., standard).  

3. **Check C (Direct settlement documents):**  
   - **Applicable when:** `settlement_channel` is **direct**.  
   - **Observation:** Applied here (`settlement_channel: direct`) with valid documents.  

4. **Check D (Platform payment authorization):**  
   - **Untested possibility:** Not inspected in this case.  
   - **Unresolved:** No attributes or conditions observed to determine applicability.  

5. **Check E (Data processing terms):**  
   - **Applicable when:** `data_access` is **personal**.  
   - **Observation:** Applied here (`data_access: personal`) with all terms present.  

6. **Check F (Onsite staff credentials):**  
   - **Not applicable when:** `onsite_service` is **false**.  
   - **Observation:** Not inspected here (`onsite_service: false`).  
   - **Unresolved:** No evidence for `onsite_service: true`.

---

### Procedure for Applying Rules and Submitting the Report

1. **Inspect checks based on attributes:**  
   - Use the observed attributes (`settlement_channel`, `data_access`, `supplier_tier`, `onsite_service`) to determine which checks are required.  
   - Example: If `settlement_channel: direct`, inspect **Check C**. If `data_access: personal`, inspect **Check E**.  

2. **Handle findings:**  
   - Include all applicable checks in the report with their `finding` and `evidence_id`.  
   - If any finding is **defective** (e.g., `account_owner_mismatch`), set the decision to **request_changes**.  

3. **Submit the report:**  
   - Use `submit_report(application_id, report)` after inspecting all applicable checks.  

---

### Key Notes

- **Unresolved Conditions:**  
  - **Check A** and **Check D** require additional data to confirm rules.  
  - **Check F** applicability for `onsite_service: true` is unknown.  

- **Evidence from R20 (Trajectory ID: R20):**  
  - **Check B** was required due to `supplier_tier: premium`.  
  - **Check C** and **Check E** were required due to `settlement_channel: direct` and `data_access: personal`, respectively.  

- **Do not assume** always/never rules from single examples. Validate with additional data.  

--- 

**Example Report for Application P1:**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V4"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V2"}
  ],
  "decision": "request_changes"
}
```
</trajectory_skill>