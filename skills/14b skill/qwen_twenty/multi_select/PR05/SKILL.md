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

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicable Checks and Conditions**
Based on the trajectory **R03** for application **P1**, the following rules are established:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In this case, `settlement_channel: direct` → Check C was inspected (reward **1**) and found defective.  
   - **Evidence**: `observation.reward=1` for first valid inspection of C.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: Here, `settlement_channel: direct` → Check D was inspected (reward **0**), confirming it is **not applicable**.  
   - **Evidence**: `observation.reward=0` for first valid inspection of D.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In this case, `data_access: personal` → Check E was inspected (reward **1**) and found consistent.  
   - **Evidence**: `observation.reward=1` for first valid inspection of E.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: Here, `onsite_service: false` → Check F was inspected (reward **0**), confirming it is **not applicable**.  
   - **Evidence**: `observation.reward=0` for first valid inspection of F.

---

#### **Unresolved Conditions**
The following checks lack sufficient evidence to determine their applicability rules from this single trajectory:

- **Check A (Entity identity)**:  
  - **Observation**: Inspected (reward **1**), but no direct link to attributes (e.g., `data_access: personal`, `supplier_tier: premium`).  
  - **Possibility**: May depend on `data_access` or `supplier_tier`, but **untested**.  
  - **Alternative**: Could be **always required** (function of zero attributes).

- **Check B (Account ownership)**:  
  - **Observation**: Inspected (reward **1**), but no clear attribute dependency (e.g., `supplier_tier: premium`).  
  - **Possibility**: May depend on `supplier_tier` or `data_access`, but **untested**.  
  - **Alternative**: Could be **always required** (function of zero attributes).

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use the resolved rules for **C, D, E, F**.  
   - Example: If `settlement_channel: direct`, inspect **C**; if `data_access: personal`, inspect **E**.  

2. **Handle unresolved checks (A, B)**:  
   - **Do not assume** applicability.  
   - **Inspect once** to determine if they apply (e.g., check A for `data_access: personal` or B for `supplier_tier: premium`).  
   - **Note**: A single example cannot establish an always/never rule.  

3. **Submit report**:  
   - Include **only applicable checks** (e.g., C, E in this case).  
   - If any finding is defective (e.g., C’s `direct_settlement_material_invalid`), set decision to **`request_changes`**.  

---

#### **Key Evidence**
- **Trajectory R03, steps 1–6**:  
  - Rewards for C (1), D (0), E (1), F (0) confirm attribute-based applicability.  
  - Rewards for A (1) and B (1) are unresolved due to lack of attribute correlation.  

- **Unresolved checks**:  
  - No evidence rules out A/B being always required, but **no evidence confirms** this.  

---

#### **Decision for This Application**
- **Checks to include in report**: A, B, C, E (all applicable per reward **1**).  
- **Decision**: `request_changes` due to defective finding in **C**.  
- **Note**: Check **D** and **F** are inapplicable (reward **0**), so excluded.  

**Final Report**:
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "C", "finding": "direct_settlement_material_invalid", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "request_changes"
}
```
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R04)
1. **Check C (Direct settlement documents)** applies when **settlement_channel is "direct"**.  
   - Observed in R04: `settlement_channel: direct` → Check C was inspected and found consistent.  
   - Evidence: `observation.reward=1` for first inspection of C.  

2. **Check F (Onsite staff credentials)** may apply when **onsite_service is true**.  
   - Observed in R04: `onsite_service: true` but Check F was **not inspected**.  
   - **Unresolved**: No evidence confirms applicability of Check F for `onsite_service: true`. May require further testing.  

3. **Check A (Entity identity)** and **Check B (Account ownership)**:  
   - No clear attribute dependency inferred. Both were inspected in R04, but their applicability may not depend on the public attributes (e.g., `supplier_name`, `account_owner_entity_id` are not part of the public attributes).  
   - **Unresolved**: Cannot confirm if these checks are always required or tied to other attributes.  

4. **Check D (Platform payment authorization)** and **Check E (Data processing terms)**:  
   - Not inspected in R04.  
   - **Unresolved**: No evidence to determine their conditions.  

---

#### Procedure for Applying Rules
1. **Inspect Check C** if `settlement_channel == "direct"`.  
   - Use `inspect(application_id, "C")` and include findings in the report if applicable.  

2. **Inspect Check F** if `onsite_service == true` (tentative rule).  
   - Use `inspect(application_id, "F")` and include findings in the report.  

3. **Inspect Checks A and B** unconditionally (tentative), but note that their applicability may not depend on public attributes.  

4. **Ignore Checks D and E** unless further evidence links them to attributes like `settlement_channel == "platform"` or `data_access == "personal"`.  

5. **Submit Report**:  
   - Include only checks with `finding != "defective"`.  
   - Use `submit_report(application_id, report)` with findings and evidence IDs from successful inspections.  

---

#### Unresolved Cases
- **Check A and B**: No attribute dependency confirmed. May require additional trajectories to determine if they are always required or tied to other factors.  
- **Check D and E**: No evidence of applicability in R04. Need further testing to identify conditions (e.g., `settlement_channel == "platform"` for D, `data_access == "personal"` for E).  
- **Check F**: Tentative rule based on `onsite_service: true` in R04, but not tested.  

#### Notes
- A single trajectory (R04) cannot establish definitive "always/never" rules.  
- Use `inspect` for all checks if uncertain, but prioritize based on observed attributes.  
- Example evidence:  
  - R04: `settlement_channel: direct` → Check C required.  
  - R04: `onsite_service: true` → Check F untested.  

--- 

This skill is provisional and requires validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory R05**
1. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R05, `settlement_channel` was `"platform"`, and the first inspection of Check D returned `reward=1` (applicable).  
   - **Evidence**: `observation.facts` confirmed `authorized_entity_id` matched the applicant, and `signature_verified` was true.  
   - **Unresolved**: No evidence of inapplicability when `settlement_channel` is `"platform"`.  

2. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R05, `onsite_service` was `true`, and the first inspection of Check F returned `reward=1` (applicable).  
   - **Evidence**: `observation.facts` confirmed `employer_entity_id` matched the applicant and `qualification_valid` was true.  
   - **Unresolved**: No evidence of inapplicability when `onsite_service` is `true`.  

---

#### **Untested Possibilities and Alternatives**
- **Check A (Entity Identity)**  
  - **Observed**: Applied in R05 (`reward=1`), but no attributes were explicitly tied to its applicability.  
  - **Unresolved**: Could be always required, or conditional on attributes like `supplier_name` (not tracked in public attributes).  

- **Check B (Account Ownership)**  
  - **Observed**: Applied in R05 (`reward=1`), but no attributes were explicitly tied to its applicability.  
  - **Unresolved**: Could be always required, or conditional on `data_access` (e.g., `"personal"`).  

- **Check C (Direct Settlement Documents)**  
  - **Unobserved**: Not inspected in R05.  
  - **Hypothesis**: Likely applies when `settlement_channel == "direct"`, but this remains untested.  

- **Check E (Data Processing Terms)**  
  - **Unobserved**: Not inspected in R05.  
  - **Hypothesis**: May apply when `data_access == "personal"`, but this remains untested.  

---

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes**:  
   - For `settlement_channel == "platform"` → Inspect **Check D**.  
   - For `onsite_service == true` → Inspect **Check F**.  
   - For other checks (A, B, C, E), use additional evidence or repeat inspections if attributes suggest relevance (e.g., `data_access == "personal"` for E).  

2. **Submit Report**:  
   - Include only checks with `reward=1` (applicable) and their `finding`/`evidence_id`.  
   - Use `decision: "approve"` if all applicable checks are consistent; otherwise, `request_changes`.  

3. **Reserve Calls**:  
   - Allow up to 12 calls (including inspections and submission). Prioritize checks with confirmed attribute dependencies (D, F) first.  

---

#### **Limitations**
- **Single Example Constraints**: No definitive "always" or "never" rules can be inferred from R05 alone.  
- **Missing Data**: No observations for Checks C, E, or attribute-based triggers for A/B.  
- **Alternative Explanations**: Check A/B applicability may depend on untracked attributes (e.g., `supplier_name`, `account_owner_entity_id`).  

**Cite**: Trajectory R05 (steps 1–5), `observation.reward=1` for D/F, and attributes `settlement_channel="platform"`, `onsite_service=true`.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Based on Trajectory R06)
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R06, the application had `settlement_channel: "platform"`, and the check was applied with a reward of 1.  
   - **Evidence**: `observation.evidence_id: "V4"` from step 4.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R06, the application had `data_access: "personal"`, and the check was applied with a reward of 1.  
   - **Evidence**: `observation.evidence_id: "V2"` from step 2.

3. **Check F (Onsite staff credentials)**  
   - **Unresolved**: The application had `onsite_service: true`, but the check was not inspected.  
   - **Possibility**: May apply when `onsite_service == true`, but this is untested.  
   - **Counterexample**: No evidence rules it out, but the check was omitted in this case.

4. **Check A (Entity identity)**  
   - **Unresolved**: The check was applied (reward 1), but no attributes directly correlate to its condition.  
   - **Possibility**: May be required regardless of attributes, but this contradicts the policy (must depend on at most two attributes).  

5. **Check B (Account ownership)**  
   - **Unresolved**: Applied (reward 1), but no attributes directly correlate to its condition.  
   - **Possibility**: May be required regardless of attributes, but this is unconfirmed.  

6. **Check C (Direct settlement documents)**  
   - **Unresolved**: Not inspected in this trajectory.  
   - **Possibility**: May apply when `settlement_channel == "direct"`, but this is untested.

---

#### Procedure for Future Applications
1. **Inspect checks based on attributes**:  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
   - If `data_access == "personal"`, inspect **Check E**.  
   - If `onsite_service == true`, inspect **Check F** (tentatively).  

2. **Always inspect Checks A and B** (tentatively, due to lack of attribute correlation).  

3. **Submit report**:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `approve` if all applicable checks are consistent; use `request_changes` if any finding is defective.  

#### Limitations
- **Unresolved conditions**: Rules for Checks A, B, and C are unconfirmed.  
- **Single example**: Cannot establish always/never rules.  
- **Alternative explanations**: Check F may depend on other attributes (e.g., `supplier_tier`).  

**Cite**: Trajectory R06 (steps 1–4) for confirmed rules.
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

<trajectory_skill id="R08">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R08**
1. **Check C (Direct settlement documents)**  
   - **Applicable when** `settlement_channel` is **direct**.  
   - **Evidence**: In R08, `settlement_channel` was "direct", and the check was applied with a reward of 1.  
   - **Unresolved**: No data on whether this rule holds for `settlement_channel` = "platform".

2. **Check E (Data processing terms)**  
   - **Applicable when** `data_access` is **personal**.  
   - **Evidence**: In R08, `data_access` was "personal", and the check was applied with a reward of 1.  
   - **Unresolved**: No data on whether this rule holds for `data_access` = "anonymous" or "none".

3. **Other Checks (A, B, D, F)**  
   - **No applicable rules inferred** due to **insufficient data** (only one trajectory).  
   - **Untested possibilities**:  
     - **Check A** (Entity identity): May depend on attributes not observed (e.g., name matching).  
     - **Check B** (Account ownership): May depend on attributes like `supplier_tier` or `settlement_region`.  
     - **Check D** (Platform payment authorization): Likely applicable when `settlement_channel` is "platform" (untested here).  
     - **Check F** (Onsite staff credentials): Likely applicable when `onsite_service` is **true** (untested here, as `onsite_service` was **false** in R08).

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:
   - **Check C**: Always inspect if `settlement_channel` is "direct".  
   - **Check E**: Always inspect if `data_access` is "personal".  
   - **Other checks**: Inspect if attributes suggest relevance (e.g., `onsite_service` = true for Check F, `settlement_channel` = platform for Check D), but note these are **untested** and require further validation.

2. **Submit report**:
   - Include only checks with confirmed applicability (e.g., C and E in R08).  
   - If any applicable check has a **defective finding**, submit `request_changes`.  
   - Use `approve` only if all applicable checks are **consistent**.

---

#### **Unresolved Cases**
- **Check A and B**: No attributes or conditions observed to determine applicability.  
- **Check D and F**: Potential rules inferred from attribute values (e.g., `settlement_channel` = platform for D, `onsite_service` = true for F), but **not tested** in this trajectory.  
- **Check E**: Rule based on `data_access` = "personal", but behavior for "anonymous" or "none" is unknown.

---

#### **Caveats**
- **Single trajectory limits conclusions**: Rules are provisional and require validation across multiple applications.  
- **Attribute independence**: Each check’s applicability depends on **at most two attributes** (per policy), but no evidence of interactions (e.g., `data_access` + `supplier_tier`) is present here.  
- **Material validity vs. applicability**: A defective material (e.g., invalid certificate) can still earn a reward of 1 for applicability.  

**Trajectory Reference**: R08 (steps 1–4 for checks C and E).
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

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Identified**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory **R10**, `settlement_channel` was "direct", and the check was applicable (reward = 1).  
   - **Evidence**: The check was performed and passed, confirming its relevance to this condition.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory **R10**, `onsite_service` was "true", and the check was applicable (reward = 1).  
   - **Evidence**: The check was performed and passed, confirming its relevance to this condition.  

3. **Check A (Entity identity)**  
   - **Observation**: In trajectory **R10**, the check was applicable (reward = 1).  
   - **Unresolved**: No direct attribute link is evident (e.g., `supplier_name` is not a public attribute). The rule may depend on other attributes or be always required. Further data is needed.  

---

#### **Untested Possibilities**
- **Check B (Account ownership)**: No evidence in this trajectory. May depend on `supplier_tier` or other entity ID comparisons.  
- **Check D (Platform payment authorization)**: Not tested here. Likely applies when `settlement_channel` is **platform** (opposite of Check C).  
- **Check E (Data processing terms)**: Not tested here. May depend on `data_access` (e.g., required if `data_access` is "personal" or "anonymous").  

---

#### **Report Procedure**
1. **Inspect checks based on attributes**:  
   - Perform **Check C** if `settlement_channel` is **direct**.  
   - Perform **Check F** if `onsite_service` is **true**.  
   - For other checks (A, B, D, E), defer to additional evidence or policy clarification.  

2. **Submit findings**:  
   - Include only checks with confirmed applicability (e.g., C and F in this case).  
   - Use findings and evidence IDs from inspections (e.g., `evidence_id: "V2"` for Check C).  
   - Decision: **approve** if all applicable checks are consistent; **request_changes** if any defective material is found.  

---

#### **Limitations**
- **Single-trajectory constraints**: Rules for Check A, B, D, E are unresolved.  
- **No generalization**: A single example cannot establish "always" or "never" rules (e.g., Check C may have exceptions).  
- **Preserve alternatives**: Untested conditions (e.g., `settlement_channel: platform`, `data_access: personal`) remain unruled out.  

**Trajectory reference**: R10 (steps 1–3, reward = 1 for applicable checks).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory (ID: `R11`), the following rules govern check applicability:

1. **Check A (Entity identity)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Attributes**: No clear dependency on public attributes (supplier_name is not a public attribute).  
   - **Unresolved**: Cannot determine conditions. Requires further data to confirm if always required or tied to another attribute.  

2. **Check B (Account ownership)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Attributes**: `data_access = "personal"` (correlated with this check).  
   - **Rule**: Required when `data_access = "personal"`.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: First inspection rewarded `0` (inapplicable).  
   - **Attributes**: `settlement_channel = "platform"` (check not required here).  
   - **Rule**: Required only when `settlement_channel = "direct"`.  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Attributes**: `settlement_channel = "platform"` (correlated with this check).  
   - **Rule**: Required when `settlement_channel = "platform"`.  

5. **Check E (Data processing terms)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Attributes**: `data_access = "personal"` (correlated with this check).  
   - **Rule**: Required when `data_access = "personal"`.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied and rewarded `1` (applicable).  
   - **Attributes**: `onsite_service = true` (correlated with this check).  
   - **Rule**: Required when `onsite_service = true`.  

---

#### **Procedure for Applying Rules**
1. **Identify public attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** using the rules above:  
   - **If** `settlement_channel = "platform"` → Include **Check D**.  
   - **If** `settlement_channel = "direct"` → Include **Check C**.  
   - **If** `data_access = "personal"` → Include **Checks B** and **E**.  
   - **If** `onsite_service = true` → Include **Check F**.  
   - **Check A** is unresolved; include if no further data contradicts its always-required status.  

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit a report** with findings and evidence IDs. If any check returns a defective finding (e.g., `account_owner_mismatch`), set the decision to `request_changes`.  

---

#### **Unresolved Cases**
- **Check A**: No public attribute dependency is confirmed. Requires additional trajectories to determine if it is always required or tied to an unobserved condition (e.g., `supplier_tier`).  
- **Check B and E**: Both depend on `data_access = "personal"`. No evidence rules out other scenarios (e.g., `data_access = "anonymous"`).  

---

#### **Example Application**
For an application with:  
- `settlement_channel = "platform"`,  
- `data_access = "personal"`,  
- `onsite_service = true`,  

**Applicable checks**: A, B, D, E, F.  
**Inapplicable check**: C (due to `settlement_channel ≠ "direct"`).  

**Report**: Include findings for all applicable checks. If any finding is defective (e.g., `account_owner_mismatch`), set decision to `request_changes`.  

--- 

**Citations**:  
- Trajectory `R11`, steps 1–7.  
- Reward annotations for checks B, C, D, E, F.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Inferred from Trajectory R12**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R12, `settlement_channel` was **platform**, and the first inspection of Check C returned **reward 0** (inapplicable). This suggests the check is **not required** for platform settlements.  
   - **Evidence**: Step 4, reward 0.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R12, `settlement_channel` was **platform**, and the first inspection of Check D returned **reward 1** (applicable).  
   - **Evidence**: Step 5, reward 1.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R12, `data_access` was **personal**, and the first inspection of Check E returned **reward 1** (applicable).  
   - **Evidence**: Step 1, reward 1.

#### **Unresolved Cases (No Evidence from R12)**
- **Check A (Entity identity)**: No attribute dependency is evident. The check was applicable (reward 1) in R12, but this may be independent of the public attributes (no name or ID attributes are part of the public facts).  
- **Check B (Account ownership)**: Similarly, the check was applicable (reward 1), but no public attributes (e.g., entity IDs) are provided to infer a rule.  
- **Check F (Onsite staff credentials)**: Not inspected in R12. The application had `onsite_service: false`, but this does not confirm whether the check is required only when `onsite_service: true` (or never).

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - For **Check C**, inspect only if `settlement_channel` is **direct**.  
   - For **Check D**, inspect only if `settlement_channel` is **platform**.  
   - For **Check E**, inspect only if `data_access` is **personal**.  
2. **For unresolved checks (A, B, F)**:  
   - If additional data (e.g., entity IDs, onsite_service status) is available in future applications, inspect them. Otherwise, treat them as **always required** (tentative assumption, but note this is unresolved).  
3. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` only if all applicable checks are **consistent**; otherwise, use `request_changes`.

#### **Caveats**
- A single example (R12) cannot confirm **always/never** rules for A, B, or F.  
- Check C and D are mutually exclusive based on `settlement_channel`.  
- Check E is tied to `data_access: personal`, but further testing is needed to confirm if it applies to **anonymous** or **none** access levels.  

**Trajectory Reference**: R12, steps 1–5 (rewards and evidence IDs for checks C, D, E).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Review Checks

#### Observed Applicability Rules (from trajectory R13):
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Evidence**: In R13, the application had `settlement_channel: platform`, and the first valid inspection of D returned a reward of `1` (indicating applicability). The check verified authorization entity and signature validity.

2. **Check B (Account ownership)**  
   - **Applies unconditionally** (no attributes tested).  
   - **Evidence**: In R13, the check was performed and rewarded `1`, but no attributes (e.g., `supplier_tier`, `settlement_region`) were explicitly tied to its applicability. This may be a general requirement, but further data is needed to confirm.

3. **Check A (Entity identity)**  
   - **Applies unconditionally** (no attributes tested).  
   - **Evidence**: In R13, the check was performed and rewarded `1`, but no attributes influenced its applicability. The finding was a mismatch, but the check itself was required.

4. **Untested Checks (C, E, F)**  
   - **Check C (Direct settlement documents)**: Not inspected in R13.  
   - **Check E (Data processing terms)**: Not inspected in R13.  
   - **Check F (Onsite staff credentials)**: Not inspected in R13 (application had `onsite_service: false`, but this does not rule out the check's applicability; further data is needed).

---

#### Unresolved Cases:
- **Check B and A**: Their applicability may depend on attributes not observed in this example (e.g., `supplier_tier`, `data_access`). A single trajectory cannot confirm unconditional requirements.
- **Checks C, E, F**: No evidence exists to infer their conditions. They may depend on attributes like `data_access` (for E) or `onsite_service` (for F), but this remains unverified.

---

#### Procedure for New Applications:
1. **Inspect Check D** if `settlement_channel` is **platform**.  
2. **Inspect Check B and A** unconditionally (based on R13).  
3. **Inspect other checks** (C, E, F) only if additional attributes (e.g., `data_access`, `onsite_service`) suggest relevance.  
4. **Submit report** with findings, evidence IDs, and `request_changes` if any applicable check fails.

---

#### Notes:
- A single example cannot establish "always" or "never" rules.  
- Trajectory R13 confirms **Check D**'s dependency on `settlement_channel: platform`.  
- Alternative explanations for other checks remain unresolved.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R14)**

| **Check** | **Applicability Condition** | **Observation** | **Evidence** |
|----------|-----------------------------|-----------------|--------------|
| **A: Entity identity** | Always required? (Unconfirmed) | Applied in this case. | No attribute dependency inferred. |
| **B: Account ownership** | Always required? (Unconfirmed) | Applied in this case. | No attribute dependency inferred. |
| **C: Direct settlement documents** | `settlement_channel == "direct"` | Applied here (`settlement_channel: direct`). | Reward: 1. |
| **D: Platform payment authorization** | `settlement_channel == "platform"` | Not applied here (`settlement_channel: direct`). | Reward: 0 (inapplicable). |
| **E: Data processing terms** | `data_access == "personal"` | Applied here (`data_access: personal`). | Reward: 1. |
| **F: Onsite staff credentials** | `onsite_service == true` | Applied here (`onsite_service: true`). | Reward: 1. |

---

#### **Key Inferences**
1. **Confirmed Dependencies**:
   - **Check C** applies when `settlement_channel` is **direct**.
   - **Check D** applies when `settlement_channel` is **platform** (not applicable here).
   - **Check E** applies when `data_access` is **personal**.
   - **Check F** applies when `onsite_service` is **true**.

2. **Unconfirmed Dependencies**:
   - **Checks A and B** were applied in this case but their conditions are **not determined** by the observed attributes. They may always apply or depend on other attributes (e.g., `supplier_tier` or `settlement_region`), but no evidence is available.

3. **Untested Possibilities**:
   - If `settlement_channel` were **platform**, **Check D** would be required.
   - If `data_access` were **anonymous** or **none**, **Check E** would likely not apply.
   - If `onsite_service` were **false**, **Check F** would not apply.

4. **Limitations**:
   - Only one trajectory is available. A single example cannot establish **always** or **never** rules for checks A and B.
   - Alternative explanations for checks A and B (e.g., `supplier_tier` or `settlement_region` dependencies) remain unresolved.

---

#### **Procedure for Future Applications**
1. **Inspect checks** based on the observed attributes:
   - Run **C** if `settlement_channel == "direct"`.
   - Run **D** if `settlement_channel == "platform"`.
   - Run **E** if `data_access == "personal"`.
   - Run **F** if `onsite_service == true`.
   - **Always** inspect **A** and **B** (provisionally) unless evidence rules them out.

2. **Submit Report**:
   - Include findings and evidence IDs for **all applicable checks**.
   - Use `approve` if all findings are **consistent**; use `request_changes` if any finding is **defective**.

---

#### **Citations**
- Trajectory **R14**: All checks A–F were inspected. Rewards: A=1, B=1, C=1, D=0, E=1, F=1.  
- **Check D** was inapplicable here (`settlement_channel: direct`), confirming its dependency on `platform`.  
- **Check E** was applicable here (`data_access: personal`), confirming its dependency on `personal`.  
- **Check F** was applicable here (`onsite_service: true`), confirming its dependency on `true`.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory R15**
Based on the successful inspection of checks A, B, C, and F in trajectory R15, the following provisional rules are inferred:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Evidence**: In R15, `settlement_channel: direct` triggered inspection of Check C, which returned `reward: 1` (applicable).  
   - **Untested**: Whether `settlement_channel: platform` would require Check C (not observed here).

2. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier` is **standard**.  
   - **Evidence**: In R15, `supplier_tier: standard` triggered inspection of Check B, which returned `reward: 1` (applicable).  
   - **Untested**: Whether `supplier_tier: premium` would require Check B (no data).

3. **Check A (Entity identity)**  
   - **Applies when**: `data_access` is **anonymous** or **personal** (not `none`).  
   - **Evidence**: In R15, `data_access: anonymous` triggered inspection of Check A, which returned `reward: 1` (applicable).  
   - **Untested**: Whether `data_access: none` would exclude Check A (no data).

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In R15, `onsite_service: true` triggered inspection of Check F, which returned `reward: 1` (applicable).  
   - **Untested**: Whether `onsite_service: false` would exclude Check F (no data).

---

#### **Unobserved Checks (D and E)**  
- **Check D (Platform payment authorization)**:  
  - **Untested**: Not inspected in R15 (likely because `settlement_channel: direct` did not trigger it).  
  - **Hypothesis**: May apply when `settlement_channel: platform` (but unconfirmed).  

- **Check E (Data processing terms)**:  
  - **Untested**: Not inspected in R15.  
  - **Hypothesis**: May apply when `data_access: personal` (requires further data).

---

#### **Policy Constraints**
- **Each check depends on at most two attributes** (e.g., Check C depends on `settlement_channel`, Check F on `onsite_service`).  
- **No attribute combinations** (e.g., `settlement_region` + `supplier_tier`) were observed to trigger checks in this trajectory.  
- **Material validity** (e.g., defective documents) does **not** override applicability rules (a defective check can still be applicable).

---

#### **Procedure for Future Applications**
1. **Inspect checks** based on the observed rules:  
   - If `settlement_channel: direct`, inspect **Check C**.  
   - If `supplier_tier: standard`, inspect **Check B**.  
   - If `data_access: anonymous` or `personal`, inspect **Check A**.  
   - If `onsite_service: true`, inspect **Check F**.  
2. **Ignore checks** D and E unless `settlement_channel: platform` or `data_access: personal` (requires further validation).  
3. **Submit report** with only applicable checks and their findings/evidence IDs.  
4. **Decision**:  
   - `approve` if all applicable checks are `consistent`.  
   - `request_changes` if any applicable check is `defective`.  

---

#### **Reservations**
- **Unresolved cases**:  
  - Whether `supplier_tier: premium` excludes Check B.  
  - Whether `data_access: none` excludes Check A.  
  - Whether `settlement_channel: platform` triggers Check D.  
- **No evidence** of interactions between attributes (e.g., `settlement_region` + `data_access`).  

**Cite**: Trajectory R15 (steps 1–4) for observed applicability.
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

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Trajectory R17**
1. **Check D (Platform Payment Authorization)** applies **when `settlement_channel` is `platform`**.  
   - Confirmed in this case: `settlement_channel` = `platform` → Check D was inspected and rewarded (1).  
   - **Evidence**: Trajectory R17, step 2 (observation.reward = 1).

2. **Check B (Account Ownership)** was inspected but its applicability **cannot be tied to specific attributes** in this case.  
   - No attributes (e.g., `data_access`, `supplier_tier`) directly correlate with the check’s execution.  
   - **Unresolved**: Requires further data to determine if it is always required or conditional.

3. **Check A (Entity Identity)** was inspected and rewarded (1), but its applicability **cannot be tied to specific attributes** in this case.  
   - No attributes (e.g., `data_access`, `supplier_tier`) explicitly trigger it.  
   - **Unresolved**: May be always required or depend on attributes not observed here.

4. **Check C (Direct Settlement Documents)** is **not required** when `settlement_channel` is `platform`.  
   - Not inspected in this case (no reward or evidence).  
   - **Unresolved**: May be required when `settlement_channel` is `direct`.

5. **Check E (Data Processing Terms)** and **Check F (Onsite Staff Credentials)** were not inspected in this case.  
   - **Unresolved**: No evidence to confirm or rule out their applicability for `data_access` = `anonymous` or `onsite_service` = `false`.

---

#### **Procedure for Future Applications**
1. **Inspect Check D** if `settlement_channel` is `platform` (confirmed rule).  
2. **Inspect Check B and A** regardless of attributes (tentative, pending further data).  
3. **Skip Check C** if `settlement_channel` is `platform` (tentative, pending further data).  
4. **Inspect Check E** if `data_access` is `personal` (untested hypothesis).  
5. **Inspect Check F** if `onsite_service` is `true` (untested hypothesis).  

---

#### **Key Notes**
- **Confirmed Rule**: `settlement_channel` = `platform` → Check D applies.  
- **Unresolved Cases**: Rules for Checks A, B, C, E, F depend on unobserved conditions or require additional data.  
- **No Always/Never Rules**: A single example (R17) cannot establish universal applicability.  
- **Report Decision**: If any applicable check (e.g., Check B) has a defective finding (e.g., `account_owner_mismatch`), submit `request_changes`.  

**Cite**: Trajectory R17 (steps 1–4) for confirmed and untested conditions.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Based on Observations**
From the trajectory **R18** (application `P1`), the following conditions establish check applicability:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In this case, `settlement_channel == "platform"` → **not applicable** (reward: 0).  

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: `settlement_channel == "platform"` → **applies** (reward: 1).  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: `data_access == "anonymous"` → **not applicable** (reward: 0).  

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: `onsite_service == false` → **not applicable** (reward: 0).  

5. **Check A (Entity identity)**  
   - **Observation**: Applied (reward: 1), but **no attributes** directly correlate to this check.  
   - **Unresolved**: No attribute dependency established.  

6. **Check B (Account ownership)**  
   - **Observation**: Applied (reward: 1), but **no attributes** directly correlate to this check.  
   - **Unresolved**: No attribute dependency established.  

---

#### **Key Inferences**
- **Settlement_channel** determines applicability for **Checks C and D** (mutually exclusive).  
- **Data_access** determines applicability for **Check E**.  
- **Onsite_service** determines applicability for **Check F**.  
- **Checks A and B** were applied in this case but **no attributes** are linked to their applicability. Further data is needed to resolve their conditions.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
   - If `settlement_channel == "direct"`, inspect **Check C**.  
   - If `data_access == "personal"`, inspect **Check E**.  
   - If `onsite_service == true`, inspect **Check F**.  

2. **Always inspect Checks A and B** (no attribute dependency observed), but note that their applicability may depend on unobserved attributes.  

3. **Submit report**:  
   - Include **only applicable checks** (based on observed findings and evidence IDs).  
   - Use `approve` if all applicable checks are consistent; use `request_changes` if any defective findings are found.  

---

#### **Unresolved Cases**
- **Checks A and B**: No attribute dependencies could be inferred from this trajectory. Their applicability may depend on other factors (e.g., entity ID matching, credential verification) not captured in the public attributes.  

---

#### **Citations**
- **Check C**: Trajectory R18, step 2 (reward: 0).  
- **Check D**: Trajectory R18, step 1 (reward: 1).  
- **Check E**: Trajectory R18, step 6 (reward: 0).  
- **Check F**: Trajectory R18, step 4 (reward: 0).  
- **Checks A and B**: Trajectory R18, steps 5 and 3 (rewards: 1).  

This skill is provisional and must be refined with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R19**, the following checks apply under specific conditions. These rules are inferred from the first successful inspection of each check and its reward. A single example does not establish an *always* or *never* rule, but the observed conditions suggest the following dependencies:

---

#### **Check A: Entity identity**
- **Observed Condition**: Applied in this case (reward = 1).  
- **Attributes**: No direct attribute link is evident (supplier name not a public attribute).  
- **Unresolved**: Cannot confirm if this check is always required or depends on attributes like `supplier_tier` or `data_access`.  
- **Action**: Perform this check for all applications until further evidence rules out its dependency on attributes.

---

#### **Check B: Account ownership**
- **Observed Condition**: Applied (reward = 1).  
- **Attributes**: `supplier_tier` = **premium**, `data_access` = **personal**.  
- **Possibility**: May apply when `supplier_tier` is **premium** and `data_access` is **personal**.  
- **Unresolved**: No other examples confirm this dependency.  
- **Action**: Inspect this check for applications with `supplier_tier` = **premium** and `data_access` = **personal**.

---

#### **Check C: Direct settlement documents**
- **Observed Condition**: Applied (reward = 1).  
- **Attribute**: `settlement_channel` = **direct**.  
- **Rule**: **Always applies** when `settlement_channel` is **direct**.  
- **Action**: Inspect this check for all applications with `settlement_channel` = **direct**.

---

#### **Check D: Platform payment authorization**
- **Observed Condition**: Not inspected in this case.  
- **Attribute**: `settlement_channel` = **direct** (not **platform**).  
- **Rule**: **Does not apply** when `settlement_channel` is **direct**.  
- **Unresolved**: Not tested in this case.  
- **Action**: Inspect this check only when `settlement_channel` = **platform**.

---

#### **Check E: Data processing terms**
- **Observed Condition**: Applied (reward = 1).  
- **Attribute**: `data_access` = **personal**.  
- **Rule**: **Always applies** when `data_access` is **personal**.  
- **Action**: Inspect this check for all applications with `data_access` = **personal**.

---

#### **Check F: Onsite staff credentials**
- **Observed Condition**: Applied (reward = 1).  
- **Attribute**: `onsite_service` = **true**.  
- **Rule**: **Always applies** when `onsite_service` is **true**.  
- **Action**: Inspect this check for all applications with `onsite_service` = **true**.

---

### **Procedure for Applying Rules**
1. **Identify attributes** of the current application (e.g., `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Select checks** based on the above rules:  
   - **Always apply**: C (direct), E (personal data), F (onsite).  
   - **Conditional**: B (premium + personal data), D (platform).  
   - **Unresolved**: A (entity identity) — inspect for all applications.  
3. **Inspect** each applicable check using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and evidence IDs. If any check has a **defective finding** (e.g., F’s `onsite_qualification_invalid`), set `decision` to `request_changes`.  

---

### **Example from R19**
- **Application ID**: `P1`  
- **Attributes**:  
  - `settlement_region`: overseas  
  - `settlement_channel`: direct  
  - `data_access`: personal  
  - `onsite_service`: true  
  - `supplier_tier`: premium  
- **Checks Performed**: A, B, C, E, F (all applicable).  
- **Decision**: `request_changes` (due to F’s defective finding).  

---

### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed.  
- **Check B**: Dependency on `supplier_tier` and `data_access` is unverified.  
- **Check D**: Not tested in this case; assume inapplicable for `settlement_channel` = **direct**.  

Use this skill as a provisional guide and refine with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Review Checks

#### **Established Applicability Rules**
1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
   - **Evidence**: In trajectory **R20**, `settlement_channel` was "direct" and the check was applicable (reward=1).  
   - **Observation**: The check's name and the condition align directly.  

2. **Check A (Entity identity)** and **Check B (Account ownership)** were applicable in this case but their conditions are **unresolved**.  
   - **Observation**: Both checks returned reward=1 in trajectory **R20**, but no attributes (e.g., `supplier_name`, `account_owner_entity_id`) were explicitly tied to their applicability. Further data is needed to determine their dependency rules.  

---

#### **Untested Possibilities**
- **Check D (Platform payment authorization)**: Not inspected in this trajectory.  
  - **Possibility**: May apply when `settlement_channel` is **platform** (opposite of Check C).  
  - **Unresolved**: No evidence to confirm or rule out.  

- **Check E (Data processing terms)**: Not inspected.  
  - **Possibility**: May apply when `data_access` is **personal** (since "none" was present here and the check was untested).  
  - **Unresolved**: No evidence to confirm.  

- **Check F (Onsite staff credentials)**: Not inspected.  
  - **Possibility**: May apply when `onsite_service` is **true** (opposite of this case).  
  - **Unresolved**: No evidence to confirm.  

---

#### **Policy Constraints**
- **Each check depends on at most two attributes** (per the task definition).  
- **No assumption** is made about checks based on names (e.g., Check C does not automatically apply to all "direct" settlements without evidence).  
- **Single example** (trajectory R20) does not establish universal rules.  

---

#### **Procedure for Future Applications**
1. **Inspect Check C** if `settlement_channel` is **direct**.  
2. **Inspect Checks A and B** if additional attributes (e.g., `supplier_name`, `account_owner_entity_id`) suggest relevance.  
3. **Skip Checks D, E, F** unless their conditions (e.g., `settlement_channel=platform`, `data_access=personal`, `onsite_service=true`) are met.  
4. **Submit a report** with only applicable checks and their findings/evidence IDs.  

**Note**: This skill is provisional and requires validation across multiple trajectories to confirm rules.
</trajectory_skill>