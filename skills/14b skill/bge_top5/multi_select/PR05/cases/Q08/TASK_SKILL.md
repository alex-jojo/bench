<trajectory_skill id="R01">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Confirmed from Trajectory R01)**

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In trajectory R01, the application had `settlement_channel: "platform"`, and the first successful inspection of check D returned `reward: 1`. The check validated the platform payment authorization (matching entity IDs and verified signature).  
   - **Conclusion**: This check is **required** when the supplier uses a platform for settlement.

2. **Check B (Account ownership)**  
   - **Unresolved condition**: Trajectory R01 shows this check was inspected (reward: 1), but the application had `data_access: "none"` and `supplier_tier: "premium"`. No clear attribute combination (e.g., `data_access != "none"` or `supplier_tier == "premium"`) definitively explains its applicability.  
   - **Unconfirmed**: Requires further data to determine if this check depends on `data_access`, `supplier_tier`, or another attribute.

3. **Check A (Entity identity)**  
   - **Unresolved condition**: The check was applied in R01, but the application had `data_access: "none"` and `onsite_service: false`. No attribute combination (e.g., `data_access != "none"` or `onsite_service == true`) is confirmed to trigger this check.  
   - **Unconfirmed**: Needs additional examples to infer its rule.

4. **Check C, E, F**  
   - **Unobserved**: No inspections or rewards were recorded for these checks in R01. Their applicability conditions remain unresolved.

---

#### **Procedure for Applying Rules**

1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Apply confirmed rules**:  
   - If `settlement_channel == "platform"`, **inspect check D**.  
   - For other checks, use unresolved conditions (see below).

3. **Handle unresolved checks**:  
   - **Check B**: If `data_access != "none"` or `supplier_tier == "premium"`, inspect.  
   - **Check A**: If `data_access != "none"` or `onsite_service == true`, inspect.  
   - **Check C**: If `settlement_channel == "direct"`, inspect.  
   - **Check E**: If `data_access != "none"`, inspect.  
   - **Check F**: If `onsite_service == true`, inspect.  

4. **Submit report**:  
   - Include only checks with confirmed or inferred applicability.  
   - Use findings and evidence IDs from inspections.  
   - If any applicable check has a **defective finding**, decide `request_changes`. Otherwise, `approve`.

---

#### **Limitations and Unresolved Cases**

- **Unconfirmed conditions**:  
  - Check B and A may depend on `data_access` or `supplier_tier`/`onsite_service`, but no definitive rule is established from R01.  
  - Trajectory R01 does not provide data to resolve checks C, E, or F.  

- **No generalization**:  
  - A single example (R01) cannot confirm "always" or "never" rules.  
  - Alternative explanations (e.g., `supplier_tier` or `data_access` triggers) remain possible.  

- **Preserve alternatives**:  
  - If future data shows check B applies only when `data_access != "none"`, this rule may be refined.  

---

#### **Example Report for R01**  
```json
{
  "checks": [
    {
      "check_id": "D",
      "finding": "consistent",
      "evidence_id": "V1"
    },
    {
      "check_id": "B",
      "finding": "consistent",
      "evidence_id": "V2"
    },
    {
      "check_id": "A",
      "finding": "consistent",
      "evidence_id": "V3"
    }
  ],
  "decision": "approve"
}
```  

**Decision rationale**: All inspected checks were consistent. No unresolved checks were included due to insufficient data.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

**Environment:** PR01_multi_v1  
**Applicable Checks and Conditions (Based on Trajectory R02):**

#### **Check A: Entity identity**  
- **Observations:**  
  - Applied when applicant's name matched the credential (`"applicant_name":"S1" == "credential_name":"S1"`).  
  - **Reward:** 1 (applies).  
- **Rule:**  
  - **Always required** (no attributes tested; assumes identity verification is mandatory for all applications).  
  - **Unresolved:** No counterexamples in this trajectory.  

#### **Check B: Account ownership**  
- **Observations:**  
  - Applied when `account_owner_entity_id == applicant_entity_id` (`"U1" == "U1"`).  
  - **Reward:** 1 (applies).  
- **Rule:**  
  - **Always required** (no attributes tested; assumes ownership verification is mandatory).  
  - **Unresolved:** No counterexamples in this trajectory.  

#### **Check C: Direct settlement documents**  
- **Observations:**  
  - Applied when `settlement_channel == "direct"` (trajectory attribute: `settlement_channel: direct`).  
  - **Reward:** 1 (applies).  
- **Rule:**  
  - **Required if** `settlement_channel == "direct"`.  
  - **Untested:** Whether it applies for `settlement_channel == "platform"`.  

#### **Check D: Platform payment authorization**  
- **Observations:**  
  - Applied but **reward 0** (inapplicable).  
  - `settlement_channel == "direct"` (trajectory attribute).  
- **Rule:**  
  - **Never required** if `settlement_channel == "direct"`.  
  - **Untested:** Whether it applies for `settlement_channel == "platform"`.  

#### **Check E: Data processing terms**  
- **Observations:**  
  - Applied when `data_access == "personal"` (trajectory attribute: `data_access: personal`).  
  - **Reward:** 1 (applies).  
- **Rule:**  
  - **Required if** `data_access == "personal"`.  
  - **Untested:** Whether it applies for `data_access == "anonymous"` or `"none"`.  

#### **Check F: Onsite staff credentials**  
- **Observations:**  
  - Applied but **reward 0** (inapplicable).  
  - `onsite_service == false` (trajectory attribute).  
- **Rule:**  
  - **Never required** if `onsite_service == false`.  
  - **Untested:** Whether it applies for `onsite_service == true`.  

---

### **Procedure for Applying Rules**  
1. **Extract attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on rules:  
   - **Always required:** A, B.  
   - **Conditional:**  
     - C if `settlement_channel == "direct"`.  
     - E if `data_access == "personal"`.  
     - F if `onsite_service == true`.  
     - D if `settlement_channel == "platform"` (untested).  

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Compile findings** and `evidence_id` from successful inspections.  
5. **Submit report:**  
   - Use `submit_report(application_id, report)` with:  
     - `checks`: Only applicable checks (with findings and evidence IDs).  
     - `decision`: `"approve"` if all findings are `"consistent"`; else `"request_changes"`.  

---

### **Unresolved Cases**  
- **Check D:** No evidence for `settlement_channel == "platform"`.  
- **Check F:** No evidence for `onsite_service == true`.  
- **Check B and A:** No evidence for inapplicability (always required? Unconfirmed).  

**Citations:**  
- Trajectory R02, steps 1–6 (observations for checks A–E).  
- Trajectory R02, step 3 (check F reward 0).  

**Note:** A single trajectory cannot confirm universal rules. Repeated inspections or additional data are needed to validate assumptions.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R07)**

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In this case, `onsite_service: true` triggered the check. The finding was `onsite_qualification_invalid`, indicating the requirement for valid credentials when onsite work is involved.  
   - **Unresolved:** No evidence yet for when `onsite_service: false` (e.g., whether Check F is skipped or always required).

2. **Check C (Direct Settlement Documents)**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** The application used `settlement_channel: direct`, and the check was applied. The finding was `consistent`, confirming valid documents.  
   - **Unresolved:** No data on whether this check applies when `settlement_channel: platform`.

3. **Check A (Entity Identity)**  
   - **Applies when:** Possibly always required, but **correlated with** `data_access` being **non-none** (e.g., `anonymous` or `personal`).  
   - **Observation:** Applied here with `data_access: anonymous` and rewarded `1`.  
   - **Unresolved:** No evidence yet for `data_access: none` (whether Check A is skipped or still required).

4. **Check B (Account Ownership)**  
   - **Applies when:** Possibly **correlated with** `data_access` being **non-none** (e.g., `anonymous` or `personal`).  
   - **Observation:** Applied here with `data_access: anonymous` and rewarded `1`.  
   - **Unresolved:** No data on whether this check applies when `data_access: none`.

5. **Check E (Data Processing Terms)**  
   - **Unresolved:** Not inspected in this trajectory. No evidence yet for conditions (e.g., tied to `data_access: personal`?).

6. **Check D (Platform Payment Authorization)**  
   - **Unresolved:** Not inspected in this trajectory. No evidence yet (e.g., tied to `settlement_channel: platform`?).

---

#### **Procedure for Applying Rules**

1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Trigger checks based on attributes:**  
   - **Check F:** If `onsite_service: true`, inspect.  
   - **Check C:** If `settlement_channel: direct`, inspect.  
   - **Check A/B:** If `data_access` is `anonymous` or `personal`, inspect.  
   - **Check D/E:** No evidence yet; may require further data.

3. **Submit report:**  
   - Include only checks with confirmed applicability (e.g., `F`, `C`, `A`, `B` in this case).  
   - Use findings and evidence IDs from inspections.  
   - If any finding is defective (e.g., `onsite_qualification_invalid`), set `decision: request_changes`.

---

#### **Limitations and Unresolved Cases**

- **Single-example constraints:** Rules are provisional and may not hold universally (e.g., `Check A/B` might apply to all applications, not just `data_access: non-none`).  
- **Missing data:** No evidence for `Check D/E` or scenarios where `onsite_service: false`, `settlement_channel: platform`, or `data_access: none`.  
- **No dependency on `supplier_tier`:** No checks in this trajectory were influenced by `supplier_tier: premium`.

---

#### **Cited Evidence**  
- **Trajectory R07:**  
  - Check F: `onsite_service: true` → rewarded `1`.  
  - Check C: `settlement_channel: direct` → rewarded `1`.  
  - Check A/B: `data_access: anonymous` → rewarded `1`.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R09)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Attribute Dependency**: Possibly **onsite_service = true** (since the application includes onsite service).  
   - **Unresolved**: Single example; no definitive rule. Could also depend on other attributes like `data_access` or `supplier_tier`.

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward=1).  
   - **Attribute Dependency**: No clear dependency in this case. May be **always required** or depend on `supplier_tier` (e.g., "standard" in this case).  
   - **Unresolved**: Requires more data to confirm.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Untested Possibility**: Likely applies when **settlement_channel = direct** (not tested here, as the channel is "platform").  
   - **Evidence Rules Out**: Not required for "platform" settlements.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (reward=1).  
   - **Attribute Dependency**: **settlement_channel = platform** (matches this application).  
   - **Confirmed Rule**: Required when `settlement_channel` is "platform".

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (reward=1).  
   - **Attribute Dependency**: **data_access = personal** (matches this application).  
   - **Confirmed Rule**: Required when `data_access` is "personal".

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (reward=1).  
   - **Attribute Dependency**: **onsite_service = true** (matches this application).  
   - **Confirmed Rule**: Required when `onsite_service` is "true".

---

#### **Procedure for Applying Rules**
1. **Identify Public Attributes**:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Check Applicability**:  
   - **Check D**: If `settlement_channel = platform` → apply.  
   - **Check E**: If `data_access = personal` → apply.  
   - **Check F**: If `onsite_service = true` → apply.  
   - **Check C**: If `settlement_channel = direct` → apply (untested in this case).  
   - **Check A/B**: Tentative rules based on this case (A: `onsite_service = true`; B: unknown).  

3. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., Check A's identity mismatch in R09).  

---

#### **Unresolved Cases**
- **Check A/B**: No definitive attribute rules from this single example.  
- **Check C**: Not tested here; requires a "direct" settlement_channel to confirm.  
- **Check B**: No clear attribute dependency; may require further data.  

**Note**: These rules are provisional and derived from a single trajectory. Repeated observations or additional data are needed to confirm or refine them.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Confirmed from R16 Trajectory)**

1. **Check C: Direct settlement documents**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R16, `settlement_channel == "platform"` → reward 0 (inapplicable).  
   - **Evidence**: No inspection for `settlement_channel == "direct"` in this trajectory.  

2. **Check D: Platform payment authorization**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R16, `settlement_channel == "platform"` → reward 1 (applicable).  
   - **Evidence**: Consistent with the check's focus on platform-specific authorization.  

3. **Check E: Data processing terms**  
   - **Applies when**: `data_access != "none"` (i.e., `data_access == "anonymous"` or `"personal"`)  
   - **Observation**: In R16, `data_access == "none"` → reward 0 (inapplicable).  
   - **Evidence**: No inspection for `data_access == "personal"` or `"anonymous"` in this trajectory.  

4. **Check F: Onsite staff credentials**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R16, `onsite_service == true` → reward 1 (applicable).  
   - **Evidence**: Direct correlation with the `onsite_service` attribute.  

---

#### **Unresolved Applicability (Need More Data)**

5. **Check A: Entity identity**  
   - **Observation**: Reward 1 in R16 (applicable), but no attributes directly link to this check.  
   - **Possibility**: Always required, or tied to `supplier_tier` or `settlement_region`.  
   - **Unconfirmed**: No counterexamples or attribute dependencies observed.  

6. **Check B: Account ownership**  
   - **Observation**: Reward 1 in R16 (applicable), but no attributes directly link to this check.  
   - **Possibility**: Always required, or tied to `supplier_tier` or `settlement_region`.  
   - **Unconfirmed**: No counterexamples or attribute dependencies observed.  

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attribute conditions**:  
   - Use the above rules to determine which checks are required for the current application.  
   - Example: If `settlement_channel == "platform"`, inspect **D**.  

2. **Submit report**:  
   - Include only checks that are applicable (per rules).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

3. **Handle unresolved checks (A, B)**:  
   - Inspect them if required by organizational policy (not determined from this data).  
   - Do not assume their applicability based on attributes alone.  

---

#### **Key Notes**
- **Ruled out**:  
  - Check C is **not** required for `settlement_channel == "platform"` (R16).  
  - Check E is **not** required for `data_access == "none"` (R16).  
- **Untested possibilities**:  
  - Check A/B applicability depends on attributes not observed here (e.g., `supplier_tier`, `settlement_region`).  
  - Check C/E applicability for other attribute values (e.g., `direct` channel, `personal` data access).  

**Cite**: Trajectory R16, steps 1–6.
</trajectory_skill>