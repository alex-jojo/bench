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

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R05 (T10)**
**Trajectory ID:** R05  
**Application Attributes:**  
- `settlement_region`: overseas  
- `settlement_channel`: platform  
- `data_access`: anonymous  
- `onsite_service`: false  
- `supplier_tier`: standard  

---

#### **Check A: Entity identity**  
- **Observation:** Applied and rewarded (1).  
- **Evidence:** `applicant_name == credential_name` (both "S1").  
- **Rule Hypothesis:**  
  - **Possibility:** Applies when `settlement_region` is **overseas**.  
  - **Unresolved:** No other data to confirm dependency on attributes.  

---

#### **Check B: Account ownership**  
- **Observation:** Applied and rewarded (1).  
- **Evidence:** Mismatch between `applicant_entity_id` and `account_owner_entity_id`.  
- **Rule Hypothesis:**  
  - **Possibility:** Always applicable (no attribute dependency inferred).  
  - **Unresolved:** No evidence of attribute conditions (e.g., `supplier_tier`, `onsite_service`).  

---

#### **Check C: Direct settlement documents**  
- **Observation:** Not inspected in this trajectory.  
- **Unresolved:** No applicability evidence.  

---

#### **Check D: Platform payment authorization**  
- **Observation:** Applied and rewarded (1).  
- **Evidence:** `authorized_entity_id == applicant_entity_id` and `signature_verified: true`.  
- **Rule Hypothesis:**  
  - **Confirmed:** Applies when `settlement_channel` is **platform**.  

---

#### **Check E: Data processing terms**  
- **Observation:** Applied and rewarded (1).  
- **Evidence:** All required terms (`purpose_limitation`, `access_control`, `deletion`) present.  
- **Rule Hypothesis:**  
  - **Possibility:** Applies when `data_access` is **not "none"** (i.e., "anonymous" or "personal").  

---

#### **Check F: Onsite staff credentials**  
- **Observation:** Not inspected in this trajectory.  
- **Unresolved:** No applicability evidence.  

---

### **Procedure for Applying Rules**
1. **Check D:** If `settlement_channel == platform`, inspect.  
2. **Check E:** If `data_access != none`, inspect.  
3. **Check B:** Always inspect (tentative; requires more data).  
4. **Check A:** Inspect if `settlement_region == overseas` (tentative).  
5. **Other checks (C, F):** No rule inferred; inspect only if attributes suggest relevance (e.g., `onsite_service == true` for F).  

### **Report Submission**  
Include only checks with confirmed applicability (D, E) and tentative checks (A, B) based on current evidence. Use `request_changes` if any finding is defective (e.g., B’s mismatch).  

**Note:** This skill is provisional. Further data is required to confirm rules for checks A, B, C, and F.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

**Established Applicability Rules (from Trajectory R10):**

1. **Check A (Entity identity):**  
   - **Applicable when:** The supplier's name matches the credential name.  
   - **Observation:** In R10, `supplier_name` ("S1") matched the `credential_name` ("S1").  
   - **Evidence:** `evidence_id: V3` confirmed consistency.  
   - **Unresolved:** No dependency on public attributes is clear (supplier name is not a public attribute). This may always apply or depend on other factors not tested here.

2. **Check B (Account ownership):**  
   - **Applicable when:** The applicant’s entity ID matches the account owner’s entity ID.  
   - **Observation:** In R10, `applicant_entity_id` ("U1") matched `account_owner_entity_id` ("U1").  
   - **Evidence:** `evidence_id: V1` confirmed consistency.  
   - **Unresolved:** No explicit dependency on public attributes (e.g., `data_access` or `supplier_tier`) is confirmed. Could be always required or triggered by data access levels.

3. **Check E (Data processing terms):**  
   - **Applicable when:** `data_access` is "personal" and the required terms (purpose limitation, access control, deletion) are present.  
   - **Observation:** In R10, `data_access` was "personal," and all three terms were present.  
   - **Evidence:** `evidence_id: V2` confirmed consistency.  
   - **Unresolved:** Whether this applies only when `data_access` is "personal" or also for "anonymous" is untested.

---

**Untested Possibilities (from Trajectory R10):**

- **Check C (Direct settlement documents):**  
  - **Possibility:** May apply when `settlement_channel` is "direct" and `settlement_region` is "domestic" (as in R10).  
  - **Status:** Not inspected in this trajectory. No evidence to confirm or rule out.

- **Check D (Platform payment authorization):**  
  - **Possibility:** May apply when `settlement_channel` is "platform."  
  - **Status:** Not inspected in this trajectory. No evidence to confirm or rule out.

- **Check F (Onsite staff credentials):**  
  - **Possibility:** May apply when `onsite_service` is `true`.  
  - **Status:** Not inspected in this trajectory (R10 had `onsite_service: false`). No evidence to confirm or rule out.

---

**Policy Constraints:**

- Each check depends on **at most two** public attributes (e.g., `data_access`, `settlement_channel`, `supplier_tier`, etc.).  
- **No check is universally required** (e.g., Check A may not apply if names differ, but this was not tested here).  
- **Material defects** (e.g., missing terms in Check E) can still earn a reward of 1 if inspected, but the report must decide `approve` or `request_changes` based on findings.

---

**Procedure for Future Applications:**

1. **Inspect Check A** if the supplier’s name is provided (not confirmed by attributes, but always tested in this example).  
2. **Inspect Check B** if entity IDs are present (always tested here).  
3. **Inspect Check E** if `data_access` is "personal."  
4. **Inspect Checks C, D, F** based on:  
   - **C:** If `settlement_channel` is "direct."  
   - **D:** If `settlement_channel` is "platform."  
   - **F:** If `onsite_service` is `true`.  

**Decision Rule:**  
- Use `approve` if all applicable checks are "consistent."  
- Use `request_changes` if any applicable check is "defective."  

**Caveat:** This skill is provisional. Additional trajectories are needed to confirm dependencies for Checks C, D, and F, and to resolve ambiguities in Checks A and B.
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