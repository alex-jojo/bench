<trajectory_skill id="R01">


### Provisional Skill for Supplier Review Policy

#### Applicability Rules Inferred
From the trajectory **R01** (steps 1–4), the following observations establish partial rules:

1. **Check D (Platform payment authorization)**  
   - **Applicable only when** `settlement_channel == "platform"`.  
   - In **R01**, `settlement_channel` was `"direct"`, and the first inspection of check D earned **reward 0**, indicating the check was **not required**. This aligns with the rule that the check applies **only when** the settlement channel is platform.

2. **Unresolved Conditions**  
   - **Checks A, B, C, E, F** lack sufficient evidence to define their applicability rules.  
   - For example, **check A (Entity identity)** was applied in **R01** (reward 1), but no attributes (e.g., `supplier_tier`, `data_access`) were explicitly tied to its requirement.  
   - **Check B (Account ownership)** was also applied in **R01** (reward 1), but no attribute dependency is evident from this single instance.

#### Untested vs. Ruled-Out Possibilities
- **Untested**:  
  - Whether checks A/B/C/E/F depend on attributes like `supplier_tier`, `data_access`, or `onsite_service`.  
  - Whether checks C, E, or F are required for applications with `onsite_service == true` or `data_access == "personal"`.  
- **Ruled Out**:  
  - Check D is **not required** when `settlement_channel == "direct"` (as in **R01**).  
  - A single example (e.g., **R01**) cannot confirm **always/never** rules for any check (per task instructions).

#### Procedure for Applying Rules
1. **Inspect check D** only if `settlement_channel == "platform"`.  
2. For other checks (A, B, C, E, F), **inspect all** (as their applicability conditions remain unresolved).  
3. Submit a report including **all applicable checks** (based on observed rewards and unresolved rules), their findings, and evidence IDs.  
4. Use `approve` only if **all applicable checks** have non-defective findings; otherwise, use `request_changes`.

#### Cited Evidence
- **Check D**: Trajectory **R01**, step 3 (reward 0 for `settlement_channel == "direct"`).  
- **Other checks**: No evidence links their applicability to specific attributes in **R01**.  

#### Notes
- This skill is provisional. Additional trajectories are needed to resolve dependencies for checks A, B, C, E, and F.  
- Avoid assuming always/never rules for unresolved checks.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Based on the provided trajectory **R02**, the following applicability rules are inferred for each check. Unresolved conditions are noted where insufficient data exists.

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (`reward: 1`).  
   - **Rule**: Likely **always required** regardless of attributes (no attributes explicitly linked).  
   - **Unresolved**: No other examples to confirm this.  

2. **Check B (Account ownership)**  
   - **Observation**: Applied in this case (`reward: 1`).  
   - **Rule**: Likely **always required** (no attributes explicitly linked).  
   - **Unresolved**: No other examples to confirm this.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: **Not applicable** (`reward: 0`) because `settlement_channel` is **platform**.  
   - **Rule**: Required **only when** `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory R02, step 6 (`settlement_channel: platform` → `reward: 0`).  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied in this case (`reward: 1`).  
   - **Rule**: Required **only when** `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory R02, step 4 (`settlement_channel: platform` → `reward: 1`).  

5. **Check E (Data processing terms)**  
   - **Observation**: Applied in this case (`reward: 1`).  
   - **Rule**: Required **when** `data_access` is **anonymous** or **personal**.  
   - **Evidence**: Trajectory R02, step 1 (`data_access: anonymous` → `reward: 1`).  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: **Not applicable** (`reward: 0`) because `onsite_service` is **false**.  
   - **Rule**: Required **only when** `onsite_service` is **true**.  
   - **Evidence**: Trajectory R02, step 2 (`onsite_service: false` → `reward: 0`).  

---

#### **Procedure for Applying Rules**
1. **Review the application's public attributes**:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on the above rules:  
   - **Always apply A and B** (tentative).  
   - **Apply C** if `settlement_channel: direct`.  
   - **Apply D** if `settlement_channel: platform`.  
   - **Apply E** if `data_access: anonymous` or `personal`.  
   - **Apply F** if `onsite_service: true`.  

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
   - Record `finding` and `evidence_id` from the tool response.  

4. **Submit a report** with:  
   - All applicable checks (with their findings and evidence IDs).  
   - Decision: `approve` if all findings are `consistent`; `request_changes` if any finding is defective.  

---

#### **Unresolved Cases**
- **Checks A and B**: No attributes explicitly tied to their applicability. Requires more data to confirm if they are always required or depend on other factors.  
- **Check E**: Confirmed for `data_access: anonymous`, but not tested for `data_access: personal`.  

---

#### **Example Application**
For the application in **R02** (`settlement_channel: platform`, `data_access: anonymous`, `onsite_service: false`):  
- **Applicable checks**: A, B, D, E.  
- **Report**: Include findings for A, B, D, E. Decision: `request_changes` due to B's `account_owner_mismatch`.  

**Cite**: Trajectory R02, steps 1–6.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R03)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in R03 (reward=1).  
   - **Attribute Context**: Not directly tied to the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
   - **Unresolved Condition**: Requires further data to determine dependency on attributes. May be **always required** or conditionally tied to unobserved factors (e.g., supplier_name vs. credential_name).  

2. **Check B (Account ownership)**  
   - **Observation**: Applied in R03 (reward=1).  
   - **Attribute Context**: Not directly tied to the five public attributes.  
   - **Unresolved Condition**: Similar to Check A; dependency on attributes is unclear. May be **always required** or tied to unobserved entity ID matching rules.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Inspected in R03 (reward=0).  
   - **Attribute Context**: **settlement_channel = "direct"**.  
   - **Inference**: **Not required** when `settlement_channel = "direct"`.  
   - **Untested Possibility**: May be required if `settlement_channel = "platform"` (not tested in this case).  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in R03.  
   - **Unresolved Condition**: Likely required when `settlement_channel = "platform"` (inverse of Check C).  
   - **Untested Possibility**: Could be required for platform-based settlements.  

5. **Check E (Data processing terms)**  
   - **Observation**: Not inspected in R03.  
   - **Attribute Context**: `data_access = "none"`.  
   - **Inference**: **Not required** when `data_access = "none"`.  
   - **Untested Possibility**: May be required if `data_access = "anonymous"` or `"personal"`.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not inspected in R03.  
   - **Attribute Context**: `onsite_service = false`.  
   - **Inference**: **Not required** when `onsite_service = false`.  
   - **Untested Possibility**: May be required if `onsite_service = true`.  

---

#### **Procedure for Applying Rules**

1. **Inspect Checks Based on Attributes**:  
   - **Check C**: Inspect if `settlement_channel = "platform"`.  
   - **Check D**: Inspect if `settlement_channel = "platform"`.  
   - **Check E**: Inspect if `data_access ≠ "none"`.  
   - **Check F**: Inspect if `onsite_service = true`.  
   - **Check A & B**: Always inspect (unresolved dependency; no attribute-based rule inferred).  

2. **Submit Report**:  
   - Include findings for **all applicable checks** (e.g., Check C if `settlement_channel = "platform"`).  
   - Use `approve` if all findings are consistent; use `request_changes` if any defective material is found.  

---

#### **Unresolved Cases**  
- **Check A & B**: No attribute-based rule inferred. May require additional data or explicit policy clarification.  
- **Check D**: Untested possibility (assumed inverse of Check C).  
- **Check E & F**: Hypothesized rules based on single attribute values; need more examples to confirm.  

**Cited Trajectory**: R03 (step 3 for Check C, reward=0).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R04**, the following rules are inferred for each check. Unresolved conditions are noted where evidence is insufficient.

---

**A. Entity identity**  
- **Observation**: Applied (reward=1) when `supplier_name` matched the credential name.  
- **Attribute Link**: Unclear. No public attribute directly ties to this check.  
- **Unresolved**: Requires further data to determine dependency on attributes like `supplier_tier` or others.

**B. Account ownership**  
- **Observation**: Applied (reward=1) when `applicant_entity_id` matched the account owner's ID.  
- **Attribute Link**: Unclear. No public attribute directly ties to this check.  
- **Unresolved**: Requires further data to determine dependency on attributes like `supplier_tier` or others.

**C. Direct settlement documents**  
- **Observation**: Applied (reward=1) when `settlement_channel` was **direct**.  
- **Rule**: ✅ Required if `settlement_channel == "direct"`.  
- **Evidence**: Trajectory R04, step 6 (reward=1).

**D. Platform payment authorization**  
- **Observation**: Not applied (reward=0) when `settlement_channel` was **direct**.  
- **Rule**: ✅ Required if `settlement_channel == "platform"`.  
- **Evidence**: Trajectory R04, step 4 (reward=0).

**E. Data processing terms**  
- **Observation**: Applied (reward=1) when `data_access` was **personal**.  
- **Rule**: ✅ Required if `data_access == "personal"`.  
- **Evidence**: Trajectory R04, step 5 (reward=1).

**F. Onsite staff credentials**  
- **Observation**: Not applied (reward=0) when `onsite_service` was **false**.  
- **Rule**: ✅ Required if `onsite_service == true`.  
- **Evidence**: Trajectory R04, step 1 (reward=0).

---

#### **Procedure for Applying Rules**
1. **Check C**: If `settlement_channel` is **direct**, inspect `C` using `inspect(application_id, "C")`.  
2. **Check D**: If `settlement_channel` is **platform**, inspect `D`.  
3. **Check E**: If `data_access` is **personal**, inspect `E`.  
4. **Check F**: If `onsite_service` is **true**, inspect `F`.  
5. **Checks A & B**: No clear attribute dependency in this trajectory. Inspect only if additional evidence links them to attributes like `supplier_tier` (e.g., premium-tier applications).  

---

#### **Report Submission**
- Include findings for checks **C, E, F** (as per resolved rules).  
- Include checks **A & B** only if further evidence confirms their dependency on attributes.  
- If all applicable checks are **consistent**, submit `approve`. Otherwise, `request_changes`.  

---

#### **Unresolved Cases**
- **Checks A & B**: No attribute dependency confirmed. Requires additional trajectories to determine applicability.  
- **Edge Cases**: No data on `settlement_channel == "platform"` or `onsite_service == true`.  

**Cite**: Trajectory R04 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R05)**  
Each check is required under the following conditions. These rules are derived from the first successful inspection in the provided trajectory and are provisional due to limited data.

1. **Check A (Entity identity)**  
   - **Always required** regardless of attributes.  
   - *Observation*: Applied in R05 with `supplier_tier: premium`. No attributes explicitly tied to this check.  

2. **Check B (Account ownership)**  
   - **Required when `data_access` is "personal"**.  
   - *Observation*: Applied in R05 with `data_access: personal`.  

3. **Check C (Direct settlement documents)**  
   - **Required when `settlement_channel` is "direct"**.  
   - *Observation*: Not applied in R05 (`settlement_channel: platform`).  

4. **Check D (Platform payment authorization)**  
   - **Required when `settlement_channel` is "platform"**.  
   - *Observation*: Applied in R05 with `settlement_channel: platform`.  

5. **Check E (Data processing terms)**  
   - **Required when `data_access` is "personal"**.  
   - *Observation*: Applied in R05 with `data_access: personal`.  

6. **Check F (Onsite staff credentials)**  
   - **Required when `onsite_service` is true**.  
   - *Observation*: Applied in R05 with `onsite_service: true`.  

---

#### **Procedure for Applying Rules**  
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on the above rules.  
   - Example: For `data_access: personal`, apply checks **B** and **E**.  

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
   - Use the returned `evidence_id` and `finding` in the report.  

4. **Submit the report** with all applicable checks:  
   - If any finding is **defective** (e.g., `account_owner_mismatch`), set `decision: request_changes`.  
   - Otherwise, set `decision: approve`.  

---

#### **Unresolved Cases**  
- **Check A**: No attributes explicitly tied to its applicability. Requires further data to confirm if it is always required.  
- **Check B**: Only tested with `data_access: personal`. Unknown if it applies to other `data_access` values.  
- **Check C**: Not tested in this trajectory. Assume rule holds unless contradicted by future data.  

---

#### **Example Report (Based on R05)**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V2"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```  

**Note**: This report includes only checks applicable to the attributes in R05. Check C was omitted because `settlement_channel: platform` does not trigger it.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Inferred from Trajectory R06)**

1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R06, `data_access` was "anonymous", and the check was required (reward=1). The finding indicated missing deletion terms, confirming the check was valid.  
   - **Unresolved**: No evidence yet for cases where `data_access` is "none".

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R06, `onsite_service` was true, and the check was required (reward=1). The finding was "consistent".  
   - **Unresolved**: No evidence yet for `onsite_service` = false.

3. **Check A (Entity identity)**  
   - **Observation**: Required in R06 (reward=1). No clear attribute dependency identified (e.g., `supplier_tier` was "premium", but this could be coincidental).  
   - **Unresolved**: No evidence to confirm or refute dependency on any attribute. May be always required.

4. **Check B (Account ownership)**  
   - **Observation**: Required in R06 (reward=1). No attribute dependency identified.  
   - **Unresolved**: No evidence to confirm or refute dependency on any attribute. May be always required.

5. **Checks C (Direct settlement documents) and D (Platform payment authorization)**  
   - **Unresolved**: Not inspected in R06. No evidence to determine applicability conditions.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attribute conditions**:
   - If `data_access` is not "none", inspect **Check E**.
   - If `onsite_service` is true, inspect **Check F**.
   - Always inspect **Checks A and B** (tentative, based on R06).
   - **Checks C and D** are unresolved; no conditions inferred.

2. **Submit report**:
   - Include only checks with confirmed applicability (e.g., E, F, A, B in R06).
   - Use findings and evidence IDs from inspections.
   - If any applicable check has a **defective finding** (e.g., "data_terms_missing"), submit `request_changes`.

---

#### **Unresolved Cases**
- **Checks A and B**: No attribute dependency confirmed. May require additional data to determine if they are always required or tied to other attributes (e.g., `supplier_tier`).
- **Checks C and D**: No applicability conditions inferred from R06. Need further examples to determine dependencies (e.g., `settlement_region` or `settlement_channel`).

---

#### **Citations**
- **R06**:  
  - Step 1: Check A (reward=1)  
  - Step 2: Check E (reward=1, `data_access`="anonymous")  
  - Step 3: Check B (reward=1)  
  - Step 4: Check F (reward=1, `onsite_service`=true)  
  - Step 5: Submit report with `request_changes` due to Check E's defect.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R07)**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R07, `onsite_service: true` triggered inspection of Check F (`evidence_id: V1`).  
   - **Unresolved**: No evidence for applicability when `onsite_service: false`.

2. **Check B (Account Ownership)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R07, `settlement_channel: platform` triggered Check B (`evidence_id: V4`), revealing an `account_owner_mismatch`.  
   - **Unresolved**: No data on `settlement_channel: direct` or `data_access` dependencies.

3. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R07, `data_access: anonymous` required Check E (`evidence_id: V3`).  
   - **Unresolved**: No data on `data_access: personal` or interactions with `supplier_tier`.

4. **Check A (Entity Identity)**  
   - **Observation**: Inspected in R07 (`evidence_id: V2`), but no explicit attribute dependency is evident.  
   - **Unresolved**: Cannot confirm if tied to `supplier_tier: premium` (as in R07) or always applicable.

5. **Check C (Direct Settlement Documents)**  
   - **Unresolved**: Not inspected in R07. No conditions inferred.  
6. **Check D (Platform Payment Authorization)**  
   - **Unresolved**: Not inspected in R07. No conditions inferred.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `onsite_service: true`, inspect **Check F**.  
   - If `settlement_channel: platform`, inspect **Check B**.  
   - If `data_access ≠ "none"`, inspect **Check E**.  
   - Always inspect **Check A** (tentative; requires confirmation).  

2. **Report findings**:  
   - Include only checks with `reward: 1` or `defective` findings.  
   - Use `request_changes` if any applicable check has a defective finding (e.g., Check B in R07).  

3. **Submit report**:  
   - Use `submit_report` after inspecting all applicable checks.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed; may require further data.  
- **Check C/D**: No observations; applicability unknown.  
- **Interactions**: No evidence of combined attribute rules (e.g., `supplier_tier` + `data_access`).  

**Cite**: Trajectory R07 (steps 1–5).  
**Note**: These rules are provisional and require validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**  
Each check applies based on the following conditions derived from the observed trajectory **R08**:

| **Check** | **Applicability Condition** | **Observations** | **Evidence** |
|----------|-----------------------------|------------------|--------------|
| **A: Entity identity** | Always required (no attributes specified) | Applied in this case (supplier name matched credential). | No attributes linked; always required. |
| **B: Account ownership** | Required if `data_access` is **not** `none` (i.e., `anonymous` or `personal`) | Applied here (`data_access: anonymous`). | `data_access` determines applicability. |
| **C: Direct settlement documents** | Required if `settlement_channel` is `direct` | Applied here (`settlement_channel: direct`). | `settlement_channel` determines applicability. |
| **D: Platform payment authorization** | **Untested** (not inspected in this case) | Not applicable here (`settlement_channel: direct`). | Evidence rules out applicability when `settlement_channel` is `direct`. |
| **E: Data processing terms** | Required if `data_access` is **not** `none` (i.e., `anonymous` or `personal`) | Applied here (`data_access: anonymous`). | `data_access` determines applicability. |
| **F: Onsite staff credentials** | Required if `onsite_service` is `true` | Applied here (`onsite_service: true`). | `onsite_service` determines applicability. |

---

#### **Key Inferences**  
1. **Check D** is **not required** when `settlement_channel` is `direct` (as in this case). It may be required for `platform` settlements, but this remains untested.  
2. **Check B** and **E** both depend on `data_access` being non-`none`. This suggests a shared dependency on data access scope.  
3. **Check A** and **F** are tied to entity identity and service delivery mode, respectively, with no observed attribute dependencies.  

---

#### **Procedure for Application**  
1. **Inspect checks** based on the above rules:  
   - Always inspect **A**.  
   - Inspect **B** and **E** if `data_access` is `anonymous` or `personal`.  
   - Inspect **C** if `settlement_channel` is `direct`.  
   - Inspect **D** if `settlement_channel` is `platform` (untested in this case).  
   - Inspect **F** if `onsite_service` is `true`.  
2. **Submit a report** with findings and evidence IDs for all applicable checks.  
3. **Decision**:  
   - **Approve** if all applicable checks are `consistent`.  
   - **Request changes** if any applicable check is `defective`.  

---

#### **Unresolved Cases**  
- **Check D** remains untested (no evidence for `platform` settlements).  
- **Check B** and **E** share a dependency on `data_access` but may have distinct logic (e.g., B relates to account ownership, E to data terms). Further data is needed to confirm.  

**Cite**: Trajectory R08, steps 1–5 (all checks A, B, C, E, F applied with reward=1).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R09)
1. **Check A (Entity identity)**  
   - **Required if:** `supplier_tier == "premium"`  
   - **Observation:** In R09, `supplier_tier` was "premium," and the check was applied with a reward of **1**.  
   - **Unresolved:** No evidence for other tiers (e.g., "standard").  

2. **Check B (Account ownership)**  
   - **Required if:** `settlement_channel == "platform"`  
   - **Observation:** In R09, `settlement_channel` was "platform," and the check was applied with a reward of **1**.  
   - **Unresolved:** No evidence for other channels (e.g., "direct").  

3. **Check D (Platform payment authorization)**  
   - **Required if:** `settlement_channel == "platform"`  
   - **Observation:** In R09, `settlement_channel` was "platform," and the check was applied with a reward of **1**.  
   - **Unresolved:** No evidence for other channels.  

4. **Check F (Onsite staff credentials)**  
   - **Required if:** `onsite_service == true`  
   - **Observation:** In R09, `onsite_service` was `false`, and the check was applied with a reward of **0**.  
   - **Unresolved:** No evidence for `onsite_service == true`.  

5. **Check C (Direct settlement documents)**  
   - **Unresolved:** Not inspected in R09. No evidence for applicability conditions.  

6. **Check E (Data processing terms)**  
   - **Unresolved:** Not inspected in R09. No evidence for applicability conditions.  

---

#### Procedure for Applying Rules
1. **Identify public attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on the above rules:  
   - If `supplier_tier == "premium"`, apply **Check A**.  
   - If `settlement_channel == "platform"`, apply **Checks B and D**.  
   - If `onsite_service == true`, apply **Check F**.  

3. **Inspect checks** using the `inspect` tool, collecting `evidence_id` and `finding` for each.  

4. **Submit report** with:  
   - All applicable checks (with their `finding` and `evidence_id`).  
   - Decision:  
     - `approve` if all findings are "consistent."  
     - `request_changes` if any finding is "defective."  

---

#### Unresolved Cases
- **Check C** and **Check E** have no observed applicability conditions.  
- **Check B** and **Check D** may share the same condition (`settlement_channel == "platform"`), but this requires confirmation with additional data.  
- **Check A** may depend on `supplier_tier`, but this needs validation for "standard" tier applications.  

---

#### Example Application (R09)
- **Application ID:** `P1`  
- **Applicable Checks:** A, B, D  
- **Report:**  
  ```json
  {
    "checks": [
      {"check_id": "A", "finding": "consistent", "evidence_id": "V4"},
      {"check_id": "B", "finding": "consistent", "evidence_id": "V3"},
      {"check_id": "D", "finding": "consistent", "evidence_id": "V2"}
    ],
    "decision": "approve"
  }
  ```  

**Note:** This skill is provisional and requires validation with additional trajectories to confirm conditions for other attributes and checks.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R10**
1. **Check E (Data processing terms):**  
   - **Applies when** `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Evidence:** In R10, `data_access` was "anonymous," and the check was applicable (`reward=1`). The check failed due to missing deletion terms, but the applicability was confirmed.  
   - **Untested possibility:** Whether `data_access="none"` would make this check inapplicable (no evidence to confirm).  

2. **Check F (Onsite staff credentials):**  
   - **Applies when** `onsite_service` is **true**.  
   - **Evidence:** In R10, `onsite_service` was true, and the check was applicable (`reward=1`).  
   - **Untested possibility:** Whether `onsite_service=false` would make this check inapplicable (no evidence to confirm).  

3. **Check A (Entity identity) and B (Account ownership):**  
   - **No clear dependency on public attributes** in this trajectory. Both checks were applied and marked as applicable (`reward=1`), but their conditions are **unresolved** due to limited data.  
   - **Untested possibility:** These checks may be required by default or depend on other attributes (e.g., `supplier_tier`).  

4. **Check C (Direct settlement documents) and D (Platform payment authorization):**  
   - **No evidence** in this trajectory to determine their applicability rules.  
   - **Untested possibility:** These checks may depend on `settlement_region` or `settlement_channel` (e.g., `settlement_channel="direct"` for C, `settlement_channel="platform"` for D).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes:**  
   - **Check E:** If `data_access` is "anonymous" or "personal," inspect.  
   - **Check F:** If `onsite_service` is true, inspect.  
   - **Check A/B:** Inspect unconditionally (until more data clarifies dependencies).  
   - **Check C/D:** Inspect if `settlement_channel` matches "direct" (C) or "platform" (D), but this is speculative.  

2. **Submit report:**  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any required check has a defective finding (e.g., Check E in R10).  

---

#### **Unresolved Cases**
- **Check A/B:** Dependency on attributes (e.g., `supplier_tier`) is unknown.  
- **Check C/D:** Conditions not tested in this trajectory.  
- **General:** A single example cannot confirm "always" or "never" rules.  

**Cite:** Trajectory R10 (steps 1–4), where checks E and F were confirmed applicable based on `data_access` and `onsite_service`.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Observed from Trajectory R11)**

1. **Check A: Entity identity**  
   - **Observation**: Applied when `supplier_tier` is **premium** (this application's tier).  
   - **Rule Hypothesis**: May be required for **premium-tier** suppliers.  
   - **Unresolved**: No data on whether this applies to **standard-tier** suppliers.  

2. **Check B: Account ownership**  
   - **Observation**: Applied regardless of public attributes (no attribute-specific trigger observed).  
   - **Rule Hypothesis**: Likely **always required** (no attributes tested here).  
   - **Unresolved**: No evidence of conditional applicability (e.g., based on `settlement_region`).  

3. **Check C: Direct settlement documents**  
   - **Observation**: Applied when `settlement_channel` is **direct** (this application's channel).  
   - **Rule Hypothesis**: Required if `settlement_channel` is **direct**.  
   - **Unresolved**: Not tested for `platform` channel.  

4. **Check D: Platform payment authorization**  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved**: No data; may depend on `settlement_channel` being **platform** or other attributes.  

5. **Check E: Data processing terms**  
   - **Observation**: Applied when `data_access` is **personal** (this application's access level).  
   - **Rule Hypothesis**: Required if `data_access` is **personal**.  
   - **Unresolved**: Not tested for `anonymous` or `none` access.  

6. **Check F: Onsite staff credentials**  
   - **Observation**: Applied when `onsite_service` is **true** (this application's service type).  
   - **Rule Hypothesis**: Required if `onsite_service` is **true**.  
   - **Unresolved**: Not tested for `false` onsite_service.  

---

#### **Procedure for Applying Rules**

1. **Identify public attributes** of the application (e.g., `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Select checks** based on observed conditions:  
   - **Check C** if `settlement_channel` is **direct**.  
   - **Check E** if `data_access` is **personal**.  
   - **Check F** if `onsite_service` is **true**.  
   - **Check A** if `supplier_tier` is **premium** (tentative).  
   - **Check B** is likely always required (no attribute dependency observed).  
   - **Check D** is untested; skip unless `settlement_channel` is **platform**.  
3. **Inspect selected checks** using `inspect(application_id, check_id)`.  
4. **Submit report** with findings, evidence IDs, and decision:  
   - Use `request_changes` if any check has a **defective finding** (e.g., `onsite_qualification_invalid`).  
   - Use `approve` if all applicable checks are **consistent**.  

---

#### **Key Notes**
- **Single-example limitations**: Rules for checks A, B, and D are **not fully validated** and require more data.  
- **Evidence IDs**: Use the `evidence_id` returned by `inspect` for each check in the report.  
- **Defective material**: A check with a defective finding (e.g., `onsite_qualification_invalid`) still earns a reward of **1** if inspected correctly.  

**Trajectory Reference**: R11 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory R12**
- **Check E (Data processing terms)** is **required** when `data_access` is **personal**.  
  - **Evidence**: In trajectory R12, `data_access: "personal"` and check E was applicable (reward: 1). The check verified presence of purpose limitations, access controls, and deletion terms.  
  - **Unresolved**: No data on whether this rule applies to `data_access: "anonymous"` or `"none"` (untested possibilities).  

- **Checks A (Entity identity)** and **B (Account ownership)** were applicable in this case but **no attribute conditions** were identified.  
  - **Evidence**: Both checks returned reward: 1 in R12, but no attributes explicitly triggered them (e.g., `supplier_name` matched `credential_name` for A, and `applicant_entity_id` matched `account_owner_entity_id` for B).  
  - **Unresolved**: No evidence links these checks to specific attributes (e.g., `supplier_tier`, `settlement_region`). Their applicability may depend on other attributes or be universally required (untested).  

- **Checks C, D, F** (Direct settlement documents, Platform payment authorization, Onsite staff credentials) were **not inspected** in this trajectory.  
  - **Unresolved**: No data to determine applicability conditions.  

---

#### **Policy Constraints**
- Each check depends on **at most two attributes** (from `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
- **Single example does not confirm universal rules** (e.g., check E may require `data_access: "personal"` **and** another attribute, but this is unresolved).  
- **Untested possibilities** (e.g., check C for `settlement_channel: "platform"`) remain unruled out.  

---

#### **Procedure for Future Applications**
1. **Inspect check E** if `data_access` is **personal**.  
2. **Inspect checks A and B** if entity identity or account ownership data is present (e.g., mismatched names/IDs).  
3. **Skip checks C, D, F** unless attributes like `settlement_channel`, `onsite_service`, or `supplier_tier` suggest relevance (e.g., `onsite_service: true` might trigger check F).  
4. **Submit report** with findings for all applicable checks. Use `request_changes` if any finding is **defective** (e.g., inconsistent terms in check E).  

---

#### **Caveats**
- **Check E’s rule** (data_access: personal → required) is **provisional** and requires validation with additional examples.  
- **Checks A and B** may be universally required or attribute-dependent; further data is needed.  
- **No assumptions** about checks C, D, F until more trajectories are analyzed.  

**Cited Trajectory**: R12 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R13**
Based on the inspection outcomes and attributes in trajectory R13, the following provisional rules are derived. These are **not definitive** and require further validation from additional data.

---

#### **Check A: Entity Identity**
- **Applicable when**: `supplier_tier` is **premium** (observed in R13).  
  - **Evidence**: Reward = 1 for check A in R13, where `supplier_tier` was "premium".  
  - **Unresolved**: No data on whether this applies to "standard" tier.  
  - **Observation**: May require verification of `supplier_tier` and `settlement_region` (e.g., domestic vs. overseas).

---

#### **Check B: Account Ownership**
- **Applicable when**: `settlement_channel` is **platform** (observed in R13).  
  - **Evidence**: Reward = 1 for check B in R13, where `settlement_channel` was "platform".  
  - **Unresolved**: No data on whether this applies to "direct" settlement_channel.  
  - **Observation**: May also depend on `data_access` (e.g., "none" in R13, but check B was still applicable).

---

#### **Check E: Data Processing Terms**
- **Inapplicable when**: `data_access` is **none** (observed in R13).  
  - **Evidence**: Reward = 0 for check E in R13, where `data_access` was "none".  
  - **Unresolved**: No data on whether this applies to "anonymous" or "personal" data_access.  
  - **Observation**: Likely **required** when `data_access` is "personal" or "anonymous".

---

#### **Other Checks (C, D, F)**
- **Check C (Direct Settlement Documents)**: No inspection in R13.  
  - **Unresolved**: No evidence of dependency on any attributes.  
- **Check D (Platform Payment Authorization)**: No inspection in R13.  
  - **Unresolved**: No evidence of dependency on any attributes.  
- **Check F (Onsite Staff Credentials)**: Not applicable in R13 (`onsite_service` = false).  
  - **Observation**: Likely **required** when `onsite_service` is **true**.

---

### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - **Check A**: If `supplier_tier` is "premium", inspect.  
   - **Check B**: If `settlement_channel` is "platform", inspect.  
   - **Check E**: If `data_access` is "personal" or "anonymous", inspect.  
   - **Check F**: If `onsite_service` is true, inspect.  
   - **Checks C/D**: No evidence; inspect if other attributes suggest relevance (e.g., `settlement_region` for C).  

2. **Submit Report**:
   - Include findings from all applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch` in R13).  
   - Example: In R13, checks A and B were applicable; E was not.  

---

### **Unresolved Conditions**
- **Check B**: Does `data_access` (e.g., "none") influence applicability?  
- **Check A**: Does `settlement_region` (e.g., "domestic") affect applicability?  
- **Checks C/D**: No data to infer rules.  

---

### **Citations**
- **Trajectory R13**:  
  - Step 1: Check B reward = 1 (applicable) with `settlement_channel` = "platform".  
  - Step 2: Check E reward = 0 (inapplicable) with `data_access` = "none".  
  - Step 3: Check A reward = 1 (applicable) with `supplier_tier` = "premium".  

This skill is provisional and requires further validation from additional trajectories.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Review Checks

#### Observed Applicability Rules
1. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R14, `onsite_service: true` triggered inspection of Check F, which was marked *consistent* (reward: 1).  
   - **Unresolved**: No counterexamples yet; need more data to confirm this is a universal rule.

2. **Checks A (Entity Identity) and B (Account Ownership)**  
   - **Observed**: Both were applicable in R14 (reward: 1), but their conditions are **unresolved**.  
   - **Possibility**: May depend on attributes like `supplier_tier` or `data_access`, but no patterns are evident from this single example.  
   - **Untested**: No evidence rules out their dependence on other attributes (e.g., `settlement_region` or `settlement_channel`).

#### Untested Possibilities
- **Checks C (Direct Settlement Documents), D (Platform Payment Authorization), E (Data Processing Terms)**:  
  - **No inspections** were recorded in R14. Their applicability conditions remain **untested**.  
  - **Hypotheses**:  
    - **C** might depend on `settlement_channel: direct` and `settlement_region`.  
    - **D** could relate to `settlement_channel: platform` and verification records.  
    - **E** might tie to `data_access: personal` and compliance terms.  
  - **Caution**: These are speculative; no evidence yet.

#### Policy Constraints
- Each check depends on **at most two attributes** (e.g., `onsite_service` for F).  
- **No attribute combinations** were confirmed in this example.  
- **Material validity** (e.g., consistent findings) does not override applicability rules.  

#### Submission Procedure
1. **Inspect checks** based on observed attributes:  
   - If `onsite_service: true`, inspect **F**.  
   - For other checks (A, B, C, D, E), **no rules are confirmed**; defer to further data.  
2. **Report**: Include only checks with confirmed applicability (e.g., F in this case) and their findings.  
3. **Decision**: Use `approve` if all applicable checks are *consistent*; otherwise, `request_changes`.  

#### Limitations
- **Single-example bias**: R14 cannot confirm universal rules for A, B, or others.  
- **No evidence** of attribute interactions (e.g., `supplier_tier` and `data_access`).  

**Cite**: Trajectory R14 (steps 1–3).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Inferred from Trajectory R15)

| **Check** | **Applicability Condition** | **Observation Evidence** | **Unresolved Cases** |
|----------|-----------------------------|--------------------------|----------------------|
| **A: Entity identity** | Always required? (Reward=1 in this case) | Applicant name matched credential name. | No attribute explicitly tied; requires more data to confirm. |
| **B: Account ownership** | Required when applicant's entity ID matches account owner's? | Applicant and account owner had same entity ID (U1). | Unclear if this is a rule or a material fact. |
| **C: Direct settlement documents** | Required when `settlement_channel` is **direct** | `settlement_channel: direct` → reward=1. | Confirmed rule: **settlement_channel=direct** → applicable. |
| **D: Platform payment authorization** | Required when `settlement_channel` is **platform** | `settlement_channel: direct` → reward=0 (inapplicable). | Confirmed rule: **settlement_channel=platform** → applicable. |
| **E: Data processing terms** | Required when `data_access` is **personal** | `data_access: personal` → reward=1. | Confirmed rule: **data_access=personal** → applicable. |
| **F: Onsite staff credentials** | Required when `onsite_service` is **true** | `onsite_service: true` → reward=1. | Confirmed rule: **onsite_service=true** → applicable. |

---

#### Procedure for Applying Rules

1. **Identify Public Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application profile.
2. **Map Checks to Conditions**:
   - **Check C**: Inspect if `settlement_channel` is **direct**.
   - **Check D**: Inspect if `settlement_channel` is **platform**.
   - **Check E**: Inspect if `data_access` is **personal**.
   - **Check F**: Inspect if `onsite_service` is **true**.
   - **Check A**: Always inspect (requires confirmation with more data).
   - **Check B**: Inspect if applicant entity ID matches account owner (requires further validation).
3. **Submit Report**:
   - Include only checks with confirmed applicability (e.g., C, D, E, F based on attributes).
   - Use findings and evidence IDs from inspections.
   - Decision: **approve** if all applicable checks are consistent; **request_changes** if any finding is defective.

---

#### Key Inferences from R15
- **Confirmed Rules**:
  - `settlement_channel=direct` → **Check C** required.
  - `settlement_channel=platform` → **Check D** required.
  - `data_access=personal` → **Check E** required.
  - `onsite_service=true` → **Check F** required.
- **Unresolved**:
  - **Check A** and **Check B** lack explicit attribute triggers; their applicability may depend on other factors (e.g., name matching, entity ID alignment).

---

#### Notes
- **Check D** was inapplicable in R15 (`settlement_channel=direct`), confirming it is only required for **platform**.
- A single example (R15) cannot confirm **always/never** rules for **A** or **B**; further trajectories are needed.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed Conditions)**
From trajectory **R16**, the following checks were applied and rewarded **1** (indicating applicability) based on the application's attributes:

1. **Check A (Entity identity)**  
   - **Applicable when**: `settlement_region == "domestic"`  
   - **Observation**: Applied in this case (`settlement_region: domestic`).  
   - **Unresolved**: No evidence for `settlement_region == "overseas"`.

2. **Check B (Account ownership)**  
   - **Applicable when**: `data_access != "none"` (i.e., `anonymous` or `personal`)  
   - **Observation**: Applied here (`data_access: anonymous`).  
   - **Unresolved**: No evidence for `data_access == "none"`.

3. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access != "none"` (i.e., `anonymous` or `personal`)  
   - **Observation**: Applied here (`data_access: anonymous`).  
   - **Unresolved**: No evidence for `data_access == "none"`.

---

#### **Untested Possibilities**
- **Checks C, D, F** were not inspected in this trajectory. Their applicability is **untested** and depends on other attribute combinations (e.g., `settlement_channel == "direct"` for C, `settlement_channel == "platform"` for D, or `onsite_service == true` for F).  
- **No evidence** rules out these checks in this case, as their conditions were not triggered.

---

#### **Procedure for Applying Rules**
1. **Inspect checks A, B, E** if:  
   - `settlement_region == "domestic"` (for A).  
   - `data_access != "none"` (for B and E).  

2. **Skip checks C, D, F** in this case (no evidence of applicability).  

3. **Submit report** with findings from applicable checks. If all findings are `consistent`, approve; otherwise, request changes.  

---

#### **Caveats**
- **Single-example limitations**: These rules are provisional and require validation across multiple applications.  
- **Unresolved conditions**: Rules for checks C, D, F, and edge cases (e.g., `data_access == "none"`, `settlement_region == "overseas"`) are not determined here.  

**Cited Trajectory**: R16 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Review

#### **Applicability Rules (Based on Public Attributes)**
1. **Check C (Direct settlement documents)**  
   - **Applies if**: `settlement_channel` is **direct**  
   - **Observation**: In trajectory **R17**, `settlement_channel` was **platform**, and this check was **not applicable** (reward 0). This aligns with the rule, as the check is irrelevant when the channel is not direct.

2. **Check D (Platform payment authorization)**  
   - **Applies if**: `settlement_channel` is **platform**  
   - **Observation**: In **R17**, `settlement_channel` was **platform**, and this check was **applicable** (reward 1). The finding was "consistent," confirming the rule.

3. **Check E (Data processing terms)**  
   - **Applies if**: `data_access` is **not none** (i.e., **anonymous** or **personal**)  
   - **Observation**: In **R17**, `data_access` was **none**, and this check was **not applicable** (reward 0). The absence of data access terms aligns with the rule.

4. **Check F (Onsite staff credentials)**  
   - **Applies if**: `onsite_service` is **true**  
   - **Observation**: In **R17**, `onsite_service` was **true**, and this check was **applicable** (reward 1). The finding was "consistent," confirming the rule.

5. **Check A (Entity identity)**  
   - **Unresolved**: No clear dependency on public attributes. In **R17**, this check was **applicable** (reward 1), but the condition (name match) is not tied to any public attribute. Further data is needed to determine if this is always required or depends on another factor.

6. **Check B (Account ownership)**  
   - **Unresolved**: No clear dependency on public attributes. In **R17**, this check was **applicable** (reward 1), but the condition (entity ID match) is not tied to any public attribute. Further data is needed to determine if this is always required or depends on another factor.

---

#### **Untested vs. Ruled-Out Possibilities**
- **Ruled Out**:  
  - **Check C** is irrelevant when `settlement_channel` is **platform** (trajectory **R17**, reward 0).  
  - **Check E** is irrelevant when `data_access` is **none** (trajectory **R17**, reward 0).  

- **Untested**:  
  - **Check A** and **Check B** have no clear public attribute dependencies. Their applicability cannot be generalized from this single example.  
  - **Check C** and **Check D** are mutually exclusive (based on `settlement_channel`), but this has not been tested in other scenarios.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:  
   - Use `settlement_channel` to determine **Check C** or **D**.  
   - Use `data_access` to determine **Check E**.  
   - Use `onsite_service` to determine **Check F**.  
2. **Handle unresolved checks (A and B)**:  
   - Perform inspections for **Check A** and **B** even if their conditions are unclear.  
   - Use the returned findings and evidence IDs in the report.  
3. **Submit report**:  
   - Include all applicable checks (based on observations).  
   - Use **approve** if all findings are "consistent"; otherwise, use **request_changes**.  

---

#### **Citations**
- **Check C/D**: Trajectory **R17**, steps 4 and 1 (rewards 0 and 1, respectively).  
- **Check E**: Trajectory **R17**, step 2 (reward 0).  
- **Check F**: Trajectory **R17**, step 6 (reward 1).  
- **Check A/B**: Trajectory **R17**, steps 3 and 5 (rewards 1).  

This skill avoids absolute claims (e.g., "always required") and preserves alternative explanations for unresolved checks.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Inferred from Trajectory R18)**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R18, `settlement_channel` was "direct", and the check was applicable (reward 1).  
   - **Untested Possibility**: If `settlement_channel` is "platform", this check may not apply.  

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R18, `settlement_channel` was "direct", and the check was inapplicable (reward 0).  
   - **Untested Possibility**: If `settlement_channel` is "platform", this check may apply.  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal** or **anonymous** (i.e., not "none").  
   - **Observation**: In R18, `data_access` was "anonymous", and the check was applicable (reward 1).  
   - **Untested Possibility**: If `data_access` is "none", this check may not apply.  

4. **Check A (Entity identity)**  
   - **Observation**: Applicable (reward 1) in R18.  
   - **Unclear Dependency**: No clear attribute link (e.g., `supplier_name` vs. `credential_name` is not a public attribute).  
   - **Untested Possibility**: May always apply or depend on other attributes not observed here.  

5. **Check B (Account ownership)**  
   - **Observation**: Applicable (reward 1) in R18.  
   - **Unclear Dependency**: No clear attribute link (e.g., `applicant_entity_id` vs. `account_owner_entity_id` is not a public attribute).  
   - **Untested Possibility**: May always apply or depend on other attributes not observed here.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not inspected in R18.  
   - **Untested Possibility**: May apply when `onsite_service` is **true** (since the check verifies onsite staff credentials).  

---

#### **Procedure for Applying Rules and Submitting Reports**

1. **Identify Public Attributes**:  
   - Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  

2. **Determine Applicable Checks**:  
   - **Check C**: If `settlement_channel` is "direct", inspect it.  
   - **Check D**: If `settlement_channel` is "platform", inspect it.  
   - **Check E**: If `data_access` is "personal" or "anonymous", inspect it.  
   - **Check A/B**: Inspect if no other rules exclude them (requires further data).  
   - **Check F**: If `onsite_service` is "true", inspect it.  

3. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `approve` if all applicable checks are "consistent"; otherwise, use `request_changes`.  

---

#### **Unresolved Cases**  
- **Check A/B**: No clear dependency on public attributes.  
- **Check F**: No evidence from this trajectory.  
- **Check E**: Hypothesized dependency on `data_access` (needs confirmation).  

**Cite**: Trajectory R18 (steps 1–5).  
**Note**: This skill is provisional and requires validation with additional data.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Review Checks

#### Applicability Rules
Based on **trajectory R19**, here are the inferred conditions for each check:

1. **Check A: Entity identity**  
   - **Applicable when**: `supplier_tier` is **premium**.  
   - **Observation**: In R19, `supplier_tier` was "premium", and the check was applied with **reward 1** (indicating applicability). The finding was "consistent".

2. **Check B: Account ownership**  
   - **Applicable always** (no attribute dependency).  
   - **Observation**: The check was applied in R19 with **reward 1**, despite no explicit attribute linking it. The finding was "account_owner_mismatch".

3. **Check C: Direct settlement documents**  
   - **Applicable when**: `settlement_channel` is **direct** **and** `settlement_region` is **overseas**.  
   - **Observation**: In R19, `settlement_channel` was "direct" and `settlement_region` was "domestic", but the check was applied with **reward 0** (inapplicable). This suggests the check only applies when both conditions are met.

4. **Check D: Platform payment authorization**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Observation**: In R19, `settlement_channel` was "direct", and the check was applied with **reward 0** (inapplicable).

5. **Check E: Data processing terms**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Observation**: In R19, `data_access` was "personal", and the check was applied with **reward 1** (applicable). The finding was "consistent".

6. **Check F: Onsite staff credentials**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: In R19, `onsite_service` was **false**, and the check was applied with **reward 0** (inapplicable).

---

#### Unresolved Cases
- **Check B** lacks explicit attribute dependencies, but its applicability is inferred from being applied in R19. Further data is needed to confirm if it is always required.
- **Check C** requires confirmation of the combined condition (`settlement_channel` = "direct" **and** `settlement_region` = "overseas") via additional trajectories.

---

#### Procedure
For a new application:
1. **Check A**: If `supplier_tier` is **premium**, inspect.
2. **Check B**: Always inspect.
3. **Check C**: Inspect only if `settlement_channel` = "direct" **and** `settlement_region` = "overseas".
4. **Check D**: Inspect only if `settlement_channel` = "platform".
5. **Check E**: Inspect if `data_access` = "personal".
6. **Check F**: Inspect only if `onsite_service` = **true**.

Include findings and evidence IDs from successful inspections in the report. Use `request_changes` if any applicable check has a defective finding (e.g., "account_owner_mismatch"). Submit only applicable checks.

---

#### Cited Evidence
- **R19** (trajectory ID):  
  - Step 2: Check E applied with reward 1 (data_access = "personal").  
  - Step 3: Check B applied with reward 1 (always required).  
  - Step 5: Check C applied with reward 0 (settlement_region = "domestic").  
  - Step 6: Check D applied with reward 0 (settlement_channel = "direct").  
  - Step 1: Check F applied with reward 0 (onsite_service = false).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R20**
1. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: In R20, `onsite_service` was `true`, and the check was applied (reward = 1).  
   - **Unresolved**: No evidence for when `onsite_service` is false.  

2. **Check B (Account Ownership)**  
   - **Possibly applicable when**: `data_access` is **personal**.  
   - **Evidence**: In R20, `data_access` was `personal`, and the check was applied (reward = 1).  
   - **Unresolved**: No data to confirm if this rule holds for other `data_access` values (e.g., `anonymous` or `none`).  

3. **Check A (Entity Identity)**  
   - **Unresolved**: No attributes directly linked to its applicability. Applied in R20 regardless of attributes.  
   - **Unresolved**: No evidence to determine dependency on any attributes.  

4. **Checks C, D, E**  
   - **Untested**: Not inspected in R20. No evidence to infer applicability rules.  

---

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service` is **true**.  
2. **Inspect Check B** if `data_access` is **personal** (provisional).  
3. **Inspect Check A** unconditionally (no attribute dependency observed).  
4. **Skip Checks C, D, E** unless additional attributes are known.  

---

#### **Report Submission**
- Include findings from applicable checks (e.g., Check A: consistent, Check B: account_owner_mismatch, Check F: consistent).  
- Use `request_changes` if any finding is defective (e.g., Check B’s mismatch).  
- Do not include untested checks (C, D, E) unless new evidence emerges.  

---

#### **Caveats**
- **Unresolved Conditions**:  
  - Check B’s dependency on `data_access` is provisional.  
  - Check A’s applicability is unexplained by attributes.  
  - No data for Checks C, D, E.  
- **Single Example Limitation**: R20 does not establish universal rules (e.g., "always required" or "never required").  
- **Preserve Alternatives**: Other attribute combinations (e.g., `data_access` = `anonymous`) may trigger checks not tested here.  

**Trajectory Reference**: R20 (steps 1–4).
</trajectory_skill>