<trajectory_skill id="R01">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R01)**

1. **Check A (Entity Identity):**  
   - **Applies when:** The applicant's name matches the credential name.  
   - **Observation:** In R01, `supplier_name` ("S1") matched the credential name ("S1").  
   - **Unresolved:** No evidence of when this check is *not* required. Could depend on other attributes (e.g., `supplier_tier`), but no data to confirm.  

2. **Check B (Account Ownership):**  
   - **Applies when:** The applicant's entity ID matches the account owner's entity ID.  
   - **Observation:** In R01, both IDs were "U1".  
   - **Unresolved:** No data on scenarios where this check is inapplicable. Could be tied to `supplier_tier` or `data_access`, but unconfirmed.  

3. **Check C (Direct Settlement Documents):**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In R01, `settlement_channel` was "direct", and the check passed.  
   - **Evidence:** This is the only confirmed condition for this check.  

4. **Check D (Platform Payment Authorization):**  
   - **Unresolved:** Not inspected in R01. Likely inapplicable when `settlement_channel` is **direct** (as in R01), but unconfirmed.  
   - **Untested possibility:** May apply when `settlement_channel` is **platform**.  

5. **Check E (Data Processing Terms):**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** In R01, `data_access` was "personal", and the check passed.  
   - **Evidence:** This is the only confirmed condition for this check.  

6. **Check F (Onsite Staff Credentials):**  
   - **Unresolved:** Not inspected in R01. Likely inapplicable when `onsite_service` is **false** (as in R01), but unconfirmed.  
   - **Untested possibility:** May apply when `onsite_service` is **true**.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes:**  
   - Use `inspect` for **C** (if `settlement_channel` is direct), **E** (if `data_access` is personal), and others if attributes align with unresolved conditions.  
   - Skip **D** and **F** if `settlement_channel` is direct or `onsite_service` is false, respectively, but confirm with inspection if required.  

2. **Submit report:**  
   - Include findings from applicable checks (e.g., **A, B, C, E** in R01).  
   - Use `submit_report` with `decision: "approve"` if all findings are "consistent".  

---

#### **Limitations and Unresolved Cases**
- **Single-trajectory bias:** Rules are provisional; additional data is needed to confirm conditions for **A, B, D, F**.  
- **No evidence for "never" rules:** For example, **D** might be required in other scenarios (e.g., `settlement_channel` = "platform"), but this is untested.  
- **Material validity vs. applicability:** A defective material (e.g., invalid document) can still earn a reward, but does not determine applicability.  

**Cite:** Trajectory R01 (steps 1–5) confirms **C** and **E** rules. Other checks require further data.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R02)**

1. **Check C: Direct Settlement Documents**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: In R02, the check was rewarded `1` (applies) for `settlement_channel: "direct"`.  
   - **Untested**: Whether this applies to `settlement_channel: "platform"` (requires further data).

2. **Check D: Platform Payment Authorization**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In R02, the check was rewarded `0` (does not apply) for `settlement_channel: "direct"`.  
   - **Untested**: Whether this applies to `settlement_channel: "platform"` (requires further data).

3. **Check E: Data Processing Terms**  
   - **Applies when**: `data_access != "none"` (i.e., `"anonymous"` or `"personal"`)  
   - **Evidence**: In R02, the check was rewarded `0` (does not apply) for `data_access: "none"`.  
   - **Untested**: Whether this applies to `data_access: "anonymous"` or `"personal"` (requires further data).

4. **Check F: Onsite Staff Credentials**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: In R02, the check was rewarded `0` (does not apply) for `onsite_service: false`.  
   - **Untested**: Whether this applies to `onsite_service: true` (requires further data).

5. **Check A: Entity Identity**  
   - **Unresolved**: No clear dependency on attributes. Rewarded `1` in R02, but no attributes (e.g., `supplier_name`, `credential_name`) are explicitly tied to the five public attributes.  
   - **Note**: Cannot infer a rule from this single example.

6. **Check B: Account Ownership**  
   - **Unresolved**: Rewarded `1` in R02, but no attributes (e.g., `applicant_entity_id`, `account_owner_entity_id`) are explicitly tied to the five public attributes.  
   - **Note**: Cannot infer a rule from this single example.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - Use **Check C** if `settlement_channel == "direct"`.
   - Use **Check D** if `settlement_channel == "platform"`.
   - Use **Check E** if `data_access != "none"`.
   - Use **Check F** if `onsite_service == true`.
   - **Check A** and **Check B** are always inspected (due to reward `1` in R02), but their conditions remain unresolved.

2. **Submit report**:
   - Include only checks that were **successfully inspected** (with `finding: "consistent"` or `defective`).
   - If any check has a **defective finding**, set `decision: "request_changes"`.  
   - Otherwise, set `decision: "approve"`.

---

#### **Unresolved Cases**
- **Check A** and **Check B**: No attribute dependencies can be inferred from this trajectory. Requires additional examples to determine applicability rules.  
- **Check D**, **E**, and **F**: Rules are inferred from this trajectory but require validation against other applications (e.g., `settlement_channel: "platform"`, `data_access: "personal"`, `onsite_service: true`).  

#### **Citations**
- Trajectory R02, steps 1–6: Observations for checks A–F and their rewards.  
- Policy constraints: Each check depends on at most two attributes (per environment instructions).  

--- 

**Note**: This skill is provisional and must be validated against additional trajectories.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Conditions (Trajectory R11)**

**Check A (Entity Identity):**  
- **Observed Condition:** Applicable when the applicant's name matches the credential name (e.g., `applicant_name == credential_name`).  
- **Evidence:** Reward `1` for first inspection.  
- **Unresolved:** No data on mismatch cases (e.g., `applicant_name != credential_name`).  

**Check B (Account Ownership):**  
- **Observed Condition:** Applicable when the applicant's entity ID differs from the account owner's ID (e.g., `applicant_entity_id != account_owner_entity_id`).  
- **Evidence:** Reward `1` for first inspection (mismatch detected).  
- **Unresolved:** No data on cases where `applicant_entity_id == account_owner_entity_id`.  

**Check C (Direct Settlement Documents):**  
- **Untested Possibility:** May apply when `settlement_channel == "direct"`.  
- **Ruled Out:** Not required when `settlement_channel == "platform"` (as in this case).  

**Check D (Platform Payment Authorization):**  
- **Observed Condition:** Applicable when `settlement_channel == "platform"`.  
- **Evidence:** Reward `1` for first inspection (authorization verified).  

**Check E (Data Processing Terms):**  
- **Observed Condition:** Applicable when `data_access == "personal"` (terms for deletion, access control, and purpose limitation were present).  
- **Unresolved:** No data on `data_access == "anonymous"` or `"none"`.  

**Check F (Onsite Staff Credentials):**  
- **Observed Condition:** Applicable when `onsite_service == true`.  
- **Evidence:** Reward `1` for first inspection (staff credentials verified).  

---

#### **Procedure for Applying Rules**  
1. **Identify Attributes:** Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Check Applicability:**  
   - **A:** Inspect if `applicant_name` matches credential name (requires material access).  
   - **B:** Inspect if `applicant_entity_id` matches `account_owner_entity_id`.  
   - **C:** Skip if `settlement_channel == "platform"`; inspect if `settlement_channel == "direct"`.  
   - **D:** Inspect if `settlement_channel == "platform"`.  
   - **E:** Inspect if `data_access == "personal"` (or `"anonymous"` if tested).  
   - **F:** Inspect if `onsite_service == true`.  
3. **Submit Report:** Include only applicable checks with their findings and evidence IDs. If any finding is defective (e.g., `account_owner_mismatch`), set `decision: "request_changes"`.  

---

#### **Unresolved Cases**  
- **Check C:** No evidence for `settlement_channel == "direct"` or `data_access` dependencies.  
- **Check E:** No evidence for `data_access == "anonymous"` or `"none"`.  
- **Check A/B:** No evidence for mismatch scenarios (e.g., `applicant_name != credential_name` or `applicant_entity_id == account_owner_entity_id`).  

**Note:** This skill is provisional and requires additional trajectories to confirm or refute conditions for untested attributes.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules (Confirmed from Observations)**
1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Observation:** In trajectory R13 (step 2), check C was applied and rewarded (1) for an application with `settlement_channel: "direct"`.  
   - **Evidence:** The check verified document validity for direct settlements.

2. **Check F (Onsite staff credentials)**  
   - **Does not apply when:** `onsite_service == false`  
   - **Observation:** In trajectory R13 (no inspection), check F was not performed for an application with `onsite_service: false`.  
   - **Evidence:** The absence of onsite service likely excludes the need for staff credential verification.

3. **Check B (Account ownership)**  
   - **Unresolved condition:** No clear attribute dependency.  
   - **Observation:** Check B was applied (reward 1) in trajectory R13, but the attributes (`settlement_region: "domestic"`, `settlement_channel: "direct"`) do not directly correlate with its requirement.  
   - **Possibility:** May depend on account ownership rules unrelated to the five public attributes (e.g., internal system flags).

#### **Untested Possibilities**
- **Check A (Entity identity):**  
  - **Unresolved:** No attribute dependency inferred. Applied in R13 but no attribute (e.g., `supplier_name`) was explicitly tied to its requirement.  
  - **Possibility:** Always required, or dependent on `supplier_tier` (e.g., premium tiers).

- **Check D (Platform payment authorization):**  
  - **Unresolved:** Not tested in R13 (application used `settlement_channel: "direct"`).  
  - **Possibility:** Required when `settlement_channel == "platform"`.

- **Check E (Data processing terms):**  
  - **Unresolved:** Not tested in R13 (application had `data_access: "anonymous"`).  
  - **Possibility:** Required when `data_access == "personal"` or `data_access == "anonymous"`.

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes:**  
   - **Check C** if `settlement_channel == "direct"`.  
   - **Check F** if `onsite_service == true`.  
   - **Check B, A, D, E** require further evidence to determine attribute dependencies.  

2. **Report only applicable checks:**  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding** (e.g., `account_owner_mismatch` in R13), submit `request_changes`.  

3. **Preserve alternatives:**  
   - Do not assume rules for untested checks (e.g., D, E, A).  
   - Use remaining calls to inspect ambiguous checks if budget allows.  

#### **Key Constraints**
- **No single example establishes a rule** (e.g., Check A’s applicability remains unresolved).  
- **Defective material** (e.g., `account_owner_mismatch`) may still earn a reward (1) if the check applies.  
- **Final decision** is `approve` only if all applicable checks have non-defective findings.  

**Citations:**  
- Trajectory R13 (step 2 for Check C, step 3 for Check B).  
- Policy constraints from initial instructions (max two attributes per check).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Review Checks

**Applicability Rules Derived from Trajectory R19 (T08):**

1. **Check A (Entity Identity)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Always required, regardless of attributes.  
   - **Evidence**: No public attributes directly tie to this check, but it was inspected in this case.  
   - **Unresolved**: Cannot confirm dependency on attributes due to limited data.

2. **Check B (Account Ownership)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Required when `supplier_tier` is **premium**.  
   - **Evidence**: In R19, `supplier_tier` was "premium".  
   - **Unresolved**: No other trajectories confirm this rule.

3. **Check C (Direct Settlement Documents)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Required when `settlement_channel` is **direct**.  
   - **Evidence**: In R19, `settlement_channel` was "direct".  
   - **Unresolved**: No counterexamples observed.

4. **Check D (Platform Payment Authorization)**  
   - **Observation**: Not inspected in R19.  
   - **Rule**: **Unresolved**. No evidence from this trajectory.  
   - **Unresolved**: Requires further data to determine dependency on attributes.

5. **Check E (Data Processing Terms)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Required when `data_access` is **anonymous** or **personal**.  
   - **Evidence**: In R19, `data_access` was "anonymous".  
   - **Unresolved**: Cannot confirm if "none" excludes this check.

6. **Check F (Onsite Staff Credentials)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Required when `onsite_service` is **true**.  
   - **Evidence**: In R19, `onsite_service` was "true".  
   - **Unresolved**: No counterexamples observed.

---

### Procedure for Applying Rules and Submitting Reports

1. **Inspect Checks Based on Public Attributes**:  
   - Use the above rules to determine which checks apply to the current application.  
   - Example: If `settlement_channel` is "direct", inspect **Check C**.

2. **Record Findings and Evidence IDs**:  
   - For each applicable check, use `inspect(application_id, check_id)` to retrieve findings and evidence IDs.  
   - Example: For **Check E**, if `data_access` is "anonymous", inspect and record the result.

3. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - If any finding is defective (e.g., "data_terms_missing"), set `decision` to `request_changes`.  
   - Example: In R19, **Check E** had a defective finding, so the decision was `request_changes`.

---

### Notes

- **Unresolved Cases**:  
  - **Check D** requires further data to determine its applicability.  
  - **Check A** may always apply, but this cannot be confirmed with the current evidence.  

- **Limitations**:  
  - A single trajectory cannot confirm "always" or "never" rules.  
  - Alternative explanations (e.g., Check B depending on other attributes) remain possible.  

- **Citations**:  
  - Trajectory R19 (T08) provides the only observed evidence for checks A, B, C, E, and F.  
  - No evidence exists for Check D in this dataset.
</trajectory_skill>