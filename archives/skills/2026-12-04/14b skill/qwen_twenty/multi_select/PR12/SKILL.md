<trajectory_skill id="R01">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Based on the single observed trajectory (R01), the following provisional rules are inferred. **Unresolved conditions** are noted where evidence is insufficient.

---

#### **Check A: Entity identity**
- **Observations**: No inspection or reward data in the provided trajectory.
- **Unresolved**: Cannot determine conditions for applicability. Requires further data.

---

#### **Check B: Account ownership**
- **Observations**: Applied in R01 (reward 1). The `onsite_service` attribute was `true` in the application.
- **Provisional Rule**: **Applies when `onsite_service` is `true`**.
- **Unresolved**: No counterexamples. Cannot confirm if `supplier_tier` or other attributes influence this.

---

#### **Check C: Direct settlement documents**
- **Observations**: Not inspected in R01. Application had `settlement_channel` = `platform`, not `direct`.
- **Provisional Rule**: **Applies when `settlement_channel` is `direct`**.
- **Unresolved**: No evidence for `settlement_region` or other attributes affecting this check.

---

#### **Check D: Platform payment authorization**
- **Observations**: Applied in R01 (reward 1). Application had `settlement_channel` = `platform`.
- **Provisional Rule**: **Applies when `settlement_channel` is `platform`**.
- **Confirmed**: Directly tied to the `settlement_channel` attribute in this case.

---

#### **Check E: Data processing terms**
- **Observations**: Applied in R01 (reward 1). Application had `data_access` = `anonymous`.
- **Provisional Rule**: **Applies when `data_access` is `anonymous` or `personal`**.
- **Unresolved**: No evidence for `supplier_tier` or other attributes influencing this.

---

#### **Check F: Onsite staff credentials**
- **Observations**: Not inspected in R01. Application had `onsite_service` = `true`.
- **Provisional Rule**: **Applies when `onsite_service` is `true`**.
- **Unresolved**: No evidence to confirm or refute this rule.

---

### **Procedure for Applying Rules**
1. **Check Attributes**: For the current application, evaluate the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).
2. **Apply Rules**:
   - **Check B**: If `onsite_service` is `true`, inspect.
   - **Check D**: If `settlement_channel` is `platform`, inspect.
   - **Check E**: If `data_access` is `anonymous` or `personal`, inspect.
   - **Check F**: If `onsite_service` is `true`, inspect.
   - **Check C**: If `settlement_channel` is `direct`, inspect.
   - **Check A**: No rule inferred; skip unless further data is available.
3. **Submit Report**: Include only checks with applicable findings. Use `approve` unless a defective finding is observed (e.g., inconsistent entity IDs, missing terms).

---

### **Unresolved Cases**
- **Check A** and **Check C** lack evidence to confirm their rules.
- **Check B** and **Check F** are provisionally tied to `onsite_service` but require more data to validate.
- **Check E** may depend on `data_access` but needs confirmation across other applications.

---

### **Example Application**
For an application with:
- `settlement_channel` = `platform`
- `data_access` = `anonymous`
- `onsite_service` = `true`

**Required Checks**: B, D, E, F.  
**Optional Checks**: A, C (unless attributes change).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Observed Trajectory R02)**

1. **Check A (Entity identity):**  
   - **Observation:** Applied (reward=1) when `supplier_name` matches credential name.  
   - **Rule:** Always required (no attribute dependency observed).  
   - **Unresolved:** No evidence for exceptions; depends on name matching, which is not tied to the five public attributes.  

2. **Check B (Account ownership):**  
   - **Observation:** Applied (reward=1) when `applicant_entity_id` matches `account_owner_entity_id`.  
   - **Rule:** Always required (no attribute dependency observed).  
   - **Unresolved:** No evidence for exceptions; depends on entity ID matching, unrelated to the five public attributes.  

3. **Check C (Direct settlement documents):**  
   - **Observation:** Applied (reward=1) when `settlement_channel` is **direct**.  
   - **Rule:** Required if `settlement_channel` is **direct**.  
   - **Unresolved:** Untested for `settlement_channel` = **platform**.  

4. **Check D (Platform payment authorization):**  
   - **Observation:** Not applied (reward=0) when `settlement_channel` is **direct**.  
   - **Rule:** **Not required** if `settlement_channel` is **direct**.  
   - **Unresolved:** Untested for `settlement_channel` = **platform** (could apply there).  

5. **Check E (Data processing terms):**  
   - **Observation:** Applied (reward=1) when `data_access` is **anonymous**.  
   - **Rule:** Required if `data_access` is **anonymous** or **personal** (not tested for **none**).  
   - **Unresolved:** Untested for `data_access` = **none** (could be excluded).  

6. **Check F (Onsite staff credentials):**  
   - **Observation:** Applied (reward=1) when `onsite_service` is **true**.  
   - **Rule:** Required if `onsite_service` is **true**.  
   - **Unresolved:** Untested for `onsite_service` = **false**.  

---

#### **Procedure for Applying Rules**

1. **Use the five public attributes** (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine check applicability.  
2. **Inspect checks** based on the following conditions:  
   - **Check C:** Only if `settlement_channel` = **direct**.  
   - **Check D:** Only if `settlement_channel` = **platform** (untested).  
   - **Check E:** Only if `data_access` = **anonymous** or **personal** (untested for **none**).  
   - **Check F:** Only if `onsite_service` = **true**.  
   - **Checks A/B:** Always inspect, as no attribute dependency is observed.  
3. **Submit a report** with findings for all applicable checks. If any finding is **defective** (e.g., `onsite_qualification_invalid`), set `decision` to **request_changes**.  

---

#### **Key Inferences from Trajectory R02**

- **Confirmed Rules:**  
  - `settlement_channel` = **direct** → Check C applies, Check D does not.  
  - `data_access` = **anonymous** → Check E applies.  
  - `onsite_service` = **true** → Check F applies.  

- **Unresolved Cases:**  
  - Check D’s applicability for `settlement_channel` = **platform**.  
  - Check E’s applicability for `data_access` = **none**.  
  - Check F’s applicability for `onsite_service` = **false**.  

- **No attribute dependencies** observed for Checks A and B (always required).  

---

#### **Final Notes**
- **Do not assume** always/never rules for untested cases (e.g., Check D on platform, Check E on none).  
- **Preserve alternative explanations** (e.g., Check A/B might depend on unobserved factors like name/ID matching).  
- **Use the observed conditions** as a provisional guide, but validate with new data.  

**Cited Trajectory:** R02 (steps 1–7).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**  
Each check applies based on the following conditions derived from the trajectory (R03) and public attributes:

1. **Check A (Entity identity)**  
   - **Observation**: Applicable (reward=1) in this case.  
   - **Rule**: Likely always required, but insufficient evidence to confirm.  
   - **Unresolved**: No explicit attribute dependency identified; requires further testing.

2. **Check B (Account ownership)**  
   - **Observation**: Applicable (reward=1) when `settlement_region` is **domestic** and `data_access` is **anonymous**.  
   - **Rule**: Likely required if **settlement_region = domestic** and/or **data_access ≠ none**.  
   - **Unresolved**: Unclear if both attributes are required or if either suffices.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Inapplicable (reward=0) when `settlement_channel` is **platform**.  
   - **Rule**: Required **only if settlement_channel = direct**.  
   - **Evidence**: Trajectory R03 (step 4) shows reward=0 for `platform`, confirming exclusion.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applicable (reward=1) when `settlement_channel` is **platform**.  
   - **Rule**: Required **if settlement_channel = platform**.  
   - **Evidence**: Trajectory R03 (step 3) confirms applicability under `platform`.

5. **Check E (Data processing terms)**  
   - **Observation**: Applicable (reward=1) when `data_access` is **anonymous**.  
   - **Rule**: Required **if data_access ≠ none** (i.e., **anonymous** or **personal**).  
   - **Evidence**: Trajectory R03 (step 5) confirms applicability under `anonymous`.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Rule**: Likely required **if onsite_service = true**.  
   - **Unresolved**: No evidence in this case (onsite_service = false), but requires testing under `true`.

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on attribute conditions**:  
   - Use `inspect` for checks whose conditions match the application's attributes (e.g., `C` if `settlement_channel = direct`, `D` if `platform`).  
   - Skip checks not triggered by the attributes (e.g., `C` for `platform`).  

2. **Submit report**:  
   - Include only checks with valid findings (e.g., `A`, `B`, `D`, `E` in R03).  
   - Use `submit_report` with findings and evidence IDs from successful inspections.  
   - Decision: **approve** if all applicable checks are consistent; **request_changes** if any defective material is found (e.g., inconsistent terms in `E`).

---

#### **Key Reservations**  
- **Check A** and **Check B** lack definitive attribute dependencies; further testing is needed.  
- **Check F** remains untested in this trajectory (onsite_service = false).  
- **No check is universally required**; applicability depends on specific attribute combinations.  

**Trajectory Reference**: R03 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Based on Trajectory R04**
Each check's applicability is determined by **at most two public attributes**. Below are the inferred conditions and evidence from the provided trajectory.

---

#### **Check A: Entity identity**
- **Observations**:  
  - **Applicable** (reward = 1).  
  - Finding: `consistent` (applicant name matched credential).  
- **Attributes**: No direct dependency on attributes in this case.  
- **Unresolved**: Single example cannot confirm if this check is always required or conditional. Further data needed.  

---

#### **Check B: Account ownership**
- **Observations**:  
  - **Applicable** (reward = 1).  
  - Finding: `account_owner_mismatch` (applicant and owner IDs differ).  
- **Attributes**:  
  - `data_access = personal` (supplier has access to personal data).  
  - Possibly tied to **data_access** (personal) or **supplier_tier** (premium), but only one example exists.  
- **Unresolved**: Need more examples to confirm if this check is required only for `data_access = personal` or other combinations.  

---

#### **Check C: Direct settlement documents**
- **Observations**:  
  - **Applicable** (reward = 1).  
  - Finding: `consistent` (valid documents for direct settlement).  
- **Attributes**:  
  - `settlement_channel = direct`.  
- **Rule**:  
  - **Applicable if `settlement_channel = direct`**.  

---

#### **Check D: Platform payment authorization**
- **Observations**:  
  - **Inapplicable** (reward = 0).  
  - Finding: `consistent` (signature verified).  
- **Attributes**:  
  - `settlement_channel = direct`.  
- **Rule**:  
  - **Applicable if `settlement_channel = platform`**.  

---

#### **Check E: Data processing terms**
- **Observations**:  
  - **Applicable** (reward = 1).  
  - Finding: `consistent` (all required terms present).  
- **Attributes**:  
  - `data_access = personal`.  
- **Rule**:  
  - **Applicable if `data_access = personal`**.  

---

#### **Check F: Onsite staff credentials**
- **Observations**:  
  - **Inapplicable** (reward = 0).  
  - Finding: `consistent` (valid credential).  
- **Attributes**:  
  - `onsite_service = false`.  
- **Rule**:  
  - **Applicable if `onsite_service = true`**.  

---

### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use the rules above to determine which checks are required for the current application.  
   - Example: If `settlement_channel = direct`, inspect **Check C**. If `data_access = personal`, inspect **Check B** and **Check E**.  

2. **Submit Report**:  
   - Include only checks that are **applicable** (based on the rules).  
   - If any **defective finding** (e.g., `account_owner_mismatch`) is found, submit `request_changes`.  
   - Use the `evidence_id` from the inspection for each check.  

3. **Handle Uncertainties**:  
   - For **Check A**, inspect it in all cases unless evidence rules it out.  
   - For **Check B**, re-evaluate if `data_access = personal` and `supplier_tier` is involved.  

---

### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed.  
- **Check B**: Potential dependency on `data_access` and/or `supplier_tier` needs more data.  

**Cite**: Trajectory `R04`, steps 1–7.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### **Observed Applicability Rules**  
From the trajectory **R05** (application `P1`), the following checks were inspected and found applicable based on the recorded conditions:

1. **Check A (Entity identity)**  
   - **Applicable when**: `settlement_region` is **overseas** and `settlement_channel` is **platform**.  
   - **Evidence**: In this case, the check was applicable (`reward=1`), and the observed attributes were `settlement_region="overseas"` and `settlement_channel="platform"`.  
   - **Unresolved**: No other conditions tested. A single example cannot confirm this rule applies universally.  

2. **Check B (Account ownership)**  
   - **Applicable**: Observed as applicable (`reward=1`), but **no attributes** were explicitly tied to its applicability in this case.  
   - **Unresolved**: The conditions for this check remain unknown. It may be always required, or depend on other attributes not tested here.  

3. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **anonymous**.  
   - **Evidence**: The check was applicable (`reward=1`) with `data_access="anonymous"`.  
   - **Unresolved**: No other `data_access` values were tested (e.g., "personal" or "none").  

#### **Untested Possibilities**  
- **Checks C, D, F**: Not inspected in this trajectory. Their applicability conditions are **untested**.  
- **Other combinations**: No data exists to confirm or rule out conditions for checks A, B, or E beyond the observed attributes in R05.  

#### **Procedure for Future Applications**  
1. **Inspect checks A, B, and E** if the application has:  
   - `settlement_region="overseas"` and `settlement_channel="platform"` (for A).  
   - `data_access="anonymous"` (for E).  
2. **Do not assume** checks are always required. Use the observed rules as provisional and re-evaluate with additional data.  
3. **Include only applicable checks** in the report, using findings and evidence IDs from successful inspections.  

#### **Caveats**  
- A single trajectory cannot establish universal rules. For example, check A may apply to other attribute combinations not observed here.  
- The organization’s policy is fixed, but this instance provides **limited evidence** to infer it.  

#### **Cited Trajectory**  
- **R05**: Steps 1–3 (checks A, B, E inspected).  
- **Reward annotations**: All applicable checks earned `reward=1` on first inspection.  

This skill reflects the current evidence and avoids overgeneralization. Further testing is required to validate these provisional rules.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory **R06**, the following rules govern check applicability:

1. **Check A (Entity identity)**  
   - **Always required** regardless of attributes.  
   - *Observation*: Applied in R06 even though `data_access` was "none" and `onsite_service` was false.  
   - *Untested*: No evidence of inapplicability in this case.  

2. **Check B (Account ownership)**  
   - **Always required** regardless of attributes.  
   - *Observation*: Applied in R06 despite `data_access` being "none" and `supplier_tier` being "standard".  
   - *Untested*: No evidence of inapplicability in this case.  

3. **Check C (Direct settlement documents)**  
   - **Required if `settlement_channel` is "direct"**.  
   - *Observation*: Inapplicable in R06 (`settlement_channel` was "platform", reward = 0).  
   - *Untested*: No evidence for "platform" or other conditions.  

4. **Check D (Platform payment authorization)**  
   - **Possibly required if `settlement_channel` is "platform"** (untested).  
   - *Observation*: Not inspected in R06.  
   - *Unconfirmed*: No evidence for or against this condition.  

5. **Check E (Data processing terms)**  
   - **Required if `data_access` is "personal" or "anonymous"**.  
   - *Observation*: Not inspected in R06 (`data_access` was "none").  
   - *Unconfirmed*: No evidence for "none" or other conditions.  

6. **Check F (Onsite staff credentials)**  
   - **Required if `onsite_service` is true**.  
   - *Observation*: Not inspected in R06 (`onsite_service` was false).  
   - *Unconfirmed*: No evidence for false or other conditions.  

---

#### **Procedure for Applying Rules**
1. **Inspect all checks** based on the above rules.  
2. **Use `inspect()`** for each applicable check, noting findings and evidence IDs.  
3. **Submit report** with:  
   - All applicable checks (with findings and evidence IDs).  
   - Decision:  
     - `approve` if all findings are "consistent".  
     - `request_changes` if any finding is "defective" (e.g., "subject_identity_mismatch").  

---

#### **Unresolved Cases**
- **Check D, E, F**: No evidence from R06 to confirm or rule out conditions.  
- **Check A and B**: No evidence to confirm if they are always required.  
- **Check C**: Confirmed only for `settlement_channel` = "direct".  

---

#### **Example from R06**
- **Check A**: Applied (reward = 1) despite `data_access` = "none".  
- **Check B**: Applied (reward = 1) despite `data_access` = "none" and `supplier_tier` = "standard".  
- **Check C**: Not applied (reward = 0) due to `settlement_channel` = "platform".  

**Decision**: `request_changes` due to Check A's "subject_identity_mismatch" finding.  

---

#### **Notes**
- **Always/never rules**: Cannot be inferred from a single example.  
- **Alternative explanations**: For untested checks (D, E, F), consider additional attributes or policies.  
- **Material defects**: Do not invalidate applicability (e.g., Check A was applicable despite a defective finding).  

**Trajectory Reference**: R06 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Data**
- **Check E (Data processing terms):**  
  **Required** when `data_access` is **personal**.  
  - Observed in trajectory **R07** (step 1): `data_access: personal` triggered a successful inspection (`reward: 1`).  
  - Evidence: Terms (`purpose_limitation`, `access_control`, `deletion`) were present in the material.  

- **Checks A (Entity identity) and B (Account ownership):**  
  **Unresolved conditions.**  
  - Both checks were applicable in trajectory **R07** (steps 2–3, `reward: 1`), but their dependency on public attributes is **not determined** by this data.  
  - No public attributes (e.g., `supplier_name`, `entity_id`) are explicitly tied to these checks in the provided records.  

- **Checks C, D, F:**  
  **Not tested** in this trajectory.  
  - No inspections or rewards were recorded for these checks in **R07**.  

---

#### **Untested Possibilities vs. Ruled-Out Cases**
- **Untested:**  
  - Whether checks A/B depend on `supplier_tier` (e.g., `premium` in **R07**) or other attributes.  
  - Conditions for checks C, D, F (e.g., `settlement_channel: platform`, `onsite_service: true`).  

- **Ruled Out:**  
  - No evidence supports that checks A/B depend on `onsite_service` (which was `false` in **R07**) or `settlement_region` (which was `overseas`).  
  - No evidence links checks C/D/F to `data_access: personal` or `supplier_tier: premium` in this instance.  

---

#### **Procedure for Applying Rules**
1. **Inspect Check E** if `data_access` is **personal**.  
   - Use `inspect(application_id, "E")` and include `evidence_id` in the report if applicable.  

2. **Inspect Checks A and B** regardless of attributes (as their conditions are unresolved).  
   - Example: In **R07**, both checks were applied even though their dependency on attributes was unclear.  

3. **Skip Checks C, D, F** unless additional attributes (e.g., `settlement_channel: platform`, `onsite_service: true`) are present.  

4. **Submit Report:**  
   - Include only checks with confirmed applicability (e.g., E in **R07**).  
   - Use `submit_report` with findings and evidence IDs from successful inspections.  
   - Decision: `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.  

---

#### **Limitations and Unresolved Cases**
- **Insufficient Data:**  
  - Checks A/B’s dependency on public attributes remains unresolved.  
  - No observations for checks C, D, F.  

- **No Always/Never Rules:**  
  - A single example (e.g., **R07**) cannot establish universal rules.  
  - Alternative explanations (e.g., checks A/B always required) are preserved.  

Cite: Trajectory **R07** (steps 1–4) provides the only direct evidence for check E’s condition.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Review Checks

#### Observed Applicability Rules (from trajectory R08)
1. **Check A (Entity identity)**  
   - **Applies when**: `settlement_region` is **domestic**.  
   - **Observation**: In R08, `settlement_region` was `domestic`, and the check was applied (reward=1).  
   - **Unresolved**: No data on whether this rule holds for `overseas` settlements.  

2. **Check B (Account ownership)**  
   - **Applies when**: Always required (no attribute dependency observed).  
   - **Observation**: Check was applied in R08 regardless of attributes.  
   - **Unresolved**: No evidence of conditional applicability (e.g., based on `supplier_tier` or `data_access`).  

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R08, `settlement_channel` was `direct`, and the check was applied (reward=1).  
   - **Unresolved**: No data on whether this applies to `platform` settlements.  

4. **Checks D, E, F**  
   - **Unresolved**: No inspections were performed in R08. No evidence to determine applicability rules.  

---

#### Procedure for Applying Rules
1. **Inspect checks based on observed attributes**:  
   - If `settlement_region` is **domestic**, inspect **Check A**.  
   - If `settlement_channel` is **direct**, inspect **Check C**.  
   - Always inspect **Check B** (no attribute dependency).  

2. **Submit report**:  
   - Include findings from applicable checks (A, B, C in R08).  
   - Use `approve` if all findings are consistent; use `request_changes` if any finding is defective.  

---

#### Notes
- **Unresolved cases**:  
  - Check B’s applicability may depend on unobserved attributes (e.g., `data_access`).  
  - Checks D, E, F require additional data to determine rules.  
- **Preserve alternatives**: A single example (e.g., `settlement_region: domestic` for Check A) does not confirm a universal rule.  

**Cited evidence**: Trajectory R08, steps 1–3 (checks B, C, A applied with reward=1).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules (from Trajectory R09)**

1. **Check D (Platform Payment Authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Observation:** In trajectory R09, `settlement_channel` was "platform", and the first inspection of check D returned `reward: 1`. The evidence confirmed `authorized_entity_id == applicant_entity_id` and a valid signature.  
   - **Conclusion:** This check is **required** when the supplier uses a **platform** settlement channel.

2. **Check E (Data Processing Terms)**  
   - **Applies when:** `data_access != "none"`  
   - **Observation:** In trajectory R09, `data_access` was "anonymous", and the first inspection of check E returned `reward: 1`. The evidence confirmed all required terms (`purpose_limitation`, `access_control`, `deletion`) were present.  
   - **Conclusion:** This check is **required** when the supplier has **non-none** data access (i.e., "anonymous" or "personal").

---

#### **Unresolved Conditions (Insufficient Evidence)**

- **Check A (Entity Identity):**  
  - **Observed:** Applied in R09 (`reward: 1`), but no attribute directly linked to its applicability. The supplier name matched the credential, but this is not tied to any public attribute (e.g., `supplier_tier` was "premium" here).  
  - **Possibility:** May be required for **premium-tier** suppliers or always required.  
  - **Untested:** No other trajectories to confirm.

- **Check B (Account Ownership):**  
  - **Observed:** Applied in R09 (`reward: 1`), but no attribute directly linked. The `account_owner_entity_id` matched the applicant's.  
  - **Possibility:** May be required for **premium-tier** suppliers or when an account owner is explicitly defined.  
  - **Untested:** No other trajectories to confirm.

---

#### **Untested Checks (No Observations)**

- **Check C (Direct Settlement Documents):**  
  - **No evidence:** Not inspected in R09. Applicability unknown.  
  - **Possibility:** May depend on `settlement_region == "domestic"` or `settlement_channel == "direct"`.  

- **Check F (Onsite Staff Credentials):**  
  - **No evidence:** Not inspected in R09.  
  - **Possibility:** May depend on `onsite_service == true`.  

---

#### **Procedure for Future Applications**

1. **Inspect checks based on attributes:**  
   - If `settlement_channel == "platform"`, inspect **D**.  
   - If `data_access != "none"`, inspect **E**.  
   - For **premium-tier** suppliers, inspect **A** and **B** (tentative).  
   - If `onsite_service == true`, inspect **F** (tentative).  
   - If `settlement_region == "domestic"` or `settlement_channel == "direct"`, inspect **C** (tentative).  

2. **Submit report:**  
   - Include only checks with `reward: 1` (applicable) and their findings/evidence IDs.  
   - Use `decision: approve` if all applicable checks are consistent; otherwise, `request_changes`.  

---

#### **Notes**  
- **No always/never rules** are inferred from a single trajectory.  
- **Unresolved conditions** (e.g., A, B, C, F) require further data to confirm.  
- **Evidence IDs** (e.g., `V1`, `V2`) are specific to the application and cannot be generalized.  

**Cited Trajectory:** R09 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R10)**

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: Inspected in R10 (step 2) with reward 1. The application had `settlement_channel: "platform"`, and the check was required.  
   - **Evidence**: `{"authorized_entity_id": "U1", "signature_verified": true}`.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: Inspected in R10 (step 3) with reward 1. The application had `data_access: "personal"`, and the check was required.  
   - **Evidence**: Terms included `purpose_limitation`, `access_control`, and `deletion`.  

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: Not inspected in R10 (application had `onsite_service: false`).  
   - **Unresolved**: No evidence of applicability here.  

4. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: Not inspected in R10 (application had `settlement_channel: "platform"`).  
   - **Ruled out**: Not required for `settlement_channel: "platform"`.  

5. **Check A (Entity identity)**  
   - **Applies when**: ?  
   - **Observation**: Inspected in R10 (step 4) with reward 1. The application had `supplier_tier: "premium"`, but no direct attribute links to this check.  
   - **Unresolved**: No clear dependency on public attributes.  

6. **Check B (Account ownership)**  
   - **Applies when**: ?  
   - **Observation**: Inspected in R10 (step 1) with reward 1. The application had `supplier_tier: "premium"`, but no direct attribute links to this check.  
   - **Unresolved**: No clear dependency on public attributes.  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on public attributes**:  
   - **Check D** → If `settlement_channel == "platform"`.  
   - **Check E** → If `data_access == "personal"`.  
   - **Check F** → If `onsite_service == true`.  
   - **Check C** → If `settlement_channel == "direct"`.  
   - **Check A/B** → No attribute-based rule inferred; inspect if required by policy (unresolved).  

2. **Submit report**:  
   - Include only applicable checks (e.g., D, E in R10).  
   - Use findings and evidence IDs from inspections.  
   - If any finding is defective (e.g., A’s `subject_identity_mismatch`), submit `request_changes`.  

---

#### **Unresolved Cases**  
- **Check A/B**: No attribute-based rule inferred. May depend on `supplier_tier` (premium in R10) or other factors.  
- **Check C**: Not required for `settlement_channel: "platform"`; untested for `direct`.  
- **Check F**: Not required for `onsite_service: false`; untested for `true`.  

**Cite**: Trajectory R10, steps 1–5. No other data available for generalization.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R11)**
1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R11, `data_access: personal` triggered inspection of E, which found "consistent" terms. Reward: 1.  
   - **Untested**: Whether `data_access: anonymous` or `none` requires E.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R11, `onsite_service: true` triggered inspection of F, which found "onsite_qualification_invalid". Reward: 1.  
   - **Untested**: Whether `onsite_service: false` excludes F.  

3. **Check C (Direct settlement documents)**  
   - **Does not apply when**: `settlement_channel` is **platform**.  
   - **Observation**: In R11, `settlement_channel: platform` omitted inspection of C. No reward recorded for C.  
   - **Untested**: Whether `settlement_channel: direct` requires C.  

4. **Check D (Platform payment authorization)**  
   - **Untested**: No inspection of D in R11, though `settlement_channel: platform` might imply relevance.  
   - **Evidence**: Absence of D inspection in this case does not rule out its applicability under other conditions.  

5. **Check A (Entity identity)**  
   - **Untested**: No rule inferred. Applied in R11, but no attribute correlation identified.  
   - **Observation**: Inspected successfully (reward: 1), but no attribute condition linked.  

6. **Check B (Account ownership)**  
   - **Untested**: No rule inferred. Applied in R11, but no attribute correlation identified.  
   - **Observation**: Inspected successfully (reward: 1), but no attribute condition linked.  

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - If `data_access: personal`, inspect **E**.  
   - If `onsite_service: true`, inspect **F**.  
   - If `settlement_channel: direct`, inspect **C** (not tested in R11).  
   - If `settlement_channel: platform`, inspect **D** (not tested in R11).  
   - Inspect **A** and **B** unconditionally (no attribute rules inferred yet).  

2. **Submit report**:  
   - Include findings for all applicable checks (e.g., E, F in R11).  
   - Use `request_changes` if any finding is defective (e.g., F in R11).  

3. **Reserve calls**:  
   - Prioritize checks with inferred rules (E, F) first.  
   - Use remaining calls for untested checks (C, D, A, B) if budget allows.  

---

#### **Unresolved Cases**
- **Check A/B**: No attribute correlation identified. Requires more data.  
- **Check C/D**: Only one example provided; cannot confirm rules.  
- **Check D**: `settlement_channel: platform` may require D, but untested.  

**Cite**: Trajectory R11, steps 1–5.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R12**
1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R12, `data_access` was "personal," and the first inspection of Check E returned `reward: 1`, confirming applicability.  
   - **Unresolved**: No data on whether this rule holds for `data_access == "anonymous"` or `"none"`.

2. **Check B (Account ownership)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R12, `onsite_service` was `true`, and the first inspection of Check B returned `reward: 1`, confirming applicability.  
   - **Unresolved**: No data on whether this rule holds for `onsite_service == false`.

3. **Check C (Direct settlement documents)**  
   - **Does not apply when**: `settlement_channel == "platform"`  
   - **Observation**: In R12, `settlement_channel` was "platform," and the first inspection of Check C returned `reward: 0`, indicating inapplicability.  
   - **Unresolved**: No data on whether this check applies for `settlement_channel == "direct"` or `settlement_region == "domestic"`.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attribute conditions**:
   - **Check E**: Always inspect if `data_access == "personal"`.  
   - **Check B**: Always inspect if `onsite_service == true`.  
   - **Check C**: Skip if `settlement_channel == "platform"`; inspect if `settlement_channel == "direct"` (unconfirmed).  
   - **Other checks (A, D, F)**: No evidence in R12; require further data.

2. **Submit report**:
   - Include findings for applicable checks (e.g., Check B and E in R12).  
   - Use `decision: "request_changes"` if any finding is defective (e.g., Check B’s `account_owner_mismatch` in R12).  
   - Do not include checks with no evidence of applicability (e.g., Check C in R12).  

---

#### **Unresolved Cases**
- **Check A (Entity identity)**: No observations in R12.  
- **Check D (Platform payment authorization)**: No observations in R12.  
- **Check F (Onsite staff credentials)**: No observations in R12.  
- **Check C**: Unclear if `settlement_region` or other attributes influence applicability.  

---

#### **Citations**
- **Check E**: R12, step 2 (`reward: 1` for `data_access == "personal"`).  
- **Check B**: R12, step 3 (`reward: 1` for `onsite_service == true`).  
- **Check C**: R12, step 1 (`reward: 0` for `settlement_channel == "platform"`).  

**Note**: These rules are provisional and require validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Based on Observed Trajectory R13**
**Application Attributes:**
- `settlement_region`: domestic  
- `settlement_channel`: direct  
- `data_access`: anonymous  
- `onsite_service`: true  
- `supplier_tier`: standard  

---

#### **Check A: Entity identity**  
- **Observation**: Applied and passed (`reward=1`).  
- **Evidence**: Applicant name matched credential name.  
- **Rule**: **Always required** (no attributes tested; no evidence of conditional applicability).  
- **Unresolved**: No data links this check to any attributes. May be universally required.  

---

#### **Check B: Account ownership**  
- **Observation**: Applied and passed (`reward=1`).  
- **Evidence**: Applicant and account owner entity IDs matched.  
- **Rule**: **Always required** (no attributes tested; no evidence of conditional applicability).  
- **Unresolved**: No data links this check to any attributes. May be universally required.  

---

#### **Check C: Direct settlement documents**  
- **Observation**: Applied and passed (`reward=1`).  
- **Evidence**: `settlement_channel` was `direct`.  
- **Rule**: **Applies only when `settlement_channel` is `direct`.**  
- **Confirmed**: This trajectory satisfies the condition.  
- **Untested**: Whether it applies to `platform` channels.  

---

#### **Check D: Platform payment authorization**  
- **Observation**: **Not inspected** in this trajectory.  
- **Rule**: **Unresolved**. No evidence of applicability or conditions.  
- **Possibility**: May apply when `settlement_channel` is `platform` (opposite of Check C).  

---

#### **Check E: Data processing terms**  
- **Observation**: Applied and passed (`reward=1`).  
- **Evidence**: `data_access` was `anonymous`.  
- **Rule**: **Applies when `data_access` is `anonymous` or `personal`** (not `none`).  
- **Confirmed**: This trajectory satisfies the condition.  
- **Untested**: Whether it applies to `data_access: none`.  

---

#### **Check F: Onsite staff credentials**  
- **Observation**: **Not inspected** in this trajectory.  
- **Rule**: **Unresolved**. No evidence of applicability or conditions.  
- **Possibility**: May apply when `onsite_service` is `true` (as in this application).  

---

### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use **Check C** if `settlement_channel` is `direct`.  
   - Use **Check E** if `data_access` is `anonymous` or `personal`.  
   - Use **Check A** and **Check B** unconditionally (based on this trajectory).  
2. **Ignore untested checks** (D, F) unless attributes suggest applicability.  
3. **Submit report** with findings for applicable checks. If any finding is defective, use `request_changes`; otherwise, `approve`.  

---

### **Unresolved Cases**
- **Check D**: No data to confirm applicability.  
- **Check F**: No data to confirm applicability.  
- **Check A/B**: No attributes tested; may be universally required.  

**Cite**: Trajectory R13 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Each check is determined by **at most two** of the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. Below are the inferred conditions based on **trajectory R14** (application `P1`):

---

#### **Check A: Entity identity**  
- **Applies when**: `data_access` is **personal**  
- **Observation**: Reward = 1 (applicable). The check was performed on `data_access: personal`, and the finding was `subject_identity_mismatch`.  
- **Unresolved**: No evidence of when this check is **not** required (e.g., if `data_access` is `none` or `anonymous`).  

---

#### **Check B: Account ownership**  
- **Applies when**: `data_access` is **personal**  
- **Observation**: Reward = 1 (applicable). The check was performed on `data_access: personal`, and the finding was `consistent`.  
- **Unresolved**: No evidence of when this check is **not** required.  

---

#### **Check C: Direct settlement documents**  
- **Does not apply when**: `settlement_channel` is **direct**  
- **Observation**: Reward = 0 (inapplicable). The check was performed on `settlement_channel: direct`, but the reward indicated it was not required.  
- **Unresolved**: No evidence of when this check **is** required (e.g., if `settlement_channel` is **platform**).  

---

#### **Check D: Platform payment authorization**  
- **Does not apply when**: `settlement_channel` is **direct**  
- **Observation**: Reward = 0 (inapplicable). The check was performed on `settlement_channel: direct`, but the reward indicated it was not required.  
- **Unresolved**: No evidence of when this check **is** required (e.g., if `settlement_channel` is **platform**).  

---

#### **Check E: Data processing terms**  
- **Applies when**: `data_access` is **personal**  
- **Observation**: Reward = 1 (applicable). The check was performed on `data_access: personal`, and the finding was `consistent`.  
- **Unresolved**: No evidence of when this check is **not** required.  

---

#### **Check F: Onsite staff credentials**  
- **Applies when**: `onsite_service` is **true**  
- **Observation**: Reward = 1 (applicable). The check was performed on `onsite_service: true`, and the finding was `consistent`.  
- **Unresolved**: No evidence of when this check is **not** required (e.g., if `onsite_service` is **false**).  

---

### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `data_access`, `onsite_service`, `settlement_channel`.  
2. **Select applicable checks** based on the above rules.  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit a report** with:  
   - All applicable checks (with their `finding` and `evidence_id`).  
   - Decision:  
     - `request_changes` if any finding is **defective** (e.g., `subject_identity_mismatch`).  
     - `approve` otherwise.  

---

### **Unresolved Cases**
- **Check C and D**: No evidence of conditions where they **are** required (e.g., `settlement_channel: platform`).  
- **Checks A, B, E**: No evidence of when they are **not** required (e.g., `data_access: none` or `anonymous`).  
- **Check F**: No evidence of when it is **not** required (e.g., `onsite_service: false`).  

**Note**: A single trajectory cannot confirm always/never rules. These rules are provisional and require further validation with additional data.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Review Policy

#### **Applicability Rules (Derived from Trajectory R15)**

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R15, `onsite_service: true` triggered inspection of Check F, which found a defect (`onsite_qualification_invalid`).  
   - **Untested Possibility**: Whether `onsite_service: false` would rule out Check F.  
   - **Evidence**: Step 1, R15: `onsite_service: true` → Check F required.

2. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R15, `data_access: anonymous` triggered Check E, which passed (`consistent`).  
   - **Untested Possibility**: Whether `data_access: none` would rule out Check E.  
   - **Evidence**: Step 2, R15: `data_access: anonymous` → Check E required.

3. **Check A (Entity Identity)**  
   - **Applies when**: Always required (no attributes tested).  
   - **Observation**: In R15, Check A was required regardless of attributes (`data_access: anonymous`).  
   - **Untested Possibility**: Whether `data_access: none` would rule out Check A.  
   - **Evidence**: Step 3, R15: Check A required with no attribute dependency inferred.

4. **Check B (Account Ownership)**  
   - **Applies when**: Always required (no attributes tested).  
   - **Observation**: In R15, Check B was required regardless of attributes (`data_access: anonymous`).  
   - **Untested Possibility**: Whether `data_access: none` would rule out Check B.  
   - **Evidence**: Step 4, R15: Check B required with no attribute dependency inferred.

5. **Checks C (Direct Settlement Documents) and D (Platform Payment Authorization)**  
   - **No evidence** in R15.  
   - **Untested Possibility**: Conditions for C and D remain unresolved.  
   - **Evidence**: Not inspected in R15; no rule inferred.

---

#### **Procedure for Applying Rules**

1. **Inspect Checks Based on Attributes**:  
   - For **Check F**, inspect if `onsite_service: true`.  
   - For **Check E**, inspect if `data_access ≠ "none"`.  
   - For **Checks A and B**, inspect always (no attribute dependency observed).  
   - For **Checks C and D**, no rule derived from R15; skip unless new evidence emerges.

2. **Submit Report**:  
   - Include findings and evidence IDs from all applicable checks.  
   - If any finding is defective (e.g., Check F in R15), set `decision: request_changes`.  
   - Example: In R15, Check F failed → `request_changes` was submitted.

3. **Reserve Final Call**:  
   - Ensure all applicable checks are included even if a defect is found (as in R15).

---

#### **Key Notes**
- **No single example confirms universal rules** (e.g., Check A/B might depend on untested attributes).  
- **Check C/D rules** require further data.  
- **Material defects** (e.g., invalid credentials) can still earn process rewards (as in R15, Check F).  
- **Uninspected checks** (C/D) are unobserved; do not assume inapplicability.  

**Cited Evidence**: Trajectory R15, Steps 1–5.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R16)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied successfully with reward `1` when the applicant's name matched the credential name.  
   - **Condition**: No direct link to public attributes (name is not an attribute). Likely **always required**, but **unresolved** due to insufficient data.  
   - **Unresolved**: Need more examples to confirm if this check is always required or depends on attributes like `supplier_tier`.

2. **Check B (Account ownership)**  
   - **Observation**: Applied successfully with reward `1` when the applicant's entity ID matched the account owner's.  
   - **Condition**: Likely **always required**, but **unresolved**. No attributes directly correlate with this check.  
   - **Unresolved**: No evidence ties this check to any attribute (e.g., `supplier_tier` or `data_access`).

3. **Check F (Onsite staff credentials)**  
   - **Observation**: Inspected but received reward `0` (inapplicable) despite `onsite_service: true`.  
   - **Condition**: **Untested possibility** that this check is **not required** when `onsite_service: true`.  
   - **Evidence rules out**: Not required in this case, but **alternative explanation** could be that the material was defective (though finding was "consistent").  
   - **Unresolved**: Need more data to determine if `onsite_service` or other attributes (e.g., `data_access`) influence this check.

#### **Checks Not Observed in This Trajectory**
- **C (Direct settlement documents)**, **D (Platform payment authorization)**, **E (Data processing terms)**: No inspections recorded. **Unresolved** conditions; cannot infer applicability rules.

#### **Procedure for Future Applications**
1. **Always inspect checks A and B** (based on this trajectory’s success).  
2. **Inspect F only if** `onsite_service: true` (but note this may not be required, as seen in R16).  
3. **For C, D, E**: Inspect based on attributes (e.g., `settlement_region`, `settlement_channel`, `data_access`) if applicable, but **no rules are confirmed** yet.  
4. **Submit report** with findings from applicable checks and decision (`approve` if all findings are consistent; `request_changes` if any defective material is found).

#### **Caveats**
- **Single example limitations**: Cannot confirm always/never rules for A, B, or F.  
- **Material validity vs. applicability**: A defective material (e.g., mismatched names) may still earn a reward `1` if the check applies.  
- **Budget constraints**: Prioritize checks with confirmed applicability (A, B) to avoid exhausting the 12-call budget.  

#### **Trajectory Citations**
- **R16**: Steps 1–4 (checks A, B, F inspected; task success: true).  
- **Unresolved cases**: C, D, E, and attributes like `supplier_tier` for A/B.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### Applicability Rules for Checks

**Check A (Entity identity):**  
- **Observation:** Applied in this case, finding was "consistent."  
- **Rule:** Always required. No attributes directly tied to this check in the given data.  
- **Unresolved:** No evidence of conditional applicability; cannot confirm if always required or dependent on unobserved attributes.  

**Check B (Account ownership):**  
- **Observation:** Applied, finding was "consistent."  
- **Rule:** Always required. No attributes directly tied to this check in the given data.  
- **Unresolved:** No evidence of conditional applicability; cannot confirm if always required or dependent on unobserved attributes.  

**Check C (Direct settlement documents):**  
- **Observation:** Not applied in this case.  
- **Rule:** Likely required when `settlement_channel` is **direct**.  
- **Unresolved:** Not tested here (channel is **platform**). No evidence for other conditions.  

**Check D (Platform payment authorization):**  
- **Observation:** Not applied in this case.  
- **Rule:** Likely required when `settlement_channel` is **platform**.  
- **Unresolved:** Not tested here (channel is **platform**). No evidence for other conditions.  

**Check E (Data processing terms):**  
- **Observation:** Not applied in this case.  
- **Rule:** Likely required when `data_access` is **anonymous** or **personal**.  
- **Unresolved:** Not tested here (`data_access` is **none**). No evidence for other conditions.  

**Check F (Onsite staff credentials):**  
- **Observation:** Applied, finding was "consistent."  
- **Rule:** Required when `onsite_service` is **true**.  
- **Confirmed:** This case had `onsite_service: true`, and the check was applied.  

---

### Procedure for Applying Rules

1. **Identify Application Attributes:**  
   Use the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine applicable checks.  

2. **Select Applicable Checks:**  
   - **Always required:** A, B (based on single example).  
   - **Conditional:**  
     - C: `settlement_channel == direct`  
     - D: `settlement_channel == platform`  
     - E: `data_access != none`  
     - F: `onsite_service == true`  

3. **Inspect and Submit Report:**  
   - Perform `inspect` for all applicable checks.  
   - Include findings and evidence IDs from inspections.  
   - If any finding is **defective**, submit `request_changes`; otherwise, `approve`.  

---

### Resolved and Unresolved Cases

- **Resolved:**  
  - **F** is required when `onsite_service` is **true**.  

- **Unresolved:**  
  - **A** and **B** may be always required, but no attribute dependencies confirmed.  
  - **C, D, E** conditions inferred from attributes but not tested in this case.  
  - No evidence of `supplier_tier` or `settlement_region` affecting any check.  

---

### Example Application

For a new application with `onsite_service: true`, apply **Check F**. For `settlement_channel: platform`, apply **Check D**. For `data_access: personal`, apply **Check E**.  

**Cite:** Trajectory R17 (steps 1–3).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Review Policy

#### **Check Applicability Rules (Based on Trajectory R18)**

1. **Check A (Entity Identity)**  
   - **Observations**: Applied in this case (reward = 1). The applicant's name matched the credential's name.  
   - **Rule**: Likely **always required**, as no public attributes were explicitly tied to its applicability.  
   - **Unresolved**: No evidence to confirm dependency on public attributes (e.g., `supplier_tier` or `settlement_region`).  

2. **Check B (Account Ownership)**  
   - **Observations**: Applied (reward = 1). Applicant's entity ID matched the account owner's.  
   - **Rule**: Likely **always required**, as no public attributes were tied to its applicability.  
   - **Unresolved**: No evidence to confirm dependency on public attributes (e.g., `data_access`).  

3. **Check C (Direct Settlement Documents)**  
   - **Observations**: **Not applied** (reward = 0). Settlement channel was `direct`, but the check was not required.  
   - **Rule**: **Not applicable** under this configuration.  
   - **Unresolved**: Cannot confirm if `settlement_channel = direct` is a condition for applicability (conflict with reward = 0).  

4. **Check D (Platform Payment Authorization)**  
   - **Observations**: **Not applied** (reward = 0). Settlement channel was `direct`.  
   - **Rule**: **Applicable only if `settlement_channel = platform`**.  
   - **Unresolved**: No evidence for other conditions (e.g., `settlement_region`).  

5. **Check E (Data Processing Terms)**  
   - **Observations**: Applied (reward = 1). Data access was `personal`, and all terms were present.  
   - **Rule**: **Applicable if `data_access = personal`**.  
   - **Unresolved**: No data for `data_access = anonymous` or `none`.  

6. **Check F (Onsite Staff Credentials)**  
   - **Observations**: **Not applied** (reward = 0). Onsite service was `true`, but the check was not required.  
   - **Rule**: **Unresolved**. No clear dependency on `onsite_service` or other attributes.  

---

#### **Procedure for Applying the Rules**
1. **Inspect all checks** where the rule is confirmed (e.g., Check D if `settlement_channel = platform`, Check E if `data_access = personal`).  
2. **Include Check A and B** in all reports (tentatively always required).  
3. **Exclude Check C and F** unless further data confirms their applicability.  
4. **Submit a report** with findings for applicable checks and a decision of `approve` if all findings are `consistent`.  

#### **Unresolved Cases**
- **Check C**: `settlement_channel = direct` does not confirm applicability (conflict with reward = 0).  
- **Check F**: `onsite_service = true` does not confirm applicability (conflict with reward = 0).  
- **Check A/B**: No public attributes confirmed as conditions; require more data to validate.  

#### **Citations**
- Trajectory R18:  
  - Check D: `settlement_channel = direct` → reward = 0 (not applied).  
  - Check E: `data_access = personal` → reward = 1 (applied).  
  - Check C: `settlement_channel = direct` → reward = 0 (not applied).  

This skill preserves alternative explanations and avoids overgeneralization from limited evidence.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Inferred from Trajectory R19)**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R19, the check was applicable (reward=1) for a `settlement_channel` of `"direct"`.  
   - **Untested Possibility**: Not applicable for `settlement_channel == "platform"`.  
   - **Evidence**: Step 2 (inspect C) with evidence ID `V2`.

2. **Check E (Data processing terms)**  
   - **Does not apply when**: `data_access == "none"`  
   - **Observation**: In R19, the check was inapplicable (reward=0) for `data_access == "none"`.  
   - **Untested Possibility**: May apply for `data_access == "anonymous"` or `"personal"`.  
   - **Evidence**: Step 1 (inspect E) with evidence ID `V1`.

3. **Check A (Entity identity)**  
   - **Observation**: Applicable (reward=1) in this case, but **no attributes** were explicitly tied to its applicability.  
   - **Unresolved Condition**: Cannot determine dependency on attributes (e.g., `supplier_tier`, `settlement_region`) due to insufficient data.  
   - **Evidence**: Step 3 (inspect A) with evidence ID `V3`.

---

#### **Untested Checks (No Observations in R19)**
- **Checks B, D, F**: No inspections or rewards recorded. Their applicability depends on unknown combinations of attributes (e.g., `onsite_service`, `supplier_tier`, or `settlement_region`).  
- **Example**: Check F (Onsite staff credentials) might depend on `onsite_service == true`, but this is unconfirmed.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `inspect` for **Check C** if `settlement_channel == "direct"`.  
   - Skip **Check E** if `data_access == "none"`.  
   - For **Check A**, inspect regardless of attributes (current evidence suggests applicability, but this may change with more data).  

2. **Submit Report**:  
   - Include findings from applicable checks (e.g., C and A in R19).  
   - Use `submit_report` with `decision: "approve"` if all applicable checks are consistent.  

---

#### **Limitations**
- **Single-example constraints**: No always/never rules are asserted (e.g., Check A’s applicability is unresolved).  
- **Unconfirmed dependencies**: Rules for B, D, F, and Check A require further data.  

**Cite**: Trajectory R19, steps 1–4.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Review Policy

#### **Applicability Rules (Based on Trajectory R20)**

1. **Check A (Entity identity)**  
   - **Observations**: Applied when `applicant_name` matches `credential_name` (reward = 1).  
   - **Rule**: Likely **always required** (no attributes explicitly trigger it).  
   - **Unresolved**: No conditions identified; further examples needed to confirm.

2. **Check B (Account ownership)**  
   - **Observations**: Applied when `applicant_entity_id` matches `account_owner_entity_id` (reward = 1).  
   - **Rule**: Likely **always required** (no attributes explicitly trigger it).  
   - **Unresolved**: No conditions identified; further examples needed to confirm.

3. **Check C (Direct settlement documents)**  
   - **Observations**: Inapplicable when `settlement_channel` is **platform** (reward = 0).  
   - **Rule**: **Applicable only if `settlement_channel` is "direct"**.  
   - **Untested**: Not tested for `settlement_channel = direct`.

4. **Check D (Platform payment authorization)**  
   - **Observations**: Applied when `settlement_channel` is **platform** (reward = 1).  
   - **Rule**: **Applicable only if `settlement_channel` is "platform"**.  
   - **Untested**: Not tested for `settlement_channel = direct`.

5. **Check E (Data processing terms)**  
   - **Observations**: Applied when `data_access` is **anonymous** (reward = 1).  
   - **Rule**: **Applicable if `data_access` is "anonymous" or "personal"**.  
   - **Untested**: Not tested for `data_access = none`.

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Inapplicable when `onsite_service` is **false** (reward = 0).  
   - **Rule**: **Applicable only if `onsite_service` is "true"**.  
   - **Untested**: Not tested for `onsite_service = true`.

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attributes**:  
   - Use the above rules to determine which checks are required for the current application.  
   - Example: If `settlement_channel = platform`, inspect **Check D**; if `onsite_service = true`, inspect **Check F**.

2. **Collect findings and evidence IDs** for all applicable checks.  
   - Use `inspect(application_id, check_id)` for each required check.  
   - Record `finding` and `evidence_id` from successful inspections.

3. **Submit report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - If any finding is **defective** (e.g., `inconsistent`), set `decision = "request_changes"`.  
   - Otherwise, `decision = "approve"`.

---

#### **Limitations and Unresolved Cases**

- **Single-example constraints**:  
  - Rules for **Check A**, **B**, and **E** are provisional; further data is needed to confirm they are always required or conditional.  
  - **Check C**, **D**, and **F** are supported by this case but require testing under opposite conditions (e.g., `settlement_channel = direct` for Check C).

- **No attribute overlap**:  
  - Rules are based on individual attributes (e.g., `settlement_channel`, `onsite_service`) and do not combine multiple attributes (as per policy constraints).

- **Material validity vs. applicability**:  
  - A defective material (e.g., invalid signature) can still earn a reward of 1 for applicability.  
  - Defects (e.g., `inconsistent` findings) require `request_changes`, regardless of applicability.

---

#### **Example Report (for R20)**

```json
{
  "checks": [
    {"check_id": "D", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "A", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```

**Note**: This report includes only checks applicable under the observed conditions (`settlement_channel = platform`, `data_access = anonymous`, `onsite_service = false`).
</trajectory_skill>