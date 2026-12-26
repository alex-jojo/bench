<trajectory_skill id="R01">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R01**
1. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R01, `onsite_service: true` triggered inspection of Check F, which returned `finding: consistent` and reward `1`.  
   - **Unresolved**: No evidence yet for cases where `onsite_service: false`.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R01, `data_access: personal` triggered inspection of Check E, which returned `finding: consistent` and reward `1`.  
   - **Unresolved**: No evidence yet for `data_access: anonymous` or `none`.  

3. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier` is **premium** (tentative).  
   - **Observation**: In R01, `supplier_tier: premium` triggered inspection of Check B, which returned `finding: consistent` and reward `1`.  
   - **Unresolved**: No evidence yet for `supplier_tier: standard`.  

#### **Untested Checks**  
- **Check A (Entity identity)**: No inspection in R01.  
- **Check C (Direct settlement documents)**: No inspection in R01.  
- **Check D (Platform payment authorization)**: No inspection in R01.  

#### **Procedure for Future Applications**  
1. **Inspect checks based on attributes**:  
   - If `onsite_service: true`, inspect **Check F**.  
   - If `data_access: personal`, inspect **Check E**.  
   - If `supplier_tier: premium`, inspect **Check B**.  

2. **Submit report**:  
   - Include only checks that passed inspection (e.g., F, E, B in R01).  
   - Decision: `approve` if all applicable checks are `consistent`.  

#### **Caveats**  
- **No general rules**: Single examples (e.g., R01) cannot confirm always/never rules.  
- **Preserve alternatives**: For untested checks (A, C, D), wait for additional trajectories to confirm conditions.  
- **Material validity**: A defective material (e.g., invalid terms in Check E) can still earn reward `1` if inspected.  

#### **Cited Evidence**  
- Trajectory R01:  
  - Step 1: Check F applied when `onsite_service: true` (reward `1`).  
  - Step 2: Check B applied when `supplier_tier: premium` (reward `1`).  
  - Step 3: Check E applied when `data_access: personal` (reward `1`).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R02)**
1. **Check A (Entity identity)**  
   - **Applicable**: Observed reward `1` in this episode.  
   - **Conditions**: No explicit public attribute dependency inferred from this single example. The check was applied, but the reward does not directly link to the public attributes (e.g., `settlement_region`, `settlement_channel`, etc.).  
   - **Unresolved**: Cannot confirm if this check is always required or conditional on specific attributes (e.g., `supplier_tier` or `data_access`).  

2. **Check B (Account ownership)**  
   - **Applicable**: Observed reward `1` in this episode.  
   - **Conditions**: No explicit public attribute dependency inferred. The check was applied, but the reward does not tie to the public attributes.  
   - **Unresolved**: Cannot confirm if this check is always required or conditional on attributes like `supplier_tier` or `settlement_channel`.  

3. **Check F (Onsite staff credentials)**  
   - **Inapplicable**: Observed reward `0` in this episode.  
   - **Conditions**: `onsite_service` is `false` in this application.  
   - **Hypothesis**: This check may apply **only when** `onsite_service` is `true`.  
   - **Untested**: No evidence confirms this rule definitively (requires testing applications with `onsite_service = true`).  

#### **Other Checks (C, D, E)**  
- **Unobserved**: Not inspected in this episode. No evidence to infer applicability.  
- **Hypothesis**: Their applicability may depend on attributes like `settlement_channel` (e.g., `direct` for C), `data_access` (e.g., `personal` for E), or `supplier_tier` (e.g., `premium` for D).  

#### **Procedure for Applying Rules**
1. **Inspect Check A and B** always, as they were applied in this episode (no evidence of inapplicability).  
2. **Inspect Check F** **only if** `onsite_service = true`.  
3. **For Checks C, D, E**:  
   - Use public attributes to infer potential dependencies (e.g., `settlement_channel = direct` for C, `data_access = personal` for E).  
   - If uncertain, inspect to avoid missing required checks.  

#### **Reporting**  
- Include findings from **all applicable checks** (A, B, and any others confirmed by inspection).  
- Use `approve` if all findings are consistent; `request_changes` if any defective findings are found.  

#### **Unresolved Cases**  
- **Check A/B**: No attribute dependency confirmed.  
- **Checks C/D/E**: No evidence to determine applicability rules.  
- **Check F**: Hypothesized rule (`onsite_service = true`) requires further testing.  

**Cite**: Trajectory R02, steps 1–3 (reward values and public attributes).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Based on the single observed trajectory (R03), the following provisional rules are inferred:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R03, `settlement_channel == "direct"` and the reward was **0**, indicating inapplicability. This suggests the check is required **only when** the settlement channel is **platform**.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R03, `settlement_channel == "direct"` and the reward was **0**, aligning with the hypothesis that this check is required **only for platform** settlements.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"`  
   - **Observation**: In R03, `data_access == "none"` and the reward was **0**, implying inapplicability. This check likely applies **only when** the supplier has access to **anonymous** or **personal** data.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R03, `onsite_service == false` and the reward was **0**, supporting the rule that this check is required **only when** onsite services are provided.

5. **Check A (Entity identity)**  
   - **Unresolved**: The reward was **1** in R03, but no clear attribute combination (e.g., `supplier_tier`, `settlement_region`) explains this. Requires further data to determine dependencies.

6. **Check B (Account ownership)**  
   - **Unresolved**: The reward was **1** in R03, but the attributes (`supplier_tier == "standard"`, `data_access == "none"`) do not clearly define its applicability. Further examples are needed.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Check applicability** for each rule:
   - **C & D**: If `settlement_channel == "platform"`, inspect both checks.
   - **E**: If `data_access != "none"`, inspect E.
   - **F**: If `onsite_service == true`, inspect F.
   - **A & B**: No rule inferred; inspect if additional evidence emerges (e.g., defects or other trajectories).

3. **Submit report**:
   - Include only checks with **reward 1** (applicable) or **defective findings**.
   - Use `request_changes` if any applicable check has a defective finding (e.g., inconsistent `finding`).

---

#### **Unresolved Cases**
- **Check A and B**: No attribute-based rule can be determined from R03. These checks may depend on combinations not observed here (e.g., `supplier_tier` or `settlement_region`), or they may be **always required** (contradicting the "at most two attributes" rule). Further data is needed.

---

#### **Cited Evidence**
- **Trajectory R03**:  
  - Steps 1–6 show rewards for checks (A: 1, B: 1, C: 0, D: 0, E: 0, F: 0).  
  - Attributes: `settlement_channel == "direct"`, `data_access == "none"`, `onsite_service == false`.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Each check applies based on the following conditions, derived from the observed trajectory **R04**:

1. **Check A (Entity identity)**  
   - **Observation**: Applied (reward 1).  
   - **Rule**: Always required?  
   - **Uncertainty**: No attribute directly links to this check. The reward was 1, but the rule is untested.  
   - **Unresolved**: Cannot confirm dependency on attributes; may always apply.

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward 1).  
   - **Rule**: Likely required when `settlement_region` is **overseas** and `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory R04 had `settlement_region = overseas` and `settlement_channel = platform`.  
   - **Unresolved**: No other examples to confirm this dependency.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not inspected.  
   - **Unresolved**: No evidence for applicability. May depend on `settlement_channel = direct` or other attributes.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (reward 1).  
   - **Rule**: Required when `settlement_channel = platform`.  
   - **Evidence**: Trajectory R04 used `platform` as the settlement channel.  
   - **Confirmed**: Applicable if `settlement_channel` is platform.

5. **Check E (Data processing terms)**  
   - **Observation**: Did not apply (reward 0).  
   - **Rule**: Required when `data_access = personal`.  
   - **Evidence**: Trajectory R04 had `data_access = anonymous` (no reward).  
   - **Unresolved**: Not tested for `data_access = personal`.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (reward 1).  
   - **Rule**: Required when `onsite_service = true`.  
   - **Evidence**: Trajectory R04 had `onsite_service = true`.  
   - **Confirmed**: Applicable if `onsite_service` is true.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Select applicable checks** based on the rules:  
   - **Always apply**: Check A (unconfirmed), Check F (if `onsite_service = true`).  
   - **Conditional apply**:  
     - Check D if `settlement_channel = platform`.  
     - Check E if `data_access = personal`.  
     - Check B if `settlement_region = overseas` and `settlement_channel = platform`.  
     - Check C is untested; skip unless `settlement_channel = direct`.

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and evidence IDs, using `submit_report`.  
   - If any finding is **defective** (e.g., `onsite_qualification_invalid`), set decision to `request_changes`.  
   - Otherwise, approve.

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed.  
- **Check B**: Rule based on `settlement_region` and `settlement_channel` is speculative.  
- **Check C**: No evidence of applicability.  
- **Check E**: Rule depends on `data_access = personal` (untested).  

**Note**: A single trajectory cannot confirm universal rules. Repeated testing is required to validate these conditions.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R05)**

1. **Check A (Entity identity):**  
   - **Applicable in this case.**  
   - **Observation:** Reward = 1 (applies).  
   - **Public attributes:** `supplier_tier = premium`, `data_access = none`, `onsite_service = false`.  
   - **Unresolved conditions:** No clear dependency on public attributes. May always apply or depend on unobserved factors (e.g., `supplier_tier` or `data_access`).  

2. **Check B (Account ownership):**  
   - **Applicable in this case.**  
   - **Observation:** Reward = 1 (applies).  
   - **Public attributes:** `settlement_region = domestic`, `settlement_channel = direct`.  
   - **Hypothesized rule:** Required when `settlement_region = domestic` **and** `settlement_channel = direct`.  
   - **Unresolved:** Need more data to confirm dependency on these attributes.  

3. **Check C (Direct settlement documents):**  
   - **Inapplicable in this case.**  
   - **Observation:** Reward = 0 (does not apply).  
   - **Public attributes:** `settlement_channel = direct`.  
   - **Unresolved possibility:** May apply under different conditions (e.g., if `settlement_channel = platform`).  

4. **Checks D, E, F:**  
   - **Not inspected in this trajectory.**  
   - **Unresolved:** No evidence to determine applicability or conditions.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes:**  
   - **Check A:** Always inspect (no clear dependency observed).  
   - **Check B:** Inspect if `settlement_region = domestic` **and** `settlement_channel = direct`.  
   - **Check C:** Skip if `settlement_channel = direct` (based on this case).  

2. **Submit report:**  
   - Include only checks with confirmed applicability (e.g., A and B here).  
   - Use findings and evidence IDs from inspections.  
   - If any finding is defective (e.g., `account_owner_mismatch`), decide `request_changes`.  

---

#### **Unresolved Cases**
- **Check A:** Dependency on attributes (e.g., `supplier_tier`, `data_access`) is unclear.  
- **Check C:** May apply under `settlement_channel = platform` (not tested here).  
- **Checks D, E, F:** No observations to infer rules.  

**Cite:** Trajectory R05, steps 1–4.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R06)**

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R06, `onsite_service: true` triggered Check F (evidence `V3`).  
   - **Unresolved:** No data on `onsite_service: false` cases.  

2. **Check B (Account Ownership)**  
   - **Applies when:** `data_access` is **anonymous** or **personal**.  
   - **Observation:** In R06, `data_access: anonymous` triggered Check B (evidence `V2`).  
   - **Unresolved:** No data on `data_access: none` cases.  

3. **Check A (Entity Identity)**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In R06, `supplier_tier: premium` triggered Check A (evidence `V1`).  
   - **Unresolved:** No data on `supplier_tier: standard` cases.  

4. **Check C (Direct Settlement Documents)**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** Not inspected in R06, but `settlement_channel: direct` may imply relevance.  
   - **Unresolved:** No direct evidence.  

5. **Check D (Platform Payment Authorization)**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** Not inspected in R06 (`settlement_channel: direct`).  
   - **Unresolved:** No evidence.  

6. **Check E (Data Processing Terms)**  
   - **Applies when:** `data_access` is **personal** or **anonymous**.  
   - **Observation:** Not inspected in R06 (`data_access: anonymous`).  
   - **Unresolved:** No evidence.  

---

#### **Procedure for Applying Rules**
1. **Identify Public Attributes:**  
   - Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application profile.  

2. **Select Applicable Checks:**  
   - **Check F:** Always required if `onsite_service: true`.  
   - **Check B:** Required if `data_access ≠ none`.  
   - **Check A:** Required if `supplier_tier: premium`.  
   - **Check C:** Required if `settlement_channel: direct` (tentative).  
   - **Check D:** Required if `settlement_channel: platform` (tentative).  
   - **Check E:** Required if `data_access ≠ none` (tentative).  

3. **Inspect and Report:**  
   - Call `inspect` for each applicable check, using the returned `evidence_id` and `finding`.  
   - Submit a report with only applicable checks. If any finding is defective (e.g., `account_owner_mismatch`), decide `request_changes`.  

---

#### **Unresolved Cases**
- **Check A:** Unclear if applicable for `supplier_tier: standard`.  
- **Check C/D/E:** No evidence for `settlement_channel: platform` or `data_access: none`.  
- **Check B/E:** Ambiguity in whether `data_access: anonymous` alone is sufficient.  

**Note:** These rules are provisional and require validation with additional trajectories. Do not assume exclusivity; preserve alternative explanations.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R07)**  
1. **Check A (Entity identity)**  
   - **Observations**: Applied when `data_access` is **personal** and `supplier_tier` is **premium** (reward = 1).  
   - **Unresolved**: No other examples confirm this rule. Could also depend on other attributes or be always required.  

2. **Check B (Account ownership)**  
   - **Observations**: Applied when `supplier_tier` is **premium** (reward = 1).  
   - **Unresolved**: No evidence for other tiers. May depend on `supplier_tier` or other attributes.  

3. **Check C (Direct settlement documents)**  
   - **Observations**: Did **not** apply when `settlement_channel` is **direct** and `settlement_region` is **domestic** (reward = 0).  
   - **Unresolved**: Could apply when `settlement_region` is **overseas** (hypothesis), but untested.  

4. **Check D (Platform payment authorization)**  
   - **Observations**: Did **not** apply when `settlement_channel` is **direct** (reward = 0).  
   - **Unresolved**: Likely applies when `settlement_channel` is **platform**, but untested.  

5. **Check E (Data processing terms)**  
   - **Observations**: Applied when `data_access` is **personal** (reward = 1).  
   - **Unresolved**: No evidence for other `data_access` values. May depend solely on `data_access`.  

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Did **not** apply when `onsite_service` is **false** (reward = 0).  
   - **Unresolved**: Likely applies when `onsite_service` is **true**, but untested.  

---

#### **Procedure for Applying Rules**  
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Map checks to attributes**:  
   - **Check A**: If `data_access` = **personal** AND `supplier_tier` = **premium**, inspect.  
   - **Check B**: If `supplier_tier` = **premium**, inspect.  
   - **Check C**: If `settlement_channel` = **direct** AND `settlement_region` = **overseas**, inspect.  
   - **Check D**: If `settlement_channel` = **platform**, inspect.  
   - **Check E**: If `data_access` = **personal**, inspect.  
   - **Check F**: If `onsite_service` = **true**, inspect.  

3. **Submit report**:  
   - Include only checks with confirmed applicability.  
   - Use findings and evidence IDs from inspections.  
   - If any check has a **defective finding** (e.g., `data_terms_missing`), decide `request_changes`.  

---

#### **Caveats**  
- **Single-example limitations**: Rules are provisional. For example, Check A’s dependency on `data_access` and `supplier_tier` requires confirmation.  
- **Untested possibilities**:  
  - Check C might apply under other conditions (e.g., `settlement_region` = **overseas**).  
  - Check B may not depend solely on `supplier_tier`.  
- **Alternative explanations**: Reward = 0 could indicate inapplicability, a defective material, or repeated inspection.  

**Trajectory Reference**: Trajectory R07 (steps 1–6) confirms the above observations. Further data is required to validate or refine these rules.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Inferred Applicability Rules Based on Trajectory R08**
1. **Check A (Entity identity)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R08, `onsite_service: true` triggered Check A (reward: 1).  
   - **Unresolved**: No evidence for conditions where `onsite_service: false` would require or exclude this check.

2. **Check B (Account ownership)**  
   - **Applies when**: **Always required** (no attribute condition identified).  
   - **Observation**: Check B was applicable (reward: 1) even though `data_access: none`.  
   - **Unresolved**: No evidence for conditions where this check might be excluded. Requires further testing.

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R08, `settlement_channel: direct` triggered Check C (reward: 1).  
   - **Unresolved**: No evidence for conditions where `settlement_channel: platform` would require this check.

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In trajectory R08, `settlement_channel: direct` resulted in reward: 0, indicating inapplicability.  
   - **Unresolved**: No evidence for conditions where this check might be required when `settlement_channel: direct`.

5. **Check E (Data processing terms)**  
   - **Applies when**: **Unresolved** (no inspection in trajectory R08).  
   - **Observation**: No data available to infer conditions.  
   - **Unresolved**: Requires testing with applications where `data_access: personal` or `anonymous`.

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: Not inspected in trajectory R08, but `onsite_service: true` suggests this check might be required.  
   - **Unresolved**: No direct evidence; needs further testing.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:  
   - Use the above rules to determine which checks are required for the current application.  
   - Example: If `settlement_channel: direct`, inspect Check C. If `onsite_service: true`, inspect Checks A and F.  

2. **Submit report**:  
   - Include only applicable checks (based on the inferred rules) with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., Check A in R08 had `subject_identity_mismatch`).  

3. **Handle unresolved conditions**:  
   - For untested scenarios (e.g., Check E with `data_access: personal`), defer to further inspections or document as unresolved.  

---

#### **Key Notes**
- **No single example confirms a universal rule** (e.g., Check B’s applicability remains unbounded by attributes in this data).  
- **Material validity is separate from applicability**: A defective finding (e.g., Check A’s mismatch) does not negate the check’s requirement.  
- **Budget constraints**: Use up to 12 calls, prioritizing required checks first.  

**Cited Evidence**: Trajectory R08 (steps 1–5), reward annotations, and public attributes.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Single Example, R09)
1. **Check A (Entity identity)**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Observation**: In R09, `supplier_tier` was "premium", and Check A was performed.  
   - **Unconfirmed**: No other examples exist to confirm this rule. Could also depend on `onsite_service` or `data_access`.

2. **Check B (Account ownership)**  
   - **Applies when**: `settlement_channel == "platform" AND onsite_service == true`  
   - **Observation**: In R09, both `settlement_channel` was "platform" and `onsite_service` was true. Check B was performed.  
   - **Unconfirmed**: Could also depend solely on `settlement_channel` or `supplier_tier`.

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: Not performed in R09 (channel was "platform").  
   - **Unconfirmed**: No evidence of applicability in this example.

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R09, `settlement_channel` was "platform", and Check D was performed.  
   - **Unconfirmed**: No other examples to validate this rule.

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R09, `data_access` was "personal", and Check E was performed.  
   - **Unconfirmed**: Could also depend on `supplier_tier` or `onsite_service`.

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R09, `onsite_service` was true, and Check F was performed.  
   - **Unconfirmed**: No other examples to confirm this rule.

---

#### Procedure for Applying Rules
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Select checks** based on the provisional rules above. For example:
   - If `settlement_channel == "platform"`, perform **Check D**.
   - If `data_access == "personal"`, perform **Check E**.
   - If `onsite_service == true`, perform **Check F**.

3. **Inspect checks** using `inspect(application_id, check_id)`. Record `finding` and `evidence_id` from the result.

4. **Submit report** with all applicable checks:
   - Include only checks that were successfully inspected (with `finding` and `evidence_id`).
   - If any check has a **defective finding** (e.g., `account_owner_mismatch`), set `decision: "request_changes"`.
   - Otherwise, set `decision: "approve"`.

---

#### Notes
- **Unconfirmed Conditions**: All rules are provisional and based on a single trajectory (R09). No evidence rules out alternative conditions (e.g., Check A might depend on `data_access` or `onsite_service`).
- **No Always/Never Rules**: A single example cannot establish universal applicability. For example, Check B might also apply to `settlement_channel == "direct"` or `supplier_tier == "standard"`.
- **Material Validity**: A defective material (e.g., mismatched entity IDs) can still earn a process reward (1) if the check is applicable.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Supplier Application Review Policy (PR01_multi_v1)

#### **Applicability Rules (Inferred from Trajectory R10)**

1. **Check D: Platform Payment Authorization**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In R10, `settlement_channel` was `"direct"`, and Check D received a **reward of 0** on first inspection. This suggests the check is **not required** for direct settlements.  
   - **Untested Possibility**: Whether Check D applies for `"overseas"` settlements (this case had `settlement_region == "overseas"` but `settlement_channel == "direct"`).  

2. **Check A: Entity Identity**  
   - **Applies when**: `supplier_name` matches `credential_name` (observed as true in R10).  
   - **Reward**: 1 (applicable).  
   - **Unresolved**: No explicit attribute linkage (e.g., `supplier_tier` or `data_access`) was tested. May apply universally or depend on unobserved conditions.  

3. **Check B: Account Ownership**  
   - **Applies when**: `applicant_entity_id` matches `account_owner_entity_id` (true in R10).  
   - **Reward**: 1 (applicable).  
   - **Unresolved**: No attribute linkage confirmed (e.g., `supplier_tier == "premium"` in this case).  

4. **Checks C, E, F**  
   - **No evidence of applicability** in R10.  
   - **Untested Possibility**: May depend on attributes like `data_access == "personal"` (Check E), `onsite_service == true` (Check F), or document validity (Check C).  

---

#### **Procedure for Applying Rules**  
1. **Inspect Check D** first if `settlement_channel == "platform"` (reward 1 if applicable).  
2. **Inspect Check A** if `supplier_name` and `credential_name` are provided (reward 1 if consistent).  
3. **Inspect Check B** if `applicant_entity_id` matches `account_owner_entity_id` (reward 1 if consistent).  
4. **Skip Checks C, E, F** unless attributes like `data_access == "personal"` or `onsite_service == true` are present (untested in R10).  

---

#### **Reporting**  
- **Decision**:  
  - `approve` if all applicable checks (A, B) are consistent.  
  - `request_changes` if any applicable check (e.g., D, C, E, F) has a defective finding.  
- **Evidence**: Include `evidence_id` from successful inspections (e.g., `V2` for Check A, `V3` for Check B).  

---

#### **Unresolved Cases**  
- **Check D**: No data on `"platform"` settlements.  
- **Checks C, E, F**: No attributes triggered them in R10.  
- **Check A/B**: No explicit attribute linkage confirmed (e.g., `supplier_tier`, `data_access`).  

**Cite**: Trajectory R10 (steps 1–4), reward annotations, and material facts.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Review

#### **Applicability Rules Derived from Trajectory R11**
Based on the inspection outcomes and rewards in trajectory **R11**, the following provisional rules govern check applicability:

1. **Check B (Account ownership)**  
   - **Applies when**: `settlement_region` is **overseas**.  
   - **Observation**: In R11, `settlement_region` was "overseas," and the first inspection of Check B earned a reward of **1**, confirming applicability.  
   - **Unresolved**: No evidence yet for whether this rule applies to `domestic` settlements.  

2. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R11, `settlement_channel` was "platform," and the first inspection of Check C earned a reward of **0**, confirming inapplicability.  
   - **Unresolved**: No evidence yet for whether this rule applies to "platform" or other channels.  

3. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R11, `settlement_channel` was "platform," and the first inspection of Check D earned a reward of **1**, confirming applicability.  
   - **Unresolved**: No evidence yet for whether this rule applies to "direct" settlements.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Apply the derived rules** to determine which checks are required:  
   - If `settlement_region` is **overseas**, inspect **Check B**.  
   - If `settlement_channel` is **direct**, inspect **Check C**.  
   - If `settlement_channel` is **platform**, inspect **Check D**.  
3. **Inspect all applicable checks** using `inspect(application_id, check_id)`.  
4. **Submit a report** with findings and evidence IDs for all applicable checks. If any check returns a **defective finding**, submit `request_changes`; otherwise, approve.  

---

#### **Unresolved Conditions**
- **Check B**: No data on whether it applies when `settlement_region` is **domestic**.  
- **Check C**: No data on whether it applies when `settlement_channel` is **platform** or other values.  
- **Check D**: No data on whether it applies when `settlement_channel` is **direct**.  
- **Other checks (A, E, F)**: No evidence in this trajectory to infer their conditions.  

---

#### **Example Application**
For an application with:  
```json
{
  "settlement_region": "overseas",
  "settlement_channel": "platform"
}
```  
**Required checks**:  
- **Check B** (due to `settlement_region`),  
- **Check D** (due to `settlement_channel`).  

**Report**:  
```json
{
  "checks": [
    {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "approve"
}
```  

**Caveat**: This skill is provisional and must be validated against additional trajectories.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**  
From **trajectory R12**, the following checks were applied and rewarded (observation.reward = 1) for the current application (P1):  

1. **Check D (Platform payment authorization)**  
   - **Applied when**: `settlement_channel == "platform"`  
   - **Evidence**: The check was inspected and found "consistent" (observation.facts: `authorized_entity_id == applicant_entity_id` and `signature_verified == true`).  
   - **Conclusion**: Check D is **required when the settlement_channel is platform**.  

2. **Check B (Account ownership)**  
   - **Applied when**: Unclear from this trajectory alone. The check was rewarded (1) even though `data_access == "anonymous"` and `onsite_service == false`.  
   - **Unresolved conditions**: No attributes directly tied to this check in this example. Requires further data to confirm dependencies.  

3. **Check A (Entity identity)**  
   - **Applied when**: Unclear from this trajectory alone. The check was rewarded (1) despite `data_access == "anonymous"` and `onsite_service == false`.  
   - **Unresolved conditions**: No attributes directly tied to this check in this example. Requires further data to confirm dependencies.  

---

#### **Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**:  
  - Whether checks B and A depend on `data_access == "personal"` or `onsite_service == true`.  
  - Whether checks C, E, or F apply in this application (not inspected in this trajectory).  

- **Ruled Out**:  
  - **Check C (Direct settlement documents)**: Not inspected in this trajectory. No evidence to confirm applicability.  
  - **Check E (Data processing terms)**: Not inspected. No evidence to confirm applicability.  
  - **Check F (Onsite staff credentials)**: Not inspected. No evidence to confirm applicability.  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on attributes**:  
   - **Check D**: Always inspect if `settlement_channel == "platform"`.  
   - **Other checks (A, B, C, E, F)**: Require further data to determine attribute dependencies.  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., check D in this case).  
   - If any applicable check has a "defective" finding (e.g., check A’s `subject_identity_mismatch`), submit `request_changes`.  

---

#### **Limitations**  
- This trajectory provides **incomplete information** for checks A, B, C, E, and F.  
- **No single example** can establish universal rules (e.g., check A may depend on `data_access` or other attributes not observed here).  
- **Alternative explanations** must be preserved until more data is available.  

**Cited Trajectory**: R12 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules (from Trajectory R13)
1. **Check D (Platform payment authorization)** applies when `settlement_channel` is **platform**.  
   - *Evidence*: In R13, `settlement_channel: platform` triggered a successful inspection (reward 1).  
   - *Rule*: `check_D_applies ↔ settlement_channel == "platform"`.

2. **Check E (Data processing terms)** applies when `data_access` is **personal**.  
   - *Evidence*: In R13, `data_access: personal` triggered a successful inspection (reward 1).  
   - *Rule*: `check_E_applies ↔ data_access == "personal"`.

#### Unresolved Conditions
- **Checks A (Entity identity) and B (Account ownership)**: No attribute conditions are discernible from this trajectory. Their applicability may depend on other attributes (e.g., `supplier_name` or `account_owner_entity_id`), but these are not part of the five public attributes. Further data is required to infer rules.  
- **Checks C (Direct settlement documents) and F (Onsite staff credentials)**: Not inspected in this trajectory.  
  - *Check C* might apply if `settlement_channel` is **direct**, but this is untested here (current `settlement_channel: platform`).  
  - *Check F* might apply if `onsite_service` is **true**, but this is untested here (`onsite_service: false`).

#### Policy Constraints
- Each check depends on **at most two attributes** from the set:  
  `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
- **No check is universally required**; applicability is conditional.  
- A **single example cannot establish "always" or "never" rules**. For instance, check D applies here due to `settlement_channel: platform`, but this does not rule out other conditions (e.g., `settlement_region: domestic`).

#### Procedure for Applying Rules
1. **Identify attributes** from the application profile.  
2. **Apply observed rules**:  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
   - If `data_access == "personal"`, inspect **Check E**.  
3. **For unresolved checks** (A, B, C, F), defer to additional data or assume inapplicable unless new evidence emerges.  
4. **Submit report** with findings for applicable checks. If any finding is defective, request changes.  

#### Notes
- **Uninspected checks** (C, F) are **not ruled out**; their conditions may be triggered by different attribute combinations.  
- **Material validity** (e.g., defective documents) does not affect applicability rules.  
- **Example**: In R13, checks A, B, D, E were applicable due to their respective attributes, while C and F were untested.  

This skill is provisional and must be refined with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

**Observed Conditions and Applicability Rules (Based on Trajectory R14):**

1. **Check A (Entity identity)**  
   - **Applicable when:** `data_access` is **personal**.  
   - **Observation:** In R14, `data_access` was `personal`, and the reward for Check A was **1** (applies).  
   - **Evidence ID:** `V5`.

2. **Check B (Account ownership)**  
   - **Applicable when:** `supplier_tier` is **standard**.  
   - **Observation:** In R14, `supplier_tier` was `standard`, and the reward for Check B was **1** (applies).  
   - **Evidence ID:** `V6`.

3. **Check C (Direct settlement documents)**  
   - **Applicable when:** `settlement_channel` is **direct**.  
   - **Observation:** In R14, `settlement_channel` was `direct`, and the reward for Check C was **1** (applies).  
   - **Evidence ID:** `V1`.

4. **Check D (Platform payment authorization)**  
   - **Applicable when:** `settlement_channel` is **platform**.  
   - **Observation:** In R14, `settlement_channel` was `direct`, and the reward for Check D was **0** (does not apply).  
   - **Evidence ID:** `V4`.

5. **Check E (Data processing terms)**  
   - **Applicable when:** `data_access` is **personal**.  
   - **Observation:** In R14, `data_access` was `personal`, and the reward for Check E was **1** (applies).  
   - **Evidence ID:** `V3`.

6. **Check F (Onsite staff credentials)**  
   - **Unobserved applicability:** In R14, `onsite_service` was `true`, but the reward for Check F was **0** (does not apply).  
   - **Possibility:** May require additional attributes (e.g., `data_access` ≠ `personal` or `supplier_tier` ≠ `standard`).  
   - **Evidence ID:** `V2`.

---

### Key Inferences:
- **Confidence in Rules:**  
  - Checks A, C, D, E, and B show clear patterns tied to `data_access`, `settlement_channel`, and `supplier_tier`.  
  - Check F’s applicability remains **unresolved** due to conflicting evidence (e.g., `onsite_service` = `true` but reward = 0).

- **Unresolved Cases:**  
  - Check F’s conditions are **not confirmed**. Further data is needed to determine if it applies to `onsite_service` = `true` or depends on other attributes like `data_access` or `supplier_tier`.

- **Procedure for New Applications:**  
  1. **Inspect Checks A, B, C, D, E** based on the observed rules.  
  2. **Skip Check F** unless additional attributes (e.g., `data_access` ≠ `personal`) suggest applicability.  
  3. **Submit Report:** Include only applicable checks with their findings and evidence IDs.  
  4. **Decision:** Use `approve` if all applicable checks are consistent; use `request_changes` if any finding is defective.

---

### Notes:
- **Single Example Limitation:** These rules are provisional and may require validation with additional trajectories.  
- **Unobserved Scenarios:** For example, if `settlement_channel` = `platform`, Check D must be inspected, and Check C skipped.  
- **Evidence Handling:** Use returned `evidence_id` and `finding` values directly from inspection results.  

**Cited Trajectory:** R14 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Application Review

#### **Established Rules**
1. **Check C (Direct settlement documents)** is required when `settlement_channel` is **direct**.  
   - **Evidence**: In trajectory R15, `settlement_channel` was "direct" and the check was applied successfully (reward 1).  
   - **Observation**: The check verifies document validity for direct payments, aligning with the channel attribute.

2. **Check F (Onsite staff credentials)** is required when `onsite_service` is **true**.  
   - **Evidence**: In trajectory R15, `onsite_service` was "true" and the check was applied successfully (reward 1).  
   - **Observation**: Onsite service necessitates staff credential verification, directly tied to this attribute.

---

#### **Unresolved Cases**
- **Check A (Entity identity)**:  
  - **Observation**: Applied in R15 (reward 1), but no attributes (e.g., `supplier_tier`, `data_access`) clearly trigger it.  
  - **Possibility**: May be universally required, but insufficient data to confirm.  
  - **Untested**: No evidence rules out dependency on attributes like `supplier_tier` or `data_access`.

- **Check B (Account ownership)**:  
  - **Observation**: Applied in R15 (reward 1), but attributes (`data_access` = "anonymous", `supplier_tier` = "premium") do not clearly correlate.  
  - **Possibility**: May depend on `data_access` (e.g., "personal") or `supplier_tier`, but unresolved.  
  - **Untested**: No evidence confirms or denies dependency on specific attributes.

- **Check D (Platform payment authorization)** and **Check E (Data processing terms)**:  
  - **Observation**: Not inspected in R15.  
  - **Possibility**: May depend on `settlement_channel` (e.g., "platform" for D) or `data_access` (e.g., "personal" for E), but untested.  

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - Apply **Check C** if `settlement_channel` is "direct".  
   - Apply **Check F** if `onsite_service` is "true".  
2. **For unresolved checks**:  
   - Inspect **Check A**, **B**, **D**, and **E** regardless of attributes (as their triggers are unknown).  
3. **Report**:  
   - Include findings for all applicable checks (e.g., C and F in this case).  
   - Use `request_changes` if any finding is defective (e.g., B’s "account_owner_mismatch" in R15).  

---

#### **Caveats**
- **No single example proves universal rules** (e.g., Check C may not apply in all "direct" cases).  
- **Uninspected checks** (D, E) remain untested and should be evaluated in future trajectories.  
- **Material defects** (e.g., B’s mismatch) may still earn reward 1 but require `request_changes`.  

**Trajectory Reference**: R15 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### Applicable Checks and Conditions (Based on R16 Trajectory)
1. **Check C: Direct settlement documents**  
   - **Applicable when**: `settlement_channel == "direct"`  
   - **Observation**: In R16, `settlement_channel` was "direct", and the inspection returned `finding: "consistent"` with reward `1`. This confirms the check applies under this condition.  
   - **Untested possibilities**: Whether it also applies for other `settlement_channel` values (e.g., "platform") are untested.  

2. **Check E: Data processing terms**  
   - **Applicable when**: `data_access == "personal"`  
   - **Observation**: In R16, `data_access` was "personal", and the inspection returned `finding: "consistent"` with reward `1`.  
   - **Untested possibilities**: Whether it also applies for `data_access == "anonymous"` is untested.  

3. **Check A: Entity identity**  
   - **Observation**: Inspected in R16 with reward `1`. The `supplier_name` matched the credential name (`"S1"`).  
   - **Unclear dependency**: No public attribute explicitly links to this check. It may depend on internal logic or other unobserved factors.  

4. **Check B: Account ownership**  
   - **Observation**: Inspected in R16 with reward `1`. The `applicant_entity_id` matched the `account_owner_entity_id` (`"U1"`).  
   - **Unclear dependency**: No public attribute explicitly links to this check. It may depend on internal logic or other unobserved factors.  

5. **Check D: Platform payment authorization**  
   - **Untested**: Not inspected in R16. The `settlement_channel` was "direct", so this check may only apply when `settlement_channel == "platform"` (untested).  

6. **Check F: Onsite staff credentials**  
   - **Untested**: Not inspected in R16. The `onsite_service` was `false`, so this check may only apply when `onsite_service == true` (untested).  

---

#### Procedure for Applying Rules
1. **Identify public attributes** from the application (e.g., `settlement_channel`, `data_access`, etc.).  
2. **Trigger checks** based on observed conditions:  
   - Always inspect **Check C** if `settlement_channel == "direct"`.  
   - Always inspect **Check E** if `data_access == "personal"`.  
   - Inspect **Check A** and **Check B** if their conditions are unclear (no rule yet).  
   - Do **not** inspect **Check D** or **Check F** unless their respective attributes (`settlement_channel == "platform"`, `onsite_service == true`) are met.  
3. **Submit a report** with findings for all applicable checks. Use `decision: "approve"` if all findings are "consistent"; otherwise, use `request_changes`.  

---

#### Notes
- **Unresolved conditions**: Rules for Checks A, B, D, and F are not confirmed due to limited data.  
- **No always/never rules**: Single examples cannot establish universal applicability.  
- **Evidence IDs**: Use the `evidence_id` returned by `inspect` for each check in the report.  

**Cited Trajectory**: R16 (Steps 1–5).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**
From trajectory **R17**, the following conditions are **established** for check applicability:

1. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Evidence**: In R17, `settlement_channel` was "platform", and the check was inspected and marked "consistent" (reward: 1).  
   - **Unresolved**: No data on whether this rule applies to other settlement_channel values (e.g., direct).

2. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: In R17, `onsite_service` was "true", and the check was inspected and marked "consistent" (reward: 1).  
   - **Unresolved**: No data on whether this rule applies when `onsite_service` is false.

---

#### **Unresolved Applicability Cases**
The following checks were **inspected** in R17 but their conditions are **not determined** by the available data:

3. **Check A (Entity identity)**  
   - **Observed**: Inspected and marked "consistent" (reward: 1).  
   - **Unresolved**: No public attribute explicitly tied to this check. May depend on unobserved factors (e.g., name mismatches).  

4. **Check B (Account ownership)**  
   - **Observed**: Inspected and marked "consistent" (reward: 1).  
   - **Unresolved**: No public attribute explicitly tied to this check. May depend on unobserved factors (e.g., entity ID mismatches).  

5. **Check C (Direct settlement documents)**  
   - **Observed**: Not inspected in R17.  
   - **Unresolved**: No evidence for or against its applicability. Could depend on `settlement_channel` being "direct" (hypothesis, but untested).  

6. **Check E (Data processing terms)**  
   - **Observed**: Not inspected in R17.  
   - **Unresolved**: No evidence for or against its applicability. Could depend on `data_access` being "personal" or "anonymous" (hypothesis, but untested).  

---

#### **Policy Constraints**
- **Each check depends on at most two public attributes** (per policy).  
- **Single examples do not confirm always/never rules** (e.g., Check D’s rule is provisional based on one instance).  
- **Material validity and applicability are separate** (e.g., a defective material can still earn a reward for a valid inspection).  

---

#### **Procedure for Future Applications**
1. **Inspect checks based on public attributes**:  
   - If `settlement_channel` is **platform**, inspect **Check D**.  
   - If `onsite_service` is **true**, inspect **Check F**.  
2. **For unresolved checks (A, B, C, E)**:  
   - Inspect them **only if** new evidence emerges (e.g., a different trajectory links them to attributes).  
3. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., D and F in R17).  
   - Use findings and evidence IDs from inspections.  
   - Decide **approve** if all applicable checks are "consistent"; otherwise, **request_changes**.  

---

#### **Unresolved Cases to Investigate**
- **Check A/B**: Are they always required, or conditional on other attributes (e.g., `supplier_tier`)?  
- **Check C/E**: Do they depend on `settlement_channel` or `data_access`?  
- **Interactions**: Are multiple attributes (e.g., `settlement_channel` + `data_access`) ever combined for a check?  

**Cite**: Trajectory R17 (steps 1–5) provides the only observed evidence for D and F. Other checks remain untested.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

**Observations from Trajectory R18 (Application P1):**
- **Applicable Checks:** A (Entity identity), B (Account ownership), C (Direct settlement documents).
- **Public Attributes:** 
  - `settlement_region`: overseas
  - `settlement_channel`: direct
  - `data_access`: anonymous
  - `onsite_service`: true
  - `supplier_tier`: standard

---

#### **Check Applicability Rules (Provisional):**

1. **Check A (Entity identity):**
   - **Observation:** Applicable in this case.
   - **Possible Conditions:** No direct attribute correlation identified. May depend on other unobserved factors (e.g., presence of a credential). **Unresolved:** Requires more data to confirm if it is always required or conditional on attributes like `onsite_service` or `supplier_tier`.

2. **Check B (Account ownership):**
   - **Observation:** Applicable in this case.
   - **Possible Conditions:** No direct attribute correlation identified. May depend on unobserved factors (e.g., entity ID verification). **Unresolved:** Requires more data to confirm if it is always required or conditional on attributes like `settlement_region` or `settlement_channel`.

3. **Check C (Direct settlement documents):**
   - **Observation:** Applicable when `settlement_channel` is **direct**.
   - **Evidence:** In this case, `settlement_channel` was "direct", and the check was applicable. This aligns with the check’s focus on direct settlement documentation.

4. **Check D (Platform payment authorization):**
   - **Observation:** Not inspected in this case.
   - **Unresolved:** No evidence to determine applicability. May depend on `settlement_channel` being "platform" or other attributes.

5. **Check E (Data processing terms):**
   - **Observation:** Not inspected in this case.
   - **Unresolved:** No evidence to determine applicability. May depend on `data_access` (e.g., "personal" vs. "anonymous").

6. **Check F (Onsite staff credentials):**
   - **Observation:** Not inspected in this case.
   - **Possible Conditions:** May be applicable when `onsite_service` is **true**, but this is unconfirmed. **Unresolved:** Requires more data to validate.

---

#### **Procedure for Future Applications:**
1. **Inspect Checks Based on Attributes:**
   - **Always inspect Check C** if `settlement_channel` is **direct**.
   - **Inspect Check A and B** if unobserved conditions (e.g., credential or entity ID presence) are met.
   - **Inspect Check F** if `onsite_service` is **true** (provisional).

2. **Report Only Applicable Checks:**
   - Include findings and evidence IDs from successful inspections.
   - Use `approve` if all applicable checks are consistent; use `request_changes` if any defective findings are observed.

3. **Preserve Alternative Explanations:**
   - For checks with unresolved conditions (A, B, D, E, F), defer to further inspection if attributes differ from this case.

---

#### **Unresolved Cases:**
- **Check A, B, D, E, F:** No definitive rules inferred from this single example. Further data is required to confirm dependencies on attributes like `data_access`, `supplier_tier`, or unobserved factors. **Do not assume applicability based solely on this trajectory.**
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### **Check Applicability Rules (Based on Trajectory R19)**

1. **Check A (Entity Identity)**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Observation**: In R19, the supplier_tier was "premium", and the check was applied with a reward of **1** (indicating applicability).  
   - **Unconfirmed**: No other conditions (e.g., `data_access` or `onsite_service`) were tested.  
   - **Untested**: Whether this rule holds for `supplier_tier == "standard"`.

2. **Check B (Account Ownership)**  
   - **Applies when**: `data_access == "none"` **and** `onsite_service == false`  
   - **Observation**: In R19, `data_access == "none"` and `onsite_service == false` were true, and the check was applied with a reward of **1**.  
   - **Unconfirmed**: No other combinations of `data_access` and `onsite_service` were tested.  
   - **Untested**: Whether this rule applies if `data_access` is "personal" or "anonymous".

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R19, `settlement_channel == "platform"` (not "direct"), and the check was applied with a reward of **0** (indicating inapplicability).  
   - **Confirmed**: This check does **not** apply when `settlement_channel == "platform"`.  
   - **Untested**: Whether this rule applies for `settlement_region == "domestic"` (not tested here).

4. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R19, `settlement_channel == "platform"` was true, and the check was applied with a reward of **1**.  
   - **Confirmed**: This check applies when `settlement_channel == "platform"`.  
   - **Untested**: Whether this rule depends on `settlement_region` (not tested here).

5. **Check E (Data Processing Terms)**  
   - **No evidence**: Not inspected in R19.  
   - **Untested**: Conditions remain unknown.  

6. **Check F (Onsite Staff Credentials)**  
   - **No evidence**: Not inspected in R19.  
   - **Untested**: Conditions remain unknown.  

---

#### **Procedure for Applying Rules**
1. **Identify public attributes** of the application (e.g., `settlement_channel`, `supplier_tier`, `data_access`, `onsite_service`).  
2. **Apply the above rules** to determine which checks are required.  
3. **Inspect only applicable checks** using `inspect(application_id, check_id)`.  
4. **Submit a report** with findings and evidence IDs for all applicable checks.  
   - Use `submit_report(application_id, report)` with `decision: "approve"` if all findings are "consistent".  
   - Use `decision: "request_changes"` if any finding is "defective".  

---

#### **Key Notes**
- **Single-example limitations**: These rules are provisional and derived from one trajectory (R19). A single example cannot confirm or rule out broader patterns.  
- **Untested possibilities**:  
  - Check C may apply for `settlement_channel == "direct"` (not tested in R19).  
  - Check E/F may depend on `data_access == "personal"` or `onsite_service == true` (not tested).  
- **Material validity**: A defective material (e.g., invalid certificate) may still earn a reward of **1** if the check applies.  

---

#### **Example Application**
For an application with:  
- `settlement_channel == "platform"`  
- `supplier_tier == "premium"`  
- `data_access == "none"`  
- `onsite_service == false`  

**Required checks**: A, B, D (based on rules).  
**Optional checks**: C (inapplicable), E, F (untested).  

This skill must be validated against additional trajectories to confirm generalizability.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**
From the trajectory **R20**, the following checks were applied and their conditions inferred:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: In the example, `settlement_channel` was `"direct"`, and the check was applied (reward=1).  
   - **Ruled out**: Not required if `settlement_channel` is `"platform"` (reward=0 for Check D in the same case).

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In the example, `settlement_channel` was `"direct"`, and the check was inapplicable (reward=0).

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"` (i.e., `"anonymous"` or `"personal"`)  
   - **Evidence**: In the example, `data_access == "personal"`, and the check was applied (reward=1).

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: In the example, `onsite_service == true`, and the check was applied (reward=1).

---

#### **Untested Possibilities**
- **Checks A (Entity identity) and B (Account ownership)**:  
  - **No attribute dependency identified** in the example. Their applicability is not tied to the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
  - **Unresolved**: Whether these checks are always required or conditional on other factors (e.g., `supplier_tier == "premium"`). The example does not provide sufficient data to confirm or rule out attribute-based conditions.

---

#### **Key Constraints**
- **Single example limitation**: The trajectory only includes one application. This prevents confirming "always" or "never" rules for any check.  
- **Material validity vs. applicability**: A defective finding (e.g., Check F's `"onsite_qualification_invalid"`) does not negate the check's applicability (reward=1).  
- **No attribute overlap**: Checks A and B involve entity IDs and names, which are not among the five public attributes. Their applicability may be independent of the attributes or governed by unobserved rules.

---

#### **Procedure for Applying the Rules**
1. **For each check**, evaluate the public attributes of the current application.  
2. **Apply checks** based on the inferred rules:  
   - **C**: If `settlement_channel == "direct"`, inspect.  
   - **D**: If `settlement_channel == "platform"`, inspect.  
   - **E**: If `data_access` is `"anonymous"` or `"personal"`, inspect.  
   - **F**: If `onsite_service == true`, inspect.  
3. **For A and B**: Inspect unconditionally (based on the example), but note that this may require further validation.  
4. **Submit a report** with all applicable checks, their findings, and evidence IDs. Use `request_changes` if any finding is defective.  

---

#### **Unresolved Cases**
- **Checks A and B**: Need additional data to determine if they depend on attributes like `supplier_tier` or are always required.  
- **Interactions between attributes**: No evidence of combined conditions (e.g., `settlement_region` + `data_access`).  

This skill is derived from **trajectory R20**, where the checks were applied with the above conditions. Further observations are needed to refine rules for A and B.
</trajectory_skill>