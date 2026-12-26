<trajectory_skill id="R02">


### Provisional Skill for Supplier Review in PR01_multi_v1

**Applicability Rules for Checks (Based on Trajectory R02):**

1. **Check A (Entity identity):**  
   - **Applicable when:** Always required (observed as applicable in this case, but no attributes directly linked; further data needed to confirm dependency).  
   - **Observation:** Reward = 1 (applicable) in R02, where `settlement_region` was `overseas`.  
   - **Unresolved:** No clear attribute dependency identified. May require confirmation with additional cases.

2. **Check B (Account ownership):**  
   - **Applicable when:** Always required (observed as applicable in this case, but no attributes directly linked; further data needed).  
   - **Observation:** Reward = 1 (applicable) in R02, where `data_access` was `anonymous`.  
   - **Unresolved:** No clear attribute dependency identified. May require confirmation with additional cases.

3. **Check C (Direct settlement documents):**  
   - **Applicable when:** `settlement_channel` is `direct`.  
   - **Observation:** Reward = 0 (inapplicable) in R02, where `settlement_channel` was `platform`.  
   - **Evidence:** Inapplicable when `settlement_channel` is not `direct`.

4. **Check D (Platform payment authorization):**  
   - **Applicable when:** `settlement_channel` is `platform`.  
   - **Observation:** Reward = 1 (applicable) in R02, where `settlement_channel` was `platform`.  
   - **Evidence:** Applicable when `settlement_channel` is `platform`.

5. **Check E (Data processing terms):**  
   - **Applicable when:** `data_access` is `anonymous` or `personal`.  
   - **Observation:** Reward = 1 (applicable) in R02, where `data_access` was `anonymous`.  
   - **Unresolved:** Not tested for `data_access` = `personal` (requires further data).

6. **Check F (Onsite staff credentials):**  
   - **Applicable when:** `onsite_service` is `true`.  
   - **Observation:** Reward = 0 (inapplicable) in R02, where `onsite_service` was `false`.  
   - **Evidence:** Inapplicable when `onsite_service` is `false`.

---

### Procedure for Applying Rules and Submitting Reports:

1. **Inspect Checks Based on Attributes:**  
   - Use the above rules to determine which checks are required for the current application.  
   - Example: If `settlement_channel` is `platform`, inspect **Check D**. If `onsite_service` is `true`, inspect **Check F**.

2. **Perform Inspections:**  
   - Call `inspect(application_id, check_id)` for each applicable check.  
   - Record `finding` and `evidence_id` from the tool response.

3. **Submit Report:**  
   - Use `submit_report(application_id, report)` with:  
     - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id` for each applicable check.  
     - `decision`: `approve` if all findings are consistent; `request_changes` if any finding is defective (e.g., `account_owner_mismatch`).

4. **Handle Unresolved Cases:**  
   - If no attributes clearly trigger a check (e.g., **Check A** or **B**), defer to the observed applicability in this case (reward = 1) but note that further data is needed to confirm dependencies.

---

### Key Observations from R02:
- **Check C** was inapplicable because `settlement_channel` was `platform`.  
- **Check D** was applicable because `settlement_channel` was `platform`.  
- **Check F** was inapplicable because `onsite_service` was `false`.  
- **Check E** was applicable because `data_access` was `anonymous`.  

**Unresolved Cases:**  
- **Check A** and **Check B** require additional data to determine attribute dependencies.  
- **Check E** needs testing for `data_access` = `personal` to confirm applicability.  

This skill is provisional and should be refined with more trajectories.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules (Inferred from Trajectory R05)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (reward = 1).  
   - **Conditions**: No definitive rule inferred due to limited data. The supplier_tier was **premium** and onsite_service was **true**, but this single example cannot confirm a dependency.  
   - **Unresolved**: Requires further data to determine if tied to `supplier_tier` or `onsite_service`.

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward = 1).  
   - **Conditions**: Likely required when **data_access = personal** (as in this case).  
   - **Evidence**: The mismatch was flagged, but the check was still applicable.  
   - **Unresolved**: Could also depend on `supplier_tier` or other attributes.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved**: No evidence for applicability. Could depend on `settlement_region` or `settlement_channel`.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (reward = 1).  
   - **Conditions**: Required when **settlement_channel = platform** (as in this case).  
   - **Evidence**: Authorization checks are tied to platform-based payments.

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (reward = 1).  
   - **Conditions**: Required when **data_access = personal** (as in this case).  
   - **Evidence**: Terms like purpose limitation and deletion are mandatory for personal data.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (reward = 1).  
   - **Conditions**: Required when **onsite_service = true** (as in this case).  
   - **Evidence**: Credential verification is mandatory for onsite staff.

---

#### **Procedure for Future Applications**

1. **Inspect checks based on attributes**:  
   - Use the inferred rules to select applicable checks.  
   - Example: If `data_access = personal`, inspect **B** and **E**. If `settlement_channel = platform`, inspect **D**. If `onsite_service = true`, inspect **F**.

2. **Handle unresolved cases**:  
   - For **Check A** and **Check C**, inspect if attributes match any observed conditions (e.g., `supplier_tier = premium` for A).  
   - Avoid assuming rules not supported by evidence.

3. **Report findings**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., **B** in this case).  

---

#### **Key Notes**  
- **Untested Possibilities**:  
  - Check C (no data).  
  - Check A (requires more examples to confirm dependency).  
- **Confirmed Rules**:  
  - D, E, F are tied to `settlement_channel`, `data_access`, and `onsite_service`, respectively.  
  - B likely depends on `data_access = personal`.  
- **Do Not Assume**: A single example cannot establish "always" or "never" rules. Revisit with more data.  

**Trajectory Reference**: R05 (steps 1–5, reward = 1 for checks D, E, F).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Supplier Application Review Policy

#### **Observed Applicability Rules (from trajectory R06)**

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In R06, `settlement_channel` was `"platform"`, and the check was applied with reward 1.  
   - **Unresolved**: No data on whether this check is required for `settlement_channel == "direct"`.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"`  
   - **Evidence**: In R06, `data_access` was `"anonymous"` (non-"none"), and the check was applied with reward 1.  
   - **Unresolved**: No data on whether this check is required for `data_access == "none"`.

3. **Check A (Entity identity)**  
   - **Applies always?**  
   - **Evidence**: Applied in R06 with reward 1, but no attributes directly linked to this check (supplier name is not a public attribute).  
   - **Unresolved**: Cannot confirm dependency on any attributes; may be universally required.

4. **Check B (Account ownership)**  
   - **Applies always?**  
   - **Evidence**: Applied in R06 with reward 1, but no attributes directly linked to this check (account owner ID is not a public attribute).  
   - **Unresolved**: Cannot confirm dependency on any attributes; may be universally required.

---

#### **Untested Possibilities vs. Ruled-Out Cases**

- **Untested**:  
  - Whether checks C (Direct settlement documents) and F (Onsite staff credentials) are required for any attributes.  
  - Whether checks A and B are conditional on attributes like `supplier_tier` or `onsite_service`.  

- **Ruled Out**:  
  - No evidence suggests checks D or E are required for attributes outside their observed conditions (e.g., `settlement_channel == "direct"` or `data_access == "none"`).  

---

#### **Procedure for Applying Rules**

1. **Inspect checks D and E first** based on observed attributes:  
   - If `settlement_channel == "platform"`, inspect D.  
   - If `data_access != "none"`, inspect E.  

2. **Inspect checks A and B** unconditionally (as no attributes are known to trigger them).  

3. **For checks C and F**:  
   - No evidence from this trajectory; defer until additional data is available.  

4. **Submit report**:  
   - Include findings for all applicable checks (e.g., D, E, A, B in R06).  
   - Use `request_changes` if any finding is defective (e.g., B's `account_owner_mismatch` in R06).  

---

#### **Caveats**

- **Single-trajectory limitations**: Cannot confirm universal rules for checks A and B.  
- **No data on checks C and F**: Their applicability remains unresolved.  
- **Preserve alternatives**: For example, check A might depend on `supplier_tier == "premium"` (as in R06), but this is unverified.  

**Cite**: Trajectory R06, steps 1–5.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Supplier Application Review Rules

#### Applicability Rules for Checks
Each check is evaluated based on the application's attributes. Observations from trajectory **R08** establish the following conditions:

---

**A. Entity identity**  
- **Applicable:** Always required (reward = 1 in this case).  
- **Observation:** The applicant's name matched the credential (`supplier_name == credential_name`).  
- **Unresolved:** No attributes explicitly trigger this check, but it was rewarded as applicable. May be a fixed requirement.

---

**B. Account ownership**  
- **Applicable:** Always required (reward = 1 in this case).  
- **Observation:** Applicant and account owner entity IDs matched (`applicant_entity_id == account_owner_entity_id`).  
- **Unresolved:** No attributes explicitly trigger this check. May be a fixed requirement, but further data is needed to confirm.

---

**C. Direct settlement documents**  
- **Applicable:** When `settlement_channel == "direct"`.  
- **Observation:** Reward = 1 for this application (`settlement_channel: "direct"`).  
- **Confirmed:** Documents were valid (certificate number, issuer verification, and date validity).

---

**D. Platform payment authorization**  
- **Applicable:** When `settlement_channel == "platform"`.  
- **Observation:** Reward = 0 for this application (`settlement_channel: "direct"`).  
- **Confirmed:** Not required for direct settlements.

---

**E. Data processing terms**  
- **Applicable:** When `data_access == "personal"`.  
- **Observation:** Reward = 1 for this application (`data_access: "personal"`).  
- **Confirmed:** Terms for purpose limitation, access control, and deletion were present.

---

**F. Onsite staff credentials**  
- **Applicable:** When `onsite_service == true AND supplier_tier == "premium"`.  
- **Observation:** Reward = 0 for this application (`onsite_service: true`, `supplier_tier: "standard"`).  
- **Unresolved:** No other examples provided to confirm this rule. May require further validation.

---

### Procedure for Applying Rules
1. **Check A & B:** Include always, regardless of attributes.  
2. **Check C:** Include if `settlement_channel == "direct"`.  
3. **Check D:** Include if `settlement_channel == "platform"`.  
4. **Check E:** Include if `data_access == "personal"`.  
5. **Check F:** Include only if `onsite_service == true` **and** `supplier_tier == "premium"`.  

### Report Submission
- Include **only** checks with confirmed applicability (A, B, C, E in this case).  
- Use findings and evidence IDs from successful inspections.  
- Decision: `approve` if all applicable checks are consistent; `request_changes` if any defective findings are found.  

### Unresolved Cases
- **A & B:** No attributes explicitly trigger these checks. Further data is needed to confirm if they are always required.  
- **F:** Rule inferred from one example. Additional applications with `supplier_tier == "premium"` are needed to confirm.  

**Trajectory Reference:**  
- **R08** (Steps 1–6): Observations for checks A–F.  
- **R08** (Step 7): Report submission with checks A, C, E (omitted B, D, F).  

--- 

This skill is provisional and must be refined with additional data.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R17)**
1. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Evidence:** In R17, the application had `settlement_channel: "platform"`, and the inspection for Check D was rewarded (`reward: 1`). The finding was "consistent," indicating the check was required and valid.  
   - **Untested possibilities:** No evidence for other `settlement_channel` values (e.g., "direct").  

2. **Check A (Entity identity)**  
   - **Applies when:** `onsite_service == true`  
   - **Evidence:** In R17, `onsite_service: true`, and Check A was inspected with `reward: 1`. The finding was "consistent," suggesting the check was required.  
   - **Untested possibilities:** No evidence for `onsite_service == false`.  

3. **Check B (Account ownership)**  
   - **Applies when:** `data_access == "none"`  
   - **Evidence:** In R17, `data_access: "none"`, and Check B was inspected with `reward: 1`. The finding was "consistent," implying the check was required.  
   - **Untested possibilities:** No evidence for `data_access: "anonymous"` or `"personal"`.  

4. **Checks C, E, F**  
   - **No evidence of applicability** in R17. These checks were not inspected, so their conditions remain unresolved.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes:**  
   - For `settlement_channel: "platform"`, inspect Check D.  
   - For `onsite_service: true`, inspect Check A.  
   - For `data_access: "none"`, inspect Check B.  
2. **Submit report with findings:**  
   - Include only applicable checks (A, B, D in R17).  
   - Use `decision: approve` if all findings are "consistent."  
   - Use `decision: request_changes` if any finding is "defective."  

---

#### **Unresolved Cases**
- **Check C (Direct settlement documents):** No evidence for applicability. Could depend on `settlement_region` or `settlement_channel: "direct"`, but untested.  
- **Check E (Data processing terms):** No evidence. May depend on `data_access` (e.g., "personal") or `supplier_tier`.  
- **Check F (Onsite staff credentials):** No evidence. May depend on `onsite_service: true` (but Check A already covers entity identity).  

---

#### **Caveats**
- **Single-episode limitations:** Rules are provisional and require validation across multiple applications.  
- **No conflicts observed:** All inspected checks in R17 were applicable and valid.  
- **Material validity vs. applicability:** A defective material (e.g., invalid signature) does not negate applicability (reward still 1 for valid inspection).  

**Cite:** Trajectory R17 (steps 1–4).
</trajectory_skill>