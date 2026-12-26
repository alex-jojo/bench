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