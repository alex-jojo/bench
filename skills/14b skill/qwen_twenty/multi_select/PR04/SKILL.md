<trajectory_skill id="R01">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on R01 Trajectory)**

| Check | Applicability Rule | Evidence from R01 | Unresolved Cases |
|-------|---------------------|-------------------|------------------|
| **A: Entity identity** | **Unresolved** | Applied with reward 1, but no attribute correlation. | No attributes link to this check. Requires more data. |
| **B: Account ownership** | **Unresolved** | Applied with reward 1, but no attribute correlation. | No attributes link to this check. Requires more data. |
| **C: Direct settlement documents** | **`settlement_channel == "direct"`** | Applied with reward 1 (matches `settlement_channel: direct`). | Confirmed by reward 1 and attribute match. |
| **D: Platform payment authorization** | **`settlement_channel == "platform"`** | Not applied (reward 0), as `settlement_channel: direct`. | Confirmed by reward 0 and attribute mismatch. |
| **E: Data processing terms** | **`data_access == "personal"` or `"anonymous"`** | Applied with reward 1 (matches `data_access: personal`). | Only tested for `personal`; `anonymous` untested. |
| **F: Onsite staff credentials** | **`onsite_service == true`** | Not applied (reward 0), as `onsite_service: false`. | Confirmed by reward 0 and attribute mismatch. |

---

#### **Procedure for Applying Rules**

1. **Check C (Direct settlement documents):**  
   - **Condition:** `settlement_channel == "direct"`  
   - **Action:** Inspect if `settlement_channel` is direct.  
   - **Example:** In R01, `settlement_channel: direct` → Check C applied (reward 1).

2. **Check D (Platform payment authorization):**  
   - **Condition:** `settlement_channel == "platform"`  
   - **Action:** Skip if `settlement_channel` is not platform.  
   - **Example:** In R01, `settlement_channel: direct` → Check D not applied (reward 0).

3. **Check E (Data processing terms):**  
   - **Condition:** `data_access == "personal"` or `"anonymous"`  
   - **Action:** Inspect if `data_access` is personal or anonymous.  
   - **Example:** In R01, `data_access: personal` → Check E applied (reward 1).

4. **Check F (Onsite staff credentials):**  
   - **Condition:** `onsite_service == true`  
   - **Action:** Skip if `onsite_service` is false.  
   - **Example:** In R01, `onsite_service: false` → Check F not applied (reward 0).

5. **Checks A and B:**  
   - **Status:** No attribute correlation identified.  
   - **Action:** Apply unconditionally (requires confirmation with additional data).  
   - **Example:** In R01, both checks applied with reward 1, but no attribute link.

---

#### **Submission Decision Logic**
- **Approve** if all applicable checks are "consistent".  
- **Request changes** if any applicable check is "defective".  
- **Include only applicable checks** in the report (e.g., C, E in R01).

---

#### **Unresolved Cases**
- **Checks A and B:** No attributes correlate to their applicability.  
- **Check E:** Unconfirmed for `data_access == "anonymous"`.  
- **No evidence** for checks A/B being inapplicable (requires further testing).

---

#### **Citations**
- **R01 Trajectory:**  
  - Check C: `settlement_channel: direct` → reward 1.  
  - Check D: `settlement_channel: direct` → reward 0.  
  - Check E: `data_access: personal` → reward 1.  
  - Check F: `onsite_service: false` → reward 0.  
  - Checks A/B: Applied with reward 1, but no attribute link.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Review Policy

#### **Applicable Check Rules (Inferred from Trajectory R02)**

| **Check** | **Applicability Conditions** | **Observations** | **Evidence** |
|----------|-------------------------------|------------------|--------------|
| **A: Entity identity** | **Unresolved** (No attribute dependency identified) | Applied in this case, but no attribute pattern observed. | Requires further data to determine conditions. |
| **B: Account ownership** | **Unresolved** (No attribute dependency identified) | Applied in this case, but no attribute pattern observed. | Requires further data to determine conditions. |
| **C: Direct settlement documents** | **`settlement_channel == "direct"`** | Applied here (`settlement_channel = direct`). Reward = 1. | Confirmed via inspection (evidence `V1`). |
| **D: Platform payment authorization** | **Unresolved** (Not inspected in this case) | Not applied here (`settlement_channel = direct`). | Likely applies when `settlement_channel = platform`. |
| **E: Data processing terms** | **`data_access != "none"`** | Applied here (`data_access = anonymous`). Reward = 1. | Confirmed via inspection (evidence `V2`). |
| **F: Onsite staff credentials** | **`onsite_service == true`** | Not applied here (`onsite_service = false`). Reward = 0. | Confirmed via inspection (evidence `V3`). |

---

#### **Procedure for Applying Rules**

1. **Check C (Direct settlement documents):**  
   - **If** `settlement_channel == "direct"`, inspect **C**.  
   - **Else**, skip.  

2. **Check E (Data processing terms):**  
   - **If** `data_access != "none"` (i.e., `anonymous` or `personal`), inspect **E**.  
   - **Else**, skip.  

3. **Check F (Onsite staff credentials):**  
   - **If** `onsite_service == true`, inspect **F**.  
   - **Else**, skip.  

4. **Checks A and B:**  
   - **No attribute-based conditions identified** in this trajectory. Apply as required by policy (requires further data).  

5. **Check D (Platform payment authorization):**  
   - **Unresolved** in this case. Likely applies when `settlement_channel == "platform"`.  

---

#### **Unresolved Cases**

- **Checks A and B** require additional trajectories to determine their conditions.  
- **Check D** was not inspected in this case and needs further validation.  
- **No evidence** for checks dependent on `supplier_tier` or `settlement_region` in this trajectory.  

---

#### **Submission Logic**

- Include **all applicable checks** (based on the above rules).  
- If any check has a **defective finding** (e.g., `E: data_terms_missing`), submit **`request_changes`**.  
- Use **evidence IDs** from inspections (e.g., `V1`, `V2`) in the report.  

---

#### **Citations**

- **Check C:** Trajectory R02, step 1 (reward = 1).  
- **Check E:** Trajectory R02, step 2 (reward = 1).  
- **Check F:** Trajectory R02, step 3 (reward = 0).  

This skill is provisional and must be refined with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R03** and observations, the following rules are provisionally inferred for each check:

1. **Check A (Entity identity)**  
   - **Observation**: Applied and rewarded `1` in this case.  
   - **Rule**: Likely **always required** (no attribute dependency observed).  
   - **Unresolved**: No attributes directly link to this check in the provided data. Further evidence is needed to confirm if it depends on attributes like `onsite_service` (true in this case).  

2. **Check C (Direct settlement documents)**  
   - **Observation**: Rewarded `0` (inapplicable) when `settlement_channel` was `platform`.  
   - **Rule**: **Required only if `settlement_channel` is `direct`**.  
   - **Evidence**: Trajectory R03 (step 3).  

3. **Check E (Data processing terms)**  
   - **Observation**: Rewarded `1` (applicable) when `data_access` was `personal`.  
   - **Rule**: **Required if `data_access` is `personal`**.  
   - **Evidence**: Trajectory R03 (step 1).  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved**: No evidence to determine dependency. May be required if `settlement_channel` is `platform`, but this is speculative.  

5. **Check B (Account ownership)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved**: No evidence to determine dependency. Could relate to `supplier_tier` (e.g., `premium`), but this is unconfirmed.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved**: May be required if `onsite_service` is `true` (as in this case), but no evidence exists.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attribute conditions**:  
   - If `data_access` is `personal`, inspect **Check E**.  
   - If `settlement_channel` is `direct`, inspect **Check C**.  
   - For all applications, inspect **Check A** (tentatively always required).  

2. **Ignore checks with no attribute dependency**:  
   - **Check D**, **B**, and **F** require further data to confirm rules. Do not assume applicability without evidence.  

3. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., **A**, **C**, **E** in this case).  
   - Use findings and evidence IDs from inspections.  
   - Decide `approve` if all applicable checks are consistent; otherwise, `request_changes`.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed.  
- **Check D, B, F**: No evidence in this trajectory to determine rules.  
- **Check C**: Confirmed rule (`settlement_channel` = `direct`), but no evidence for `platform` cases.  

**Cite**: Trajectory R03 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R04)**
1. **Check B (Account ownership):**  
   - **Applicable** when `onsite_service` is **true**.  
   - Observed in this case: `onsite_service: true` → Check B was required (reward = 1).  
   - **Unresolved:** No evidence for conditions when `onsite_service: false`.

2. **Check C (Direct settlement documents):**  
   - **Not applicable** when `settlement_channel` is **direct**.  
   - Observed in this case: `settlement_channel: direct` → Check C was inapplicable (reward = 0).  
   - **Unresolved:** No evidence for conditions when `settlement_channel: platform`.

3. **Check E (Data processing terms):**  
   - **Applicable** when `data_access` is **anonymous** or **personal**.  
   - Observed in this case: `data_access: anonymous` → Check E was required (reward = 1).  
   - **Unresolved:** No evidence for `data_access: none`.

4. **Check F (Onsite staff credentials):**  
   - **Unresolved:** Not inspected in this trajectory.  
   - **Hypothesis:** May be required when `onsite_service: true` (as in this case), but no evidence from this example.

5. **Checks A, D:**  
   - **Unresolved:** No inspections or rewards observed for these checks in this trajectory.  
   - **Hypothesis:** May depend on attributes like `supplier_tier` or `settlement_region`, but no data to confirm.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes:**  
   - If `onsite_service: true`, inspect **Check B** and possibly **Check F**.  
   - If `settlement_channel: platform`, inspect **Check C**.  
   - If `data_access: anonymous` or `personal`, inspect **Check E**.  

2. **Report findings:**  
   - Include only checks with **reward = 1** (applicable) or **defective findings**.  
   - Use `request_changes` if any applicable check has a **defective finding** (e.g., Check B’s `account_owner_mismatch`).  

3. **Reserve calls for untested checks:**  
   - If `settlement_channel: platform` or `data_access: none`, inspect additional checks as needed.  

---

#### **Unresolved Cases**
- **Check A:** No evidence of applicability conditions.  
- **Check D:** No evidence of applicability conditions.  
- **Check F:** No evidence of applicability conditions.  
- **Check C:** Only confirmed inapplicable for `settlement_channel: direct`.  
- **Check E:** Only confirmed applicable for `data_access: anonymous`.  

**Cite:** Trajectory R04 (steps 1–4).  
**Note:** A single example cannot establish always/never rules. Revisit with additional data.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Review

#### Applicability Rules for Each Check
Based on the observed trajectory (R05), the following conditions govern check applicability. **Unresolved cases** are noted where evidence is insufficient to determine a rule.

---

**A. Entity identity**  
- **Observation**: Applied (reward 1) in this case.  
- **Unresolved**: No attributes directly link to this check. May depend on unknown factors or always apply.  
- **Action**: Inspect if no clear rule is identified.

**B. Account ownership**  
- **Observation**: Applied (reward 1) with `supplier_tier: standard`.  
- **Unresolved**: No attributes explicitly tie to this check. May depend on `supplier_tier` or other unobserved factors.  
- **Action**: Inspect if `supplier_tier` is standard or unresolved.

**C. Direct settlement documents**  
- **Observation**: Not applied (reward 0) with `settlement_channel: platform`.  
- **Rule**: **Applies only when `settlement_channel: direct`**.  
- **Action**: Skip if `settlement_channel: platform`.

**D. Platform payment authorization**  
- **Observation**: Applied (reward 1) with `settlement_channel: platform`.  
- **Rule**: **Applies only when `settlement_channel: platform`**.  
- **Action**: Inspect if `settlement_channel: platform`.

**E. Data processing terms**  
- **Observation**: Applied (reward 1) with `data_access: anonymous`.  
- **Rule**: **Applies when `data_access: anonymous` or `data_access: personal`**.  
- **Action**: Inspect if `data_access: anonymous` or `personal`.

**F. Onsite staff credentials**  
- **Observation**: Not applied (reward 0) with `onsite_service: false`.  
- **Rule**: **Applies only when `onsite_service: true`**.  
- **Action**: Skip if `onsite_service: false`.

---

#### Procedure for Applying Rules
1. **Identify attributes** of the current application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Apply checks** based on the above rules:  
   - **C**: Skip if `settlement_channel: platform`.  
   - **D**: Inspect if `settlement_channel: platform`.  
   - **E**: Inspect if `data_access: anonymous` or `personal`.  
   - **F**: Skip if `onsite_service: false`.  
   - **A** and **B**: Inspect unless a rule is confirmed (see unresolved notes).  
3. **Submit report** with findings and evidence IDs for all applicable checks.  
4. **Decision**:  
   - **Approve** if all findings are "consistent".  
   - **Request changes** if any finding is defective (e.g., `account_owner_mismatch`).

---

#### Notes
- **Unresolved cases**: A and B require further data to confirm rules.  
- **Example evidence**: In R05, Check B was applied with `supplier_tier: standard`, but no attribute explicitly triggers it.  
- **Material validity**: A defective finding (e.g., `account_owner_mismatch`) does not negate applicability (reward 1 still applies).  

This skill is grounded in trajectory R05 and adheres to the policy constraints. Unresolved conditions should be validated with additional data.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review

#### Applicability Rules Derived from Trajectory R06
1. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Evidence**: In R06, `settlement_channel == "direct"` and the check was **not** applicable (reward 0). This implies the check applies only when the channel is "platform".

2. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Evidence**: In R06, `settlement_channel == "direct"` and the check was **not** applicable (reward 0). This aligns with the check being required only for platform payments.

3. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access != "none"` (i.e., "anonymous" or "personal")  
   - **Evidence**: In R06, `data_access == "none"` and the check was **not** applicable (reward 0). This suggests the check is required only when data access is non-nil.

4. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Evidence**: In R06, `onsite_service == false` and the check was **not** applicable (reward 0). This indicates the check applies only when onsite service is required.

5. **Check A (Entity identity) and B (Account ownership)**  
   - **Unresolved**: No definitive pattern is evident from R06. Both checks were applicable (reward 1 for A, reward 1 for B) despite `data_access == "none"` and `onsite_service == false`. Further data is needed to determine their dependency on attributes.

---

#### Procedure for Applying Rules
1. **Inspect checks based on attributes**:  
   - **Check C & D**: Inspect only if `settlement_channel == "platform"`.  
   - **Check E**: Inspect only if `data_access != "none"`.  
   - **Check F**: Inspect only if `onsite_service == true`.  
   - **Check A & B**: Inspect unconditionally (no attribute dependency identified in this data).

2. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` if all applicable checks are "consistent"; use `request_changes` if any finding is defective.  

---

#### Notes
- **Unresolved conditions**: Check A and B may depend on other attributes (e.g., `supplier_tier`), but this trajectory does not clarify their rules.  
- **Limitations**: This skill is provisional and derived from a single trajectory. Additional data is required to confirm or refine these rules.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Supplier Application Review Policy (Based on Trajectory R07)

#### **Applicability Rules (Observed Conditions)**

1. **Check A (Entity identity)**  
   - **Observed**: Applied when `supplier_name` matches `credential_name`.  
   - **Attributes**: No explicit dependency on public attributes (only entity name match).  
   - **Unresolved**: No evidence of attribute dependency. May be universally required or conditional on `supplier_tier` (premium in this case).  

2. **Check B (Account ownership)**  
   - **Observed**: Applied when `applicant_entity_id` matches `account_owner_entity_id`.  
   - **Attributes**: No explicit dependency on public attributes (only entity ID match).  
   - **Unresolved**: No evidence of attribute dependency. May be universally required or conditional on `data_access` (anonymous in this case).  

3. **Check C (Direct settlement documents)**  
   - **Unobserved**: Not inspected in this trajectory.  
   - **Unresolved**: Cannot determine conditions. Likely tied to `settlement_region` or `settlement_channel`, but no evidence.  

4. **Check D (Platform payment authorization)**  
   - **Observed**: Applied when `settlement_channel` is `platform`.  
   - **Attributes**: **Definite dependency**: `settlement_channel == "platform"`.  
   - **Evidence**: Reward = 1 in this case. No conflicting examples.  

5. **Check E (Data processing terms)**  
   - **Observed**: Applied when `data_access` is `anonymous` and terms are present.  
   - **Attributes**: **Likely dependency**: `data_access != "none"`.  
   - **Unresolved**: No evidence for `data_access == "personal"` or other tiers.  

6. **Check F (Onsite staff credentials)**  
   - **Unobserved**: Not inspected in this trajectory.  
   - **Unresolved**: Likely tied to `onsite_service == true`, but no evidence.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attribute triggers**:  
   - Always inspect **Check D** if `settlement_channel == "platform"`.  
   - Inspect **Check E** if `data_access != "none"`.  
   - Inspect **Check A** and **B** if entity identity/ownership verification is required (no clear attribute rule).  

2. **Submit report**:  
   - Include only checks with observed applicability (e.g., D, E, A, B in this case).  
   - Use findings and evidence IDs from inspections.  
   - **Decision**: `approve` if all applicable checks are "consistent"; otherwise, `request_changes`.  

---

#### **Unresolved Cases**
- **Check C and F**: No evidence of applicability conditions.  
- **Check A/B**: No attribute-based rules confirmed; may be universally required.  
- **Check E**: Hypothesized dependency on `data_access != "none"` needs confirmation.  

**Cite**: Trajectory R07, steps 1–5 (checks A, B, D, E). No other trajectories provided.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Inferred from Trajectory R08**
1. **Check F (Onsite staff credentials)** is **required when `onsite_service` is true**.  
   - Observed in trajectory R08: `onsite_service: true` → Check F was inspected and marked "consistent".  
   - **Evidence**: Step 2, `observation.facts` confirmed valid onsite staff credentials.  
   - **Unresolved**: No evidence yet for when `onsite_service: false` (e.g., whether Check F is skipped or still required).

2. **Check A (Entity identity)** and **Check B (Account ownership)** were applied in this case, but their conditions are **not yet determined** due to limited data.  
   - **Observation**: Both checks passed (`finding: consistent`) even though `data_access: none`, suggesting they may not depend on this attribute.  
   - **Unresolved**: No other trajectories to distinguish their dependency on attributes like `supplier_tier` or `settlement_region`.

3. **Checks C, D, E** were not inspected in this trajectory.  
   - **Unresolved**: No evidence to infer their conditions. For example:  
     - **Check C** (Direct settlement documents) might depend on `settlement_channel: direct`, but this was not tested.  
     - **Check D** (Platform payment authorization) might depend on `settlement_channel: platform`, but this was not tested.  
     - **Check E** (Data processing terms) might depend on `data_access: personal` or `anonymous`, but this was not tested.

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service: true`. Use `inspect(P1, F)` and include the result in the report.  
2. **Inspect Checks A and B** regardless of attributes (current evidence does not rule out their applicability).  
3. **Do not inspect Checks C, D, E** in this case, as no conditions are confirmed.  
4. **Submit the report** with findings for applicable checks. If all inspected checks are "consistent", decide `approve`.  

#### **Unresolved Cases**
- **Check A/B**: Need additional trajectories to determine if they depend on `supplier_tier: premium` or other attributes.  
- **Checks C/D/E**: Require testing in other scenarios (e.g., `settlement_channel: platform`, `data_access: personal`) to infer their conditions.  

#### **Citations**
- Trajectory R08, steps 1–4: Confirmed Check F's applicability when `onsite_service: true`.  
- No other trajectories provided for other checks.  

This skill is provisional and must be refined with further data.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Review Checks

**Observed Applicability Rules (from R09, T15):**

1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
   - *Evidence*: In R09, `settlement_channel: direct` → Check C was inspected with reward **1** (applicable).  
   - *Unconfirmed*: No other examples yet to confirm this rule is universal.

2. **Check F (Onsite staff credentials)** does **not apply** when `onsite_service` is **false**.  
   - *Evidence*: In R09, `onsite_service: false` → Check F was inspected with reward **0** (inapplicable).  
   - *Unconfirmed*: No evidence yet for cases where `onsite_service: true`.

---

**Untested Possibilities (No evidence in R09):**

- **Check A (Entity identity)**: No rule inferred.  
  - *Unconfirmed*: No correlation between `supplier_name` or other attributes and Check A’s applicability.  
- **Check B (Account ownership)**: No rule inferred.  
  - *Unconfirmed*: No correlation between `settlement_region`, `supplier_tier`, or other attributes and Check B’s applicability.  
- **Check D (Platform payment authorization)**: Not inspected in R09.  
  - *Unconfirmed*: No data to determine conditions.  
- **Check E (Data processing terms)**: Not inspected in R09.  
  - *Unconfirmed*: No data to determine conditions.  

---

**Key Constraints:**

- A single example **cannot establish** an *always* or *never* rule.  
- **Check C** and **Check F** show tentative rules based on `settlement_channel` and `onsite_service`, but require more data to confirm.  
- **Alternative explanations** remain possible (e.g., Check F might apply under other conditions if `onsite_service: true` is not tested).  

**Next Steps for Validation:**  
Test Check F on applications with `onsite_service: true` to confirm its applicability. Test Check A/B/D/E with varied attributes to infer their rules.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

**Applicability Rules for Checks (Based on Trajectory R10):**

#### **Check A: Entity Identity**
- **Observations**: Applicable (reward=1) when `data_access` is **anonymous** (as in R10).
- **Hypothesis**: Required when `data_access` is **not "none"** (i.e., anonymous or personal).  
- **Unresolved**: No other examples to confirm dependency on `data_access` or other attributes.

#### **Check B: Account Ownership**
- **Observations**: Applicable (reward=1) when `data_access` is **anonymous** and `supplier_tier` is **standard** (as in R10).  
- **Hypothesis**: Required when `data_access` is **not "none"** and `supplier_tier` is **standard**.  
- **Unresolved**: No evidence for other combinations (e.g., premium tier, personal data access).

#### **Check C: Direct Settlement Documents**
- **Observations**: Inapplicable (reward=0) when `settlement_channel` is **platform** (as in R10).  
- **Rule**: Required **only when** `settlement_channel` is **direct**.  
- **Confirmed**: Settlement channel directly determines applicability.

#### **Check D: Platform Payment Authorization**
- **Observations**: Inapplicable (reward=0) when `settlement_region` is **domestic** and `settlement_channel` is **platform** (as in R10).  
- **Hypothesis**: Required when `settlement_channel` is **platform** **and** `settlement_region` is **overseas**.  
- **Unresolved**: No examples for overseas settlement region to confirm.

#### **Check E: Data Processing Terms**
- **Observations**: Applicable (reward=1) when `data_access` is **anonymous** (as in R10).  
- **Rule**: Required when `data_access` is **not "none"** (i.e., anonymous or personal).  
- **Confirmed**: Direct dependency on `data_access`.

#### **Check F: Onsite Staff Credentials**
- **Observations**: Inapplicable (reward=0) when `onsite_service` is **false** (as in R10).  
- **Rule**: Required **only when** `onsite_service` is **true**.  
- **Confirmed**: Direct dependency on `onsite_service`.

---

### **Procedure for Applying Rules**
1. **Identify attributes** of the application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.
2. **Select applicable checks** based on the above rules.
3. **Inspect** each applicable check using the `inspect` tool, recording `finding` and `evidence_id`.
4. **Submit report** with all applicable checks and their findings. Use `approve` if all findings are consistent; `request_changes` if any finding is defective.

---

### **Unresolved Cases**
- **Check A & B**: Dependency on `data_access` and `supplier_tier` is inferred from one example; more data needed.
- **Check D**: Hypothesized rule (platform + overseas) not confirmed due to lack of overseas examples.
- **Check B**: No evidence for `supplier_tier = premium` or `data_access = personal`.

---

### **Example Application**
For an application with:
- `settlement_channel = direct` → **Check C** is required.
- `data_access = personal` → **Check E** is required.
- `onsite_service = true` → **Check F** is required.

**Report**: Include checks C, E, F (if applicable), and submit with findings.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observations (Trajectory R11)**

1. **Check F (Onsite Staff Credentials)**  
   - **Observation**: Applicable when `onsite_service` is **true**.  
   - **Evidence**: In this case, `onsite_service: true` (from the application profile). The check was inspected and rewarded (1), indicating it applies under this condition.  
   - **Unresolved**: No other conditions (e.g., `supplier_tier` or `data_access`) were tested for this check.

2. **Check A (Entity Identity)**  
   - **Observation**: Applicable in this case (reward 1).  
   - **Unresolved**: The rule is unclear. The public attributes (e.g., `supplier_name`, `supplier_tier`) do not directly map to the material facts (e.g., `credential_name`). This may depend on a hidden attribute or a fixed requirement.

3. **Check B (Account Ownership)**  
   - **Observation**: Applicable in this case (reward 1).  
   - **Unresolved**: The rule is unclear. The public attributes do not include `applicant_entity_id` or `account_owner_entity_id`, which were used in the inspection. This may indicate a fixed requirement or a dependency on unobserved attributes.

4. **Checks C, D, E**  
   - **Untested**: Not inspected in this trajectory. No evidence for applicability rules.

---

#### **Untested Possibilities vs. Ruled-Out Cases**

- **Untested**:  
  - Whether checks A/B depend on `supplier_tier: premium` (as in this case).  
  - Whether checks C/D/E depend on `settlement_region` or `data_access`.  

- **Ruled Out**:  
  - No evidence that checks A/B are conditional on `settlement_channel` or `data_access`.  
  - No evidence that checks C/D/E are required when `onsite_service: false`.

---

#### **Procedure for Future Applications**

1. **Inspect Check F** if `onsite_service: true`.  
   - Use `inspect(application_id, "F")` and include findings in the report.  

2. **Inspect Checks A and B** regardless of public attributes (as they were applicable in this case).  
   - Note: This may be a fixed requirement or depend on unobserved attributes.  

3. **Skip Checks C, D, E** unless new evidence suggests their applicability (e.g., `settlement_region: overseas` or `data_access: personal`).  

4. **Submit Report** with only applicable checks (e.g., A, B, F here) and a `request_changes` decision if any finding is defective (e.g., F's `onsite_qualification_invalid`).  

---

#### **Limitations**  
- Only one trajectory is available; rules for A/B/C/D/E remain unresolved.  
- No evidence of interactions between attributes (e.g., `supplier_tier` + `onsite_service`).  
- Material validity (e.g., `qualification_valid: false`) does not affect applicability (only findings).  

**Cite**: Trajectory R11, steps 1–3.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

**Applicability Rules (based on observed trajectory R12):**

1. **Check C (Direct settlement documents):**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In R12, `settlement_channel` was `direct`, and the check was applied (`reward=1`).  
   - **Evidence ID:** `V3` (from step 3).

2. **Check E (Data processing terms):**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** In R12, `data_access` was `personal`, and the check was applied (`reward=1`).  
   - **Evidence ID:** `V1` (from step 1).

3. **Check F (Onsite staff credentials):**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R12, `onsite_service` was `true`, and the check was applied (`reward=1`).  
   - **Evidence ID:** `V2` (from step 2).

4. **Check A (Entity identity), B (Account ownership), D (Platform payment authorization):**  
   - **Unresolved conditions:** No clear dependency on attributes was observed in this trajectory.  
   - **Alternative explanations:**  
     - **Check A** might always apply (e.g., for identity verification), but this cannot be confirmed with one example.  
     - **Check B** may depend on `supplier_tier` (e.g., `premium` in R12), but this is speculative.  
     - **Check D** may apply when `settlement_channel` is `platform`, but no such case was observed here.

---

### Procedure for Applying Rules

1. **Inspect checks based on attributes:**  
   - For **Check C**, inspect if `settlement_channel` is `direct`.  
   - For **Check E**, inspect if `data_access` is `personal`.  
   - For **Check F**, inspect if `onsite_service` is `true`.  

2. **Handle unresolved checks (A, B, D):**  
   - **Check A:** Inspect if required by policy (e.g., always required).  
   - **Check B:** Inspect if `supplier_tier` is `premium` (tentative).  
   - **Check D:** Inspect if `settlement_channel` is `platform` (tentative).  

3. **Submit report:**  
   - Include all checks with findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid` in R12).  

---

### Notes

- **Unconfirmed rules:** A, B, D require additional data to determine dependencies.  
- **Defect handling:** A defective finding (e.g., `onsite_qualification_invalid`) does not negate the requirement to inspect all applicable checks.  
- **Budget constraint:** Use ≤12 tool calls, including submission.  

**Cited Trajectory:** R12 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Review Application

#### **Applicability Rules from Observed Trajectory (ID: R13)**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In this case, `settlement_channel` was "platform", and the inspection returned `reward=1` (indicating applicability). The evidence showed `authorized_entity_id` matched the applicant’s entity ID and a verified signature.  
   - **Conclusion**: This check is **required** for applications with `settlement_channel: platform`.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: `data_access` was "personal" in this application, and the inspection returned `reward=1`. The evidence confirmed all required terms (`purpose_limitation`, `access_control`, `deletion`) were present.  
   - **Conclusion**: This check is **required** for applications with `data_access: personal`.

3. **Check A (Entity identity)**  
   - **Observation**: The check was performed, returned `reward=1`, and the evidence showed a match between `applicant_name` and `credential_name`. However, `supplier_name` (not a public attribute) was used in the check.  
   - **Conclusion**: **Unresolved**. The policy requires checks to depend on the five public attributes, but `supplier_name` is not one of them. This may indicate a rule based on `supplier_tier` or another attribute, but insufficient data exists to confirm.

4. **Checks B, C, F**  
   - **Observation**: These checks were **not inspected** in this trajectory. No evidence exists to determine their applicability conditions.  
   - **Conclusion**: **Unresolved**. Requires further data to infer rules.

---

#### **Procedure for Applying Rules**
1. **Identify public attributes** of the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Apply observed rules**:  
   - If `settlement_channel: platform`, **inspect Check D**.  
   - If `data_access: personal`, **inspect Check E**.  
   - For other checks (A, B, C, F), **no rules are confirmed** based on this trajectory alone.

3. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., D and E in this case).  
   - If any applicable check has a **defective finding**, submit `request_changes`.  
   - If all applicable checks are consistent, submit `approve`.

---

#### **Unresolved Cases**
- **Check A**: Depends on `supplier_name`, which is not a public attribute. Cannot confirm a rule.  
- **Checks B, C, F**: No observations in this trajectory. Need additional data to infer conditions.  

#### **Citations**
- Trajectory ID: **R13**  
- Step 1: Check D inspected (`settlement_channel: platform`, reward=1).  
- Step 2: Check A inspected (supplier_name match, reward=1).  
- Step 3: Check E inspected (`data_access: personal`, reward=1).  

This skill is provisional and must be refined with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Review Policy

#### Applicability Rules Derived from Trajectory R14

**Check D (Platform payment authorization)**  
- **Applies when**: `settlement_channel == "platform"`  
- **Observation**: In this case, `settlement_channel` is "platform", and the check was applied (reward=1). The evidence shows a valid authorization match.  
- **Unresolved**: No other examples to confirm if this rule holds universally.  

**Check F (Onsite staff credentials)**  
- **Applies when**: `onsite_service == true`  
- **Observation**: `onsite_service` is true here, and the check was applied (reward=1). The evidence confirms valid credentials.  
- **Unresolved**: No counterexamples to confirm this rule.  

**Check E (Data processing terms)**  
- **Applies when**: `data_access == "personal"`  
- **Observation**: `data_access` is "personal", and the check was applied (reward=1). The evidence shows all required terms are present.  
- **Unresolved**: No data to confirm if this rule applies to "anonymous" or "none" access.  

**Check B (Account ownership)**  
- **Applies when**: Always required?  
- **Observation**: Applied (reward=1), but the finding was "account_owner_mismatch". No attributes directly link to this check.  
- **Unresolved**: Cannot confirm if this check is always required or depends on attributes like `supplier_tier` or `settlement_region`.  

**Check A (Entity identity)**  
- **Applies when**: Always required?  
- **Observation**: Applied (reward=1), with a "consistent" finding. No attributes directly link to this check.  
- **Unresolved**: Cannot confirm if this check is always required or depends on attributes like `supplier_name` or `data_access`.  

**Check C (Direct settlement documents)**  
- **Unresolved**: Not inspected in this trajectory. No evidence to determine applicability.  

---

#### Procedure for Applying Rules  
1. **Inspect checks based on attributes**:  
   - If `settlement_channel == "platform"`, inspect **D**.  
   - If `onsite_service == true`, inspect **F**.  
   - If `data_access == "personal"`, inspect **E**.  
2. **Always inspect checks A and B** (due to observed applicability in this case).  
3. **Do not inspect C** unless `settlement_region == "domestic"` and `settlement_channel == "direct"` (unconfirmed).  

#### Report Submission  
- Include findings for all applicable checks (A, B, D, E, F).  
- If any finding is defective (e.g., B's "account_owner_mismatch"), submit `request_changes`.  
- Use evidence IDs from inspections (e.g., `V1` for D, `V5` for B).  

#### Unresolved Cases  
- **Check C**: No evidence to determine conditions for applicability.  
- **Checks A and B**: No attribute-based rules confirmed; may be always required or depend on unobserved conditions.  

---  
**Cited Trajectory**: R14 (steps 1–6).  
**Unresolved**: Rules for A, B, and C require further data.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Review Policy

#### **Established Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R15, `settlement_channel: direct` triggered inspection of Check C, which validated document details. Reward = 1.  
   - **Evidence**: `observation.facts` confirmed valid certificate number, issuer verification, and validity on application date.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In trajectory R15, `data_access: personal` required Check E. Reward = 1.  
   - **Evidence**: `observation.facts` confirmed presence of purpose limitation, access control, and deletion terms.  

---

#### **Unresolved Conditions**
- **Check A (Entity identity)**:  
  - **Observed**: Applied in R15 (`supplier_name` matched `credential_name`).  
  - **Unresolved**: No attribute correlation identified (e.g., `onsite_service: true` or `supplier_tier: standard`). Requires more data to determine dependency.  

- **Check B (Account ownership)**:  
  - **Observed**: Applied in R15 (`applicant_entity_id` matched `account_owner_entity_id`).  
  - **Unresolved**: No attribute correlation identified (e.g., `supplier_tier` or `data_access`).  

- **Check D (Platform payment authorization)**:  
  - **Unobserved**: Not inspected in R15. No evidence of conditions (e.g., `settlement_channel: platform` or `supplier_tier: premium`).  

- **Check F (Onsite staff credentials)**:  
  - **Unobserved**: Not inspected in R15. Application had `onsite_service: true`, but no rule inferred.  

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - Always inspect **Check C** if `settlement_channel: direct`.  
   - Always inspect **Check E** if `data_access: personal`.  
   - For unresolved checks (A, B, D, F), inspect if triggered by additional attributes (e.g., `onsite_service: true` for F, or `supplier_tier: premium` for D).  

2. **Report only applicable checks**:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `approve` if all applicable checks are consistent; otherwise, `request_changes`.  

3. **Preserve alternatives**:  
   - A single trajectory cannot confirm rules for A, B, D, F. Revisit with more data.  

---

#### **Citations**
- Trajectory R15, steps 1–4: Confirmed rules for **C** and **E**.  
- Trajectory R15, steps 3 and 2: Unresolved conditions for **A** and **B**.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on R16 Trajectory)**

1. **Check A (Entity identity)**  
   - **Observations**: Applied when `supplier_tier` is **premium** (as in R16).  
   - **Evidence**: Reward `1` for first inspection of A in R16 (supplier_tier: premium).  
   - **Unresolved**: Not tested for `supplier_tier: standard`.  
   - **Possibility**: Required if `supplier_tier` is **premium**.  

2. **Check B (Account ownership)**  
   - **Observations**: Applied when `supplier_tier` is **premium** (R16).  
   - **Evidence**: Reward `1` for first inspection of B in R16 (supplier_tier: premium).  
   - **Unresolved**: Not tested for `supplier_tier: standard`.  
   - **Possibility**: Required if `supplier_tier` is **premium**.  

3. **Check C (Direct settlement documents)**  
   - **Observations**: Not inspected in R16 (settlement_channel: platform).  
   - **Evidence**: No reward or inspection recorded.  
   - **Unresolved**: Not tested.  
   - **Possibility**: May apply if `settlement_channel` is **direct** (not tested).  

4. **Check D (Platform payment authorization)**  
   - **Observations**: Not inspected in R16 (settlement_channel: platform).  
   - **Evidence**: No reward or inspection recorded.  
   - **Unresolved**: Not tested.  
   - **Possibility**: May apply if `settlement_channel` is **platform** (not tested).  

5. **Check E (Data processing terms)**  
   - **Observations**: Applied when `data_access` is **anonymous** (R16).  
   - **Evidence**: Reward `1` for first inspection of E in R16 (data_access: anonymous).  
   - **Unresolved**: Not tested for `data_access: personal` or `none`.  
   - **Possibility**: Required if `data_access` is **anonymous** or **personal**.  

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Not inspected in R16 (`onsite_service: false`).  
   - **Evidence**: No reward or inspection recorded.  
   - **Unresolved**: Not tested.  
   - **Possibility**: May apply if `onsite_service` is **true** (not tested).  

---

#### **Procedure for Applying Rules**
1. **Identify Public Attributes**: Use `supplier_tier`, `settlement_channel`, `data_access`, `onsite_service`, and `settlement_region` from the application profile.  
2. **Map Checks to Attributes**:  
   - **A & B**: Apply if `supplier_tier` is **premium**.  
   - **E**: Apply if `data_access` is **anonymous** or **personal**.  
   - **C**: Apply if `settlement_channel` is **direct**.  
   - **D**: Apply if `settlement_channel` is **platform**.  
   - **F**: Apply if `onsite_service` is **true**.  
3. **Inspect and Report**:  
   - For each applicable check, call `inspect(application_id, check_id)`.  
   - Submit a report with findings and evidence IDs.  
   - Use `submit_report` with `decision: approve` if all findings are **consistent**; otherwise, `request_changes`.  

---

#### **Unresolved Cases**
- **A & B**: Rule not tested for `supplier_tier: standard`.  
- **C & D**: No evidence for `settlement_channel: direct` or `platform`.  
- **F**: Rule not tested for `onsite_service: true`.  
- **E**: Rule not tested for `data_access: personal` or `none`.  

> **Note**: A single trajectory cannot confirm universal rules. Additional data is needed to validate or refine these provisional conditions.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules**
Based on the observations in trajectory **R17**, the following rules are provisionally supported:

1. **Check C (Direct settlement documents)** applies when **settlement_channel** is **direct**.  
   - *Evidence*: In R17, `settlement_channel` was **direct**, and the check was applicable (reward=1).  
   - *Unresolved*: No counterexamples observed yet; requires validation across other applications.

2. **Check E (Data processing terms)** applies when **data_access** is **anonymous** or **personal**.  
   - *Evidence*: In R17, `data_access` was **anonymous**, and the check was applicable (reward=1).  
   - *Unresolved*: No cases where `data_access` is **none** and the check was required.  

3. **Check F (Onsite staff credentials)** applies when **onsite_service** is **true**.  
   - *Evidence*: In R17, `onsite_service` was **true**, and the check was applicable (reward=1).  
   - *Unresolved*: No counterexamples observed yet.

---

#### **Unresolved Conditions**
The following checks require further data to confirm their applicability rules:

4. **Check A (Entity identity)**:  
   - *Observation*: Applicable in R17, but no attributes (e.g., `supplier_tier`, `settlement_region`) were explicitly tied to its requirement.  
   - *Possibility*: May always apply, but this cannot be confirmed with one example.  

5. **Check B (Account ownership)**:  
   - *Observation*: Applicable in R17, but no attributes (e.g., `supplier_tier`, `data_access`) were explicitly tied to its requirement.  
   - *Possibility*: May apply when `data_access` is **personal** or **supplier_tier** is **premium**, but this is speculative.  

6. **Check D (Platform payment authorization)**:  
   - *Observation*: Not inspected in R17.  
   - *Possibility*: Likely applies when `settlement_channel` is **platform**, but untested.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `settlement_channel` is **direct**, inspect **C**.  
   - If `data_access` is **anonymous** or **personal**, inspect **E**.  
   - If `onsite_service` is **true**, inspect **F**.  
   - For **A** and **B**, inspect if unresolved conditions are resolved by additional data.  

2. **Submit report**:  
   - Include only checks that were successfully inspected (with `reward=1` or `reward=0` for defective material).  
   - Use `request_changes` if any finding is defective (e.g., **B** in R17).  

3. **Reserve calls**:  
   - Use up to 12 calls, including submission. Prioritize checks with established rules first.  

---

#### **Notes**
- A single trajectory (R17) cannot confirm always/never rules for **A**, **B**, or **D**.  
- **Check B**'s defect (`account_owner_mismatch`) in R17 does not imply inapplicability; it reflects material validity, not rule applicability.  
- **Check C**, **E**, and **F** are provisionally tied to attributes but require testing across diverse applications.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
From **trajectory R18** (application `P1` with attributes: `settlement_region=overseas`, `settlement_channel=platform`, `data_access=none`, `onsite_service=true`, `supplier_tier=premium`), the following checks were applicable and their conditions are inferred:

1. **Check D: Platform Payment Authorization**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Observation**: In R18, `settlement_channel` was `platform`, and the check was successfully inspected with reward `1`.  
   - **Evidence**: `observation.evidence_id="V2"` from step 2.

2. **Check F: Onsite Staff Credentials**  
   - **Applicable when**: `onsite_service == true`  
   - **Observation**: In R18, `onsite_service` was `true`, and the check was successfully inspected with reward `1`.  
   - **Evidence**: `observation.evidence_id="V1"` from step 1.

3. **Check A: Entity Identity**  
   - **Unresolved Condition**: The check was applicable in R18, but no attributes directly correlate to its applicability. The supplier name (`S1`) matched the credential name, but this is not a public attribute.  
   - **Observation**: Reward `1` in step 4, but no attribute dependency is evident.  
   - **Note**: Requires further data to determine if it depends on `supplier_tier` or other attributes.

4. **Check B: Account Ownership**  
   - **Unresolved Condition**: The check was applicable in R18, but no clear attribute dependency is observed. The `applicant_entity_id` matched the `account_owner_entity_id`, but this is not tied to any public attribute.  
   - **Observation**: Reward `1` in step 3.  
   - **Note**: Requires additional trajectories to infer a rule.

#### **Unapplicable Checks**
- **Check C: Direct Settlement Documents**  
  - Not inspected in R18. No evidence to infer applicability rules.  
- **Check E: Data Processing Terms**  
  - Not inspected in R18. No evidence to infer applicability rules.

#### **Procedure for Future Applications**
1. **Inspect checks D and F** if their conditions are met (`settlement_channel=platform` or `onsite_service=true`).  
2. **Inspect checks A and B** if unresolved conditions are resolved via additional data.  
3. **Ignore checks C and E** unless new evidence suggests their applicability.  
4. **Submit a report** with findings for applicable checks and a decision of `approve` if all findings are consistent.  

#### **Unresolved Cases**
- **Check A and B**: No attribute-based rule can be inferred from R18 alone. Further trajectories are required to determine dependencies.  
- **Check C and E**: No inspection data in R18; applicability remains unknown.  

**Citations**:  
- Trajectory R18, steps 1–5, with rewards and evidence IDs (`V1`–`V4`).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R19)**

1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R19, `data_access: personal` triggered Check E. The inspection confirmed terms were present (`purpose_limitation`, `access_control`, `deletion`), earning a reward of 1.  
   - **Unresolved**: No evidence of exceptions (e.g., `data_access: anonymous` or `none` skipping this check).  

2. **Check A (Entity identity)**  
   - **Applies when**: Always required?  
   - **Observation**: Applied in R19 regardless of attributes (`settlement_region: domestic`, `supplier_tier: premium`). Reward = 1.  
   - **Unresolved**: No counterexamples; unclear if dependent on attributes.  

3. **Check B (Account ownership)**  
   - **Applies when**: Always required?  
   - **Observation**: Applied in R19 despite `onsite_service: false` and `supplier_tier: premium`. Reward = 1 (finding: `account_owner_mismatch`).  
   - **Unresolved**: No attribute correlation identified; may be mandatory regardless of attributes.  

4. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel: direct` **and** `settlement_region: domestic`?  
   - **Observation**: Not inspected in R19 (though `settlement_channel: direct` and `settlement_region: domestic` were present).  
   - **Unresolved**: No evidence of applicability; could be conditional or omitted.  

5. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel: platform`?  
   - **Observation**: Not inspected in R19 (`settlement_channel: direct`).  
   - **Unresolved**: No evidence of applicability; likely conditional on `settlement_channel`.  

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service: true`?  
   - **Observation**: Not inspected in R19 (`onsite_service: false`).  
   - **Unresolved**: No evidence of applicability; likely conditional on `onsite_service`.  

---

#### **Procedure for Applying Rules**  
1. **Inspect Check E** if `data_access: personal`.  
2. **Inspect Check A and B** unconditionally (based on R19).  
3. **Inspect Check C** if `settlement_channel: direct` and `settlement_region: domestic` (provisional).  
4. **Skip Check D** if `settlement_channel: direct`.  
5. **Skip Check F** if `onsite_service: false`.  

#### **Report Submission**  
- Include findings for **A, B, E** (as in R19).  
- If **Check E** is defective (e.g., missing terms), submit `request_changes`.  
- Use evidence IDs from inspections (e.g., `V1` for Check A).  

#### **Unresolved Cases**  
- **Check C/D/F**: No data to confirm conditions.  
- **Check A/B**: No attributes linked; may be mandatory.  

**Cite**: Trajectory R19 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R20)**

| **Check** | **Applicable Conditions** | **Observations** | **Unresolved Cases** |
|----------|---------------------------|------------------|----------------------|
| **A (Entity identity)** | Likely always required (no attributes directly tied to this check in the policy). | Applied in this case (reward 1). | No attributes explicitly link to this check; requires more data. |
| **B (Account ownership)** | Possibly required when `supplier_tier` is **premium**. | Applied in this case (reward 1). | No other examples to confirm dependency on `supplier_tier`. |
| **C (Direct settlement documents)** | **Not** required when `settlement_region` is **domestic** and `settlement_channel` is **direct**. | Reward 0 for this case. | Unclear if required for overseas settlements. |
| **D (Platform payment authorization)** | Required when `settlement_channel` is **platform**. | Not applicable here (`settlement_channel` is **direct**, reward 0). | Confirmed by absence of reward in this case. |
| **E (Data processing terms)** | Required when `data_access` is **anonymous** or **personal**. | Applied here (`data_access` is **anonymous**, reward 1). | No evidence of inapplicability for `data_access` = **none**. |
| **F (Onsite staff credentials)** | Required when `onsite_service` is **true**. | Applied here (`onsite_service` is **true**, reward 1). | Confirmed by presence of `onsite_service` = **true**. |

---

#### **Procedure for Applying Rules**

1. **Check A**: Always inspect if `data_access` is **anonymous** or **personal** (no attribute dependency confirmed, but applied in this case).
2. **Check B**: Inspect if `supplier_tier` is **premium** (observed in this case).
3. **Check C**: Inspect only if `settlement_region` is **overseas** and `settlement_channel` is **direct** (not required in this case).
4. **Check D**: Inspect if `settlement_channel` is **platform** (not required in this case).
5. **Check E**: Inspect if `data_access` is **anonymous** or **personal** (applied here).
6. **Check F**: Inspect if `onsite_service` is **true** (applied here).

---

#### **Report Submission**

- Include **only applicable checks** (e.g., A, B, E, F in this case).
- Use **findings** and **evidence IDs** from inspections.
- If **any applicable check** has a **defective finding** (e.g., E had `data_terms_missing`), submit **`request_changes`**.
- Even if a defect is found, complete **all applicable checks** before submission.

---

#### **Unresolved Cases**

- **Check A**: No attribute dependency confirmed; requires more examples.
- **Check B**: Dependency on `supplier_tier` is speculative; requires additional data.
- **Check C**: No evidence for overseas settlements; cannot rule out applicability.
- **Check E**: No evidence for `data_access` = **none**; cannot confirm inapplicability.

---

#### **Citations**

- Trajectory R20, steps 1–7: Observations for checks A, B, C, D, E, F.
- Reward values and findings from `inspect` calls guide applicability.
</trajectory_skill>