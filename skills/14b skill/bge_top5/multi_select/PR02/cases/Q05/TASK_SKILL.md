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