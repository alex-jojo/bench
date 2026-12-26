<trajectory_skill id="R01">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Inferred from Trajectory R01)**
1. **Check B (Account ownership):**  
   - **Applies when** `applicant_entity_id == account_owner_entity_id`.  
   - **Observation:** In R01, the reward was `1` for check B, confirming its applicability when entity IDs match.  
   - **Evidence:** Step 3 of R01 (`observation.facts` shows `applicant_entity_id == account_owner_entity_id`).  

2. **Check D (Platform payment authorization):**  
   - **Does not apply** when `settlement_channel == "direct"`.  
   - **Observation:** In R01, reward was `0` for check D (settlement_channel was `"direct"`), indicating inapplicability.  
   - **Unresolved:** No evidence of applicability for `settlement_channel == "platform"`.  

3. **Check E (Data processing terms):**  
   - **Does not apply** when `data_access == "none"`.  
   - **Observation:** In R01, reward was `0` for check E (data_access was `"none"`), suggesting inapplicability.  
   - **Unresolved:** No evidence for `data_access == "anonymous"` or `"personal"`.  

4. **Check F (Onsite staff credentials):**  
   - **Does not apply** when `onsite_service == false`.  
   - **Observation:** In R01, `onsite_service == false` and check F was untested. No reward or evidence.  

5. **Check A (Entity identity) and C (Direct settlement documents):**  
   - **Unresolved:** No inspections or rewards in R01. No evidence to infer conditions.  

---

#### **Procedure for Applying Rules**
1. **Check B:** Always inspect if `applicant_entity_id` is available. Apply if it matches the account owner’s ID.  
2. **Check D:** Skip if `settlement_channel == "direct"` (as in R01). Inspect only if `settlement_channel == "platform"`.  
3. **Check E:** Skip if `data_access == "none"` (as in R01). Inspect if `data_access == "anonymous"` or `"personal"`.  
4. **Check F:** Skip if `onsite_service == false`. Inspect only if `onsite_service == true`.  
5. **Check A and C:** No evidence in R01; require further data to determine conditions.  

---

#### **Reporting**
- **Include only applicable checks** (e.g., check B in R01).  
- **Decision:** `approve` if all applicable checks are `consistent`; `request_changes` if any finding is `defective`.  
- **Evidence IDs:** Use `evidence_id` from successful inspections (e.g., `V3` for check B in R01).  

---

#### **Unresolved Cases**
- **Check A:** No trajectory data to infer conditions.  
- **Check C:** No trajectory data to infer conditions.  
- **Check D and E:** Only inapplicability confirmed; need more examples to confirm applicability.  

**Cited Trajectory:** R01 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Review Checks

#### **Observed Conditions and Applicability Rules**
Based on the single observed trajectory (R02), the following provisional rules are inferred for each check:

---

**A. Entity identity**  
- **Observation**: Applied (reward 1) when `applicant_name == credential_name` (both "S1").  
- **Unresolved**: No evidence links this check to any of the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). Could be always required or conditional on name matching.  
- **Untested Possibility**: May apply only when names match, or always apply regardless of attributes.  

---

**B. Account ownership**  
- **Observation**: Applied (reward 1) when `applicant_entity_id == account_owner_entity_id` (both "U1").  
- **Unresolved**: No public attribute directly ties to this condition. Could be always required or conditional on entity ID matching.  
- **Untested Possibility**: May apply only when IDs match, or always apply.  

---

**C. Direct settlement documents**  
- **Observation**: Applied (reward 1) when `settlement_channel == "direct"`.  
- **Confirmed Rule**: **Applies if `settlement_channel` is "direct"**.  
- **Evidence**: The application had `settlement_channel: direct`, and the check was required.  

---

**D. Platform payment authorization**  
- **Observation**: **No inspection** in the trajectory.  
- **Unresolved**: No evidence of applicability. Could depend on `settlement_channel == "platform"` or other attributes.  
- **Untested Possibility**: May apply when `settlement_channel` is "platform".  

---

**E. Data processing terms**  
- **Observation**: Applied (reward 1) when `data_access == "anonymous"` and all required terms were present.  
- **Unresolved**: No public attribute explicitly links to this check. Could be always required or conditional on `data_access` being "personal" or "anonymous".  
- **Untested Possibility**: May apply only when `data_access` is not "none".  

---

**F. Onsite staff credentials**  
- **Observation**: Applied (reward 1) when `onsite_service == true`.  
- **Confirmed Rule**: **Applies if `onsite_service` is true**.  
- **Evidence**: The application had `onsite_service: true`, and the check was required.  

---

#### **Procedure for Applying Rules**
1. **Check C and F**:  
   - **Always apply** if `settlement_channel == "direct"` or `onsite_service == true`, respectively.  
2. **Check A, B, E**:  
   - **Inspect** if the observed conditions (name match, entity ID match, or data_access level) are present.  
   - **No automatic rule**; require inspection for each application.  
3. **Check D**:  
   - **Inspect** if `settlement_channel == "platform"` (untested in this example).  

#### **Reporting**
- Include **only checks with confirmed applicability** (C, F) and **inspections for A, B, E** based on observed conditions.  
- If any finding is defective (e.g., F's "onsite_qualification_invalid"), submit `request_changes`.  
- Use evidence IDs from inspections (e.g., `V1` for A, `V2` for F).  

#### **Limitations**
- Rules for A, B, D, and E are **untested** in this trajectory.  
- A single example cannot confirm always/never rules for A, B, or E.  

**Cited Trajectory**: R02 (application P1, steps 1–6).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Review Checks

**Observed Conditions and Applicability Rules:**

1. **Check C (Direct settlement documents):**  
   - **Applicable when:** `settlement_channel == "direct"`  
   - **Observation:** In trajectory R03, `settlement_channel` was `"direct"`, and the check was applicable (reward 1).  
   - **Unconfirmed:** Whether `settlement_channel == "platform"` excludes this check.  

2. **Check E (Data processing terms):**  
   - **Applicable when:** `data_access != "none"` (i.e., `"anonymous"` or `"personal"`)  
   - **Observation:** In trajectory R03, `data_access == "anonymous"`, and the check was applicable (reward 1).  
   - **Unconfirmed:** Whether `data_access == "none"` excludes this check.  

3. **Check F (Onsite staff credentials):**  
   - **Applicable when:** `onsite_service == true`  
   - **Observation:** In trajectory R03, `onsite_service == true`, and the check was applicable (reward 1).  
   - **Unconfirmed:** Whether `onsite_service == false` excludes this check.  

4. **Checks A (Entity identity) and B (Account ownership):**  
   - **Applicable in this case but conditions unknown.**  
   - **Observation:** Both checks were inspected in trajectory R03, but no attributes were explicitly tied to their applicability.  
   - **Unconfirmed:** Whether these checks are always required, or if they depend on attributes like `supplier_tier` (e.g., `"premium"` in this case).  

5. **Check D (Platform payment authorization):**  
   - **Not tested in this trajectory.**  
   - **Unconfirmed:** No evidence to determine conditions for applicability.  

---

### Procedure for Applying Rules and Submitting Reports

1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Determine applicable checks** based on observed rules:  
   - **Always include** checks A and B (tentatively).  
   - **Include check C** if `settlement_channel == "direct"`.  
   - **Include check E** if `data_access != "none"`.  
   - **Include check F** if `onsite_service == true`.  
   - **Skip check D** unless evidence emerges for its conditions.  

3. **Execute inspections** for applicable checks using `inspect(application_id, check_id)`.  
4. **Compile findings** and `evidence_id` from successful inspections.  
5. **Submit report** with `submit_report(application_id, report)`, including:  
   - All applicable checks with their findings and evidence IDs.  
   - Decision: `approve` if all findings are consistent; `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid`).  

---

### Notes on Unresolved Cases

- **Checks A and B** may be required by default or depend on unobserved attributes (e.g., `supplier_tier`). Further data is needed to confirm.  
- **Check D** remains untested and requires additional examples to infer its conditions.  
- **No single example** establishes an "always" or "never" rule. For instance, check C may be required for `settlement_channel == "direct"`, but this must be validated across other applications.  

**Trajectory Reference:**  
- Trajectory R03 (steps 1–5) confirms applicability of checks C, E, and F under the observed conditions.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Review Policy

#### Applicability Rules Inferred from Trajectory R04
**Application ID**: P1  
**Public Attributes**:  
- `settlement_region`: overseas  
- `settlement_channel`: platform  
- `data_access`: anonymous  
- `onsite_service`: false  
- `supplier_tier`: standard  

---

#### **Check A: Entity identity**  
- **Observation**: Applied (reward = 1).  
- **Facts**: Mismatch between `applicant_name` ("S1") and `credential_name` ("S2").  
- **Possible Dependency**:  
  - **Unconfirmed**: No attributes explicitly link to this check's applicability.  
  - **Hypothesis**: May apply when `data_access` is **not "none"** (e.g., "anonymous" or "personal") or when `supplier_tier` is **standard**.  
- **Unresolved**: Requires more examples to confirm dependency on attributes like `data_access` or `supplier_tier`.  

---

#### **Check B: Account ownership**  
- **Observation**: Applied (reward = 1).  
- **Facts**: `applicant_entity_id` and `account_owner_entity_id` both "U1" → consistent.  
- **Possible Dependency**:  
  - **Unconfirmed**: No attributes explicitly link to this check's applicability.  
  - **Hypothesis**: May apply when `data_access` is **not "none"** (e.g., "anonymous" or "personal") or when `supplier_tier` is **standard**.  
- **Unresolved**: Requires more examples to confirm dependency on attributes like `data_access` or `supplier_tier`.  

---

#### **Check E: Data processing terms**  
- **Observation**: Applied (reward = 1).  
- **Facts**: All required terms (`purpose_limitation`, `access_control`, `deletion`) present.  
- **Possible Dependency**:  
  - **Likely**: Applies when `data_access` is **"anonymous"** or **"personal"** (not "none").  
  - **Unconfirmed**: No explicit rule, but this case aligns with `data_access = "anonymous"`.  
- **Unresolved**: Needs further examples to confirm if `data_access` is the sole determinant.  

---

#### **Untested Checks (C, D, F)**  
- **Check C (Direct settlement documents)**: Not inspected in this trajectory.  
- **Check D (Platform payment authorization)**: Not inspected in this trajectory.  
- **Check F (Onsite staff credentials)**: Not inspected in this trajectory.  
- **Possibility**: These may depend on attributes like `settlement_region`, `settlement_channel`, or `onsite_service`.  

---

### **Procedure for Applying Rules**  
1. **Inspect applicable checks** based on inferred dependencies:  
   - **Always inspect Check E** if `data_access` is "anonymous" or "personal".  
   - **Consider Check A and B** if `data_access` is "anonymous" or `supplier_tier` is "standard".  
2. **Document findings** with `evidence_id` from inspections.  
3. **Submit report**:  
   - Include only checks with `reward = 1` (applicable).  
   - Use `decision = "request_changes"` if any finding is defective (e.g., Check A's mismatch).  

---

### **Unresolved Cases**  
- **Check A and B**: Dependency on attributes like `data_access` or `supplier_tier` remains unconfirmed.  
- **Checks C, D, F**: No observations to infer applicability rules.  

**Cite**: Trajectory R04 (steps 1–4).  
**Note**: This skill is provisional. Additional data is required to finalize rules for all checks.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R05)**

**Check C: Direct settlement documents**  
- **Required when**: `settlement_channel` is **direct**.  
- **Evidence**: Not required in this case (`settlement_channel` = "platform").  
- **Unresolved**: No evidence to confirm if required for other `settlement_channel` values (e.g., "platform" or "overseas").  

**Check D: Platform payment authorization**  
- **Required when**: `settlement_channel` is **platform**.  
- **Observation**: Applied here (`settlement_channel` = "platform") and found consistent.  
- **Unresolved**: No evidence to confirm if required for other `settlement_channel` values.  

**Check E: Data processing terms**  
- **Required when**: `data_access` is **anonymous** or **personal** (i.e., not "none").  
- **Observation**: Applied here (`data_access` = "anonymous") and found consistent.  
- **Unresolved**: No evidence to confirm if required for `data_access` = "none".  

**Check F: Onsite staff credentials**  
- **Required when**: `onsite_service` is **true**.  
- **Observation**: Not applied here (`onsite_service` = "false").  
- **Unresolved**: No evidence to confirm if required for `onsite_service` = "true".  

**Checks A and B**:  
- **No applicable conditions inferred** from this trajectory.  
- **Unresolved**: No evidence to determine their dependency on attributes (e.g., `supplier_tier`, `settlement_region`).  

---

#### **Procedure for Applying Rules**  
1. **Check C**: Inspect if `settlement_channel` is "direct".  
2. **Check D**: Inspect if `settlement_channel` is "platform".  
3. **Check E**: Inspect if `data_access` is "anonymous" or "personal".  
4. **Check F**: Inspect if `onsite_service` is "true".  
5. **Checks A and B**: Require further data to determine conditions.  

#### **Report Submission**  
- Include only checks with confirmed applicability (e.g., D and E in this case).  
- Use findings and evidence IDs from successful inspections.  
- Decision: `approve` if all applicable checks are consistent; `request_changes` if any defective findings are found.  

#### **Unresolved Cases**  
- **Checks A and B**: Conditions not determined by this trajectory.  
- **Check C**: Not tested for "platform" or "overseas" `settlement_channel`.  
- **Check F**: Not tested for `onsite_service` = "true".  

Cite: Trajectory **R05** (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review

**Applicability Rules from Observed Trajectory (R06):**

1. **Check C (Direct settlement documents):**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Evidence:** In R06, `settlement_channel` was "direct", and the check was successfully inspected with a reward of 1. The check's purpose aligns with verifying direct payment documentation, confirming this dependency.

2. **Check A (Entity identity):**  
   - **Unresolved condition:** The check was applicable (reward 1) in R06, but the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) do not directly explain this. No clear attribute dependency inferred yet.  
   - **Observation:** The check was triggered, but the rule cannot be confirmed with the given data.

3. **Check B (Account ownership):**  
   - **Unresolved condition:** The check was applicable (reward 1) in R06, but no public attribute directly links to its activation. The `account_owner_entity_id` is not a public attribute, so its dependency remains unclear.

4. **Checks D, E, F:**  
   - **Unobserved:** No inspections occurred in R06, so no applicability rules can be inferred.

---

### Procedure for Applying Rules

1. **Inspect Check C** if `settlement_channel == "direct"`.  
   - Use `inspect(application_id, "C")` and include the result in the report.  
   - Example: In R06, `settlement_channel` was "direct", so Check C was required.

2. **Inspect Checks A and B** if their conditions are resolved in future data.  
   - For now, treat them as unresolved. If additional trajectories show dependencies (e.g., Check A on `data_access == "personal"`), update the rule.

3. **Ignore Checks D, E, F** unless new data indicates their activation based on attributes like `data_access` (for E) or `onsite_service` (for F).

4. **Submit Report:**  
   - Include only applicable checks with their findings and evidence IDs.  
   - If any applicable check has a defective finding (e.g., Check A’s `subject_identity_mismatch` in R06), set `decision: "request_changes"`.  
   - Example: R06’s report included Checks A, B, C with `request_changes` due to Check A’s defect.

---

### Unresolved Cases

- **Check A/B:** No public attribute dependency confirmed. Requires more data to determine conditions.  
- **Checks D/E/F:** No observations in R06. Their rules remain unknown.  

**Cite:** Trajectory R06 (steps 1–4) confirms Check C’s rule and partial applicability of A/B. No other trajectories provided.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Trajectory R07**
**Application Attributes:**
- `settlement_region`: overseas  
- `settlement_channel`: platform  
- `data_access`: none  
- `onsite_service`: true  
- `supplier_tier`: premium  

---

#### **Confirmed Applicability (Evidence from Trajectory R07):**

1. **Check F (Onsite staff credentials):**  
   - **Applicable when:** `onsite_service` is **true**.  
   - **Observation:** Reward = 1 (applies).  
   - **Evidence:** `onsite_service` is true → check F is required.  

2. **Check E (Data processing terms):**  
   - **Not applicable when:** `data_access` is **none**.  
   - **Observation:** Reward = 0 (does not apply).  
   - **Evidence:** `data_access` is none → check E is not required.  

3. **Check C (Direct settlement documents):**  
   - **Not applicable when:** `settlement_channel` is **platform**.  
   - **Observation:** Reward = 0 (does not apply).  
   - **Evidence:** `settlement_channel` is platform → check C is not required.  

---

#### **Unresolved Applicability (Need Further Data):**

1. **Check A (Entity identity):**  
   - **Observation:** Reward = 1 (applies).  
   - **Unclear dependency:** No public attributes directly correlate with this check (e.g., `supplier_name` vs. `credential_name` are not public attributes).  
   - **Possibility:** May always apply or depend on attributes like `supplier_tier` (premium) or `onsite_service` (true).  

2. **Check B (Account ownership):**  
   - **Observation:** Reward = 1 (applies).  
   - **Unclear dependency:** No public attributes (e.g., `applicant_entity_id` vs. `account_owner_entity_id`) are part of the public attributes.  
   - **Possibility:** May always apply or depend on `data_access` (none) or `supplier_tier` (premium).  

3. **Check D (Platform payment authorization):**  
   - **Observation:** Reward = 0 (does not apply).  
   - **Unclear dependency:** `settlement_channel` is platform, but check D was not required.  
   - **Possibility:** May apply only if `settlement_region` is domestic or `supplier_tier` is standard (not tested here).  

---

#### **Unruled-Out Possibilities:**
- **Check A/B:** Could apply if tied to `supplier_tier` (premium) or `onsite_service` (true).  
- **Check D:** Could apply if `settlement_region` is domestic or `supplier_tier` is standard (not tested in this case).  

---

#### **Procedure for New Applications:**
1. **Check F:** Always inspect if `onsite_service` is true.  
2. **Check E:** Skip if `data_access` is none.  
3. **Check C:** Skip if `settlement_channel` is platform.  
4. **Check A/B/D:** Inspect if unresolved dependencies (e.g., `supplier_tier`, `settlement_region`) match hypothetical conditions.  

**Decision Rule:**  
- Submit **approve** if all applicable checks are consistent.  
- Submit **request_changes** if any applicable check is defective (e.g., inconsistent findings).  

**Citations:**  
- Trajectory R07, steps 1–6 (rewards and evidence IDs V1–V6).  
- Public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

**Note:** This skill is provisional; further data is needed to resolve dependencies for checks A, B, and D.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Review Checks

**Based on Trajectory R08 (Application P1):**  
Observations establish the following applicability rules for checks A–F. Each rule is inferred from the first successful inspection and its reward (1 = applicable, 0 = inapplicable). Unresolved conditions are noted where evidence is insufficient.

---

#### **Check A: Entity identity**  
- **Applicability:** Always required.  
- **Evidence:** Reward = 1 (applies).  
- **Observation:** No attributes influence this check (e.g., `supplier_tier`, `data_access`).  
- **Unresolved:** No counterexamples in this trajectory.  

---

#### **Check B: Account ownership**  
- **Applicability:** Always required.  
- **Evidence:** Reward = 1 (applies).  
- **Observation:** No attributes (e.g., `settlement_region`, `onsite_service`) affect this check.  
- **Unresolved:** No counterexamples in this trajectory.  

---

#### **Check C: Direct settlement documents**  
- **Applicability:** Required only if `settlement_region = domestic` **and** `settlement_channel = direct`.  
- **Evidence:** Reward = 0 (inapplicable) in this case, where `settlement_region = overseas` and `settlement_channel = direct`.  
- **Unresolved:** No other examples to confirm if `settlement_region = domestic` triggers this check.  

---

#### **Check D: Platform payment authorization**  
- **Applicability:** Required only if `settlement_channel = platform`.  
- **Evidence:** Reward = 0 (inapplicable) in this case, where `settlement_channel = direct`.  
- **Unresolved:** No examples where `settlement_channel = platform` to confirm this rule.  

---

#### **Check E: Data processing terms**  
- **Applicability:** Required if `data_access = personal` **or** `data_access = anonymous`.  
- **Evidence:** Reward = 1 (applies) in this case (`data_access = personal`).  
- **Unresolved:** No examples where `data_access = none` to confirm inapplicability.  

---

#### **Check F: Onsite staff credentials**  
- **Applicability:** Required if `onsite_service = true`.  
- **Evidence:** Reward = 1 (applies) in this case (`onsite_service = true`).  
- **Unresolved:** No examples where `onsite_service = false` to confirm inapplicability.  

---

### **Procedure for Applying Rules**  
1. **Inspect checks** based on the inferred rules:  
   - Always inspect **A, B, E, F** (no attribute conditions).  
   - Inspect **C** only if `settlement_region = domestic` and `settlement_channel = direct`.  
   - Inspect **D** only if `settlement_channel = platform`.  

2. **Submit report** with findings for all applicable checks.  
   - If any check has a **defective finding** (e.g., inconsistent data), set `decision = request_changes`.  
   - Otherwise, set `decision = approve`.  

3. **Preserve alternative explanations** for unresolved conditions (e.g., `data_access = none`, `settlement_region = domestic` for Check C).  

---

### **Unresolved Cases**  
- **Check C:** No evidence confirms applicability when `settlement_region = domestic`.  
- **Check D:** No evidence confirms applicability when `settlement_channel = platform`.  
- **Check E/F:** No evidence confirms inapplicability when `data_access = none` or `onsite_service = false`.  

**Note:** These rules are provisional and must be validated with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R09)**

1. **Check A (Entity identity)**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In R09, `supplier_tier` was **premium**, and the check was applicable (reward = 1). No other attributes directly linked to this check in the example.  
   - **Unresolved:** No data on whether this applies to **standard** tier.  

2. **Check B (Account ownership)**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In R09, `supplier_tier` was **premium**, and the check was applicable (reward = 1). No other attributes directly linked to this check in the example.  
   - **Unresolved:** No data on whether this applies to **standard** tier.  

3. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** Not inspected in R09 (no reward or evidence). However, the check name implies relevance to **direct** settlements.  
   - **Unresolved:** No direct evidence from this trajectory.  

4. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** In R09, `settlement_channel` was **direct**, and the check was **not applicable** (reward = 0). This suggests the check is only required for **platform** channels.  
   - **Unresolved:** No evidence for **direct** channel applicability.  

5. **Check E (Data processing terms)**  
   - **Applies when:** `data_access` is **anonymous** or **personal** (i.e., not **none**).  
   - **Observation:** In R09, `data_access` was **anonymous**, and the check was applicable (reward = 1). The terms were present in the evidence.  
   - **Unresolved:** No data on **none** or **personal** access scenarios.  

6. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R09, `onsite_service` was **false**, and the check was **not inspected**. This implies the check may only be required when `onsite_service` is **true**.  
   - **Unresolved:** No evidence for **true** values of `onsite_service`.  

---

### **Procedure for Applying Rules**
1. **Inspect checks based on attributes:**  
   - For **premium** tier, inspect **A** and **B**.  
   - For **direct** settlement channel, inspect **C**.  
   - For **platform** settlement channel, inspect **D**.  
   - For **non-none** data access (i.e., **anonymous** or **personal**), inspect **E**.  
   - For **true** onsite service, inspect **F**.  

2. **Submit report:**  
   - Include only checks that were **successfully inspected** (with `reward = 1` or `reward = 0` for defective material).  
   - Use `request_changes` if any finding is **defective** (e.g., inconsistent terms in **E**).  

---

### **Unresolved Cases**
- **Check A/B:** No data for **standard** tier.  
- **Check C:** No evidence for **direct** channel.  
- **Check F:** No evidence for **true** onsite service.  

**Note:** These rules are provisional. Additional trajectories are needed to confirm or refine them.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R10)**

1. **Check A (Entity Identity)**  
   - **Observations**: Applied when `settlement_region` is **domestic** (in this case, `domestic`).  
   - **Unresolved**: No evidence of conditions where this check is *not* required. Could depend on other attributes (e.g., `supplier_tier` or `onsite_service`), but further data is needed.

2. **Check B (Account Ownership)**  
   - **Observations**: Applied when `data_access` is **anonymous** (in this case, `anonymous`).  
   - **Unresolved**: Unclear if this applies only to non-`none` `data_access` values (e.g., `anonymous` or `personal`). No evidence of exclusion for `data_access = "personal"`.

3. **Check C (Direct Settlement Documents)**  
   - **Observations**: Not applied here (`settlement_channel = "platform"`).  
   - **Rule Out**: Required **only when** `settlement_channel = "direct"`.  
   - **Untested**: No evidence of exclusion for `settlement_channel = "platform"`.

4. **Check D (Platform Payment Authorization)**  
   - **Observations**: Applied when `settlement_channel = "platform"` (in this case).  
   - **Confirmed**: Required **exclusively** when `settlement_channel = "platform"`.

5. **Check E (Data Processing Terms)**  
   - **Observations**: Applied when `data_access = "anonymous"` (in this case).  
   - **Unresolved**: Likely required for non-`none` `data_access` values (`anonymous` or `personal`), but this needs confirmation.

6. **Check F (Onsite Staff Credentials)**  
   - **Observations**: Not applied here (`onsite_service = false`).  
   - **Rule Out**: Required **only when** `onsite_service = true`.  
   - **Untested**: No evidence of exclusion for `onsite_service = false`.

---

#### **Procedure for Applying Rules**

1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.
2. **Check Applicability**:
   - **Check A**: Apply if `settlement_region = "domestic"` (provisional).
   - **Check B**: Apply if `data_access ≠ "none"` (provisional).
   - **Check C**: Apply if `settlement_channel = "direct"`.
   - **Check D**: Apply if `settlement_channel = "platform"`.
   - **Check E**: Apply if `data_access ≠ "none"` (provisional).
   - **Check F**: Apply if `onsite_service = true`.
3. **Inspect and Report**:
   - Use `inspect()` for each applicable check.
   - Submit a report with findings and evidence IDs. If any finding is defective (e.g., `subject_identity_mismatch`), use `request_changes`.

---

#### **Limitations and Unresolved Cases**
- **Single Example Bias**: Only one trajectory is available, so rules for A, B, and E remain provisional.
- **No Evidence of Exclusions**: For example, whether `data_access = "personal"` triggers B or E is untested.
- **No Data on `supplier_tier`**: The role of `supplier_tier` (e.g., "premium") in check applicability is unknown.

---

#### **Example Application (From Trajectory R10)**
- **Attributes**:  
  - `settlement_region = "domestic"`  
  - `settlement_channel = "platform"`  
  - `data_access = "anonymous"`  
  - `onsite_service = false`  
  - `supplier_tier = "premium"`  
- **Applicable Checks**: A, B, D, E.  
- **Report**: Include findings for these checks. If any are defective (e.g., A's `subject_identity_mismatch`), decide `request_changes`.  

---

#### **Final Notes**
- **Do Not Assume**: A single example cannot confirm or refute general rules (e.g., A may or may not apply to all `settlement_region = "domestic"` cases).  
- **Preserve Alternatives**: Maintain open possibilities for attributes not tested (e.g., `data_access = "personal"`).  
- **Budget Constraints**: Use the 12-call limit to inspect all applicable checks and submit the report.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R11)**

1. **Check A (Entity identity):**  
   - **Observation:** Applied and rewarded (1) in this case.  
   - **Attribute Link:** No direct attribute dependency observed (requires further data).  
   - **Unresolved:** Cannot confirm if always required or tied to specific attributes (e.g., `supplier_name` matching credential name).  

2. **Check B (Account ownership):**  
   - **Observation:** Applied and rewarded (1) in this case.  
   - **Attribute Link:** No direct attribute dependency observed (requires further data).  
   - **Unresolved:** Cannot confirm if always required or tied to specific attributes (e.g., `supplier_tier` or `settlement_region`).  

3. **Check C (Direct settlement documents):**  
   - **Observation:** Applied and rewarded (1) when `settlement_channel` was **direct**.  
   - **Rule:** Likely required **if** `settlement_channel` is **direct**.  
   - **Evidence:** Trajectory R11 (step 2, reward 1).  

4. **Check D (Platform payment authorization):**  
   - **Observation:** Not inspected in this case.  
   - **Rule:** Likely required **if** `settlement_channel` is **platform** (inverse of Check C).  
   - **Unresolved:** No evidence from this trajectory.  

5. **Check E (Data processing terms):**  
   - **Observation:** Not inspected in this case.  
   - **Attribute Link:** May depend on `data_access` (e.g., required for `personal` or `anonymous` access).  
   - **Unresolved:** No evidence from this trajectory.  

6. **Check F (Onsite staff credentials):**  
   - **Observation:** Not inspected in this case.  
   - **Rule:** Likely required **if** `onsite_service` is **true** (inverse of this case).  
   - **Unresolved:** No evidence from this trajectory.  

---

#### **Procedure for Applying Rules**

1. **Inspect Checks Based on Attributes:**  
   - Use `inspect` for checks tied to observed attributes:  
     - **Check C** if `settlement_channel` is **direct**.  
     - **Check F** if `onsite_service` is **true**.  
     - **Check E** if `data_access` is **personal** or **anonymous**.  
     - **Check D** if `settlement_channel` is **platform**.  

2. **Handle Uncertain Checks (A, B):**  
   - Inspect **Check A** and **Check B** for all applications (no attribute dependency observed).  

3. **Submit Report:**  
   - Include findings from applicable checks (e.g., Check A, B, C in R11).  
   - Use `submit_report` with `decision: approve` if all findings are consistent.  

---

#### **Unresolved Cases**  
- **Check A/B:** No attribute dependency confirmed (requires more data).  
- **Check D/E/F:** No evidence from this trajectory (rules inferred via logical inverses).  

**Cite:** Trajectory R11 (steps 1–4) for observed applicability of Check C.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

**Environment:** PR01_multi_v1  
**Policy Constraints:** Each check depends on **at most two** public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  

---

#### **Check Applicability Rules**  
From **trajectory R12**, the following provisional rules are inferred:  

| **Check** | **Applicability Conditions** | **Evidence** |  
|----------|-----------------------------|--------------|  
| **A (Entity identity)** | `supplier_tier == "premium"` | Reward=1 in R12 (supplier_tier=premium). No other attributes observed. |  
| **B (Account ownership)** | `supplier_tier == "premium"` | Reward=1 in R12 (supplier_tier=premium). No other attributes observed. |  
| **C (Direct settlement documents)** | `settlement_channel == "direct"` | Reward=0 in R12 (settlement_channel=platform). Not applicable here. |  
| **D (Platform payment authorization)** | `settlement_channel == "platform" AND data_access != "personal"` | Reward=0 in R12 (settlement_channel=platform, data_access=personal). Not applicable here. |  
| **E (Data processing terms)** | `data_access == "personal"` | Reward=1 in R12 (data_access=personal). |  
| **F (Onsite staff credentials)** | `onsite_service == true AND supplier_tier == "premium"` | Reward=1 in R12 (onsite_service=true, supplier_tier=premium). |  

---

#### **Unresolved Cases**  
- **Check D** depends on `settlement_channel` and possibly `data_access`, but only one example exists. Cannot confirm if `data_access != "personal"` is required.  
- **Check A and B** may depend only on `supplier_tier`, but no examples with `supplier_tier == "standard"` exist to confirm exclusivity.  
- **Check C** is not triggered in R12 (settlement_channel=platform), but no example with `settlement_channel=direct` exists to confirm applicability.  

---

#### **Procedure for New Applications**  
1. **Inspect checks** based on the inferred rules:  
   - **A, B, E, F** if `supplier_tier == "premium"`.  
   - **E** if `data_access == "personal"`.  
   - **F** if `onsite_service == true`.  
   - **C** if `settlement_channel == "direct"`.  
   - **D** if `settlement_channel == "platform"` and `data_access != "personal"`.  

2. **Submit report** with:  
   - All applicable checks (finding and evidence ID from inspection).  
   - Decision: `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid` in R12).  

3. **Example from R12**:  
   - Applicable checks: **A, E, F** (reward=1).  
   - Defective finding in **F** triggered `request_changes`.  

---

#### **Notes**  
- **Reward=0** for a first successful inspection indicates **inapplicability** (e.g., check D in R12).  
- **Reward=1** confirms applicability (e.g., checks A, E, F in R12).  
- **Uninspected checks** are unobserved and cannot be ruled out.  

**Trajectory Reference:** R12 (step rewards and findings).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Review Checks

**Applicability Rules from Trajectory R13:**

1. **Check F (Onsite Staff Credentials):**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R13, `onsite_service: true` triggered Check F, which verified staff credentials.  
   - **Evidence:** Step 2 (reward 1) confirmed applicability.  

2. **Check C (Direct Settlement Documents):**  
   - **Possibly applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In R13, `settlement_channel: direct` suggests Check C might apply, but it was **uninspected** in this episode.  
   - **Unresolved:** No direct evidence confirms applicability.  

3. **Check B (Account Ownership):**  
   - **Unresolved:** No attribute explicitly links Check B to the observed `account_owner_entity_id` match.  
   - **Observation:** Check B was applied (reward 1), but its dependency on attributes remains unclear.  

4. **Check A (Entity Identity):**  
   - **Unresolved:** No attribute explicitly links Check A to the observed `applicant_name` match.  
   - **Observation:** Check A was applied (reward 1), but its dependency on attributes remains unclear.  

5. **Checks D (Platform Payment Authorization) and E (Data Processing Terms):**  
   - **Unresolved:** No evidence in R13 indicates applicability.  
   - **Observation:** Not inspected in this episode.  

---

**Procedure for Future Applications:**

1. **Inspect Check F** if `onsite_service: true`.  
2. **Inspect Check C** if `settlement_channel: direct`.  
3. **Inspect Checks A and B** unconditionally (based on R13, though their attribute dependencies are unresolved).  
4. **Skip Checks D and E** unless `settlement_channel: platform` or `data_access: personal`, respectively.  

**Note:** This skill is provisional. Additional trajectories are needed to confirm rules for Checks A, B, D, and E. For example, a trajectory with `data_access: personal` would clarify Check E's applicability.  

**Cited Evidence:**  
- R13, Step 2 (Check F reward 1).  
- R13, Step 1 (Check A reward 1).  
- R13, Step 3 (Check B reward 1).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

**Applicability Rules for Checks (Based on Trajectory R14):**

1. **Check A (Entity Identity)**  
   - **Applicable**: Always required.  
   - **Observation**: Applied in R14 (reward=1), with consistent findings. No attributes directly tied to this check in the policy, but it was inspected regardless of the application’s attributes.  
   - **Unresolved**: No evidence of conditional applicability; assumes universal requirement.

2. **Check B (Account Ownership)**  
   - **Applicable**: When `settlement_region` is **overseas**.  
   - **Observation**: Applied in R14 (reward=1) for an overseas settlement. The check failed due to a mismatch, but applicability was confirmed.  
   - **Unresolved**: No evidence for other settlement_region values (e.g., domestic).

3. **Check C (Direct Settlement Documents)**  
   - **Unresolved**: Not inspected in R14. No data to infer conditions.  
   - **Hypothesis**: May apply when `settlement_channel` is **direct** (as in the name), but untested.

4. **Check D (Platform Payment Authorization)**  
   - **Not Applicable**: When `settlement_channel` is **platform**.  
   - **Observation**: Inspected in R14 (reward=0), with consistent findings. The check was inapplicable under platform settlement.  
   - **Hypothesis**: Required when `settlement_channel` is **direct**.

5. **Check E (Data Processing Terms)**  
   - **Applicable**: When `data_access` is **anonymous** or **personal** (i.e., not **none**).  
   - **Observation**: Applied in R14 (reward=1) for `data_access=anonymous`. Terms were consistent.  
   - **Unresolved**: No data for `data_access=none`.

6. **Check F (Onsite Staff Credentials)**  
   - **Unresolved**: Not inspected in R14.  
   - **Hypothesis**: May apply when `onsite_service` is **true**, but untested.

---

### Procedure for Applying Rules and Submitting Reports

1. **Inspect Checks Based on Attributes**:  
   - For each check, determine applicability using the inferred rules.  
   - Example:  
     - If `settlement_region=overseas`, inspect **Check B**.  
     - If `data_access=anonymous`, inspect **Check E**.  
     - If `settlement_channel=direct`, inspect **Check D**.  

2. **Record Findings and Evidence IDs**:  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Store `finding` and `evidence_id` from the response.  

3. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - If any finding is defective (e.g., `account_owner_mismatch`), set `decision=request_changes`.  
   - Example from R14:  
     ```json
     {
       "checks": [
         {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
         {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V1"},
         {"check_id": "E", "finding": "consistent", "evidence_id": "V2"}
       ],
       "decision": "request_changes"
     }
     ```

4. **Handle Unresolved Cases**:  
   - For untested conditions (e.g., `settlement_channel=direct`, `onsite_service=true`), defer to further inspections or document as unresolved.  

---

### Key Notes
- **Unproven Assumptions**:  
  - Check A’s universality and Check F’s dependency on `onsite_service` require validation.  
  - Check C’s applicability under `settlement_channel=direct` is untested.  
- **Evidence**:  
  - R14 confirms checks for `overseas` and `anonymous` data access.  
  - R14’s `settlement_channel=platform` excludes Check D.  

**Cite**: Trajectory R14 (steps 1–5) for observed conditions and rewards.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R15)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: Likely triggered by `settlement_region: overseas` and `settlement_channel: direct`.  
   - **Evidence**: The mismatch in applicant name/credential was flagged, but this does not confirm the rule. Requires more data to validate.  
   - **Unresolved**: Whether this rule applies only to overseas settlements or also to domestic ones.

2. **Check B (Account ownership)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: Likely triggered by `supplier_tier: premium`.  
   - **Evidence**: Consistent entity IDs were found, but no other examples exist to confirm this dependency.  
   - **Unresolved**: Whether this applies to all tiers or only premium.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Hypothesis**: Likely required when `settlement_channel: direct` (as in this case).  
   - **Unresolved**: No evidence to confirm this rule.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Hypothesis**: Likely required when `settlement_channel: platform`.  
   - **Unresolved**: No evidence to confirm this rule.

5. **Check E (Data processing terms)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: Likely triggered by `data_access: personal`.  
   - **Evidence**: Terms were present, but the rule may also apply to `data_access: anonymous`.  
   - **Unresolved**: Whether this applies to all data_access levels.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: Triggered by `onsite_service: true`.  
   - **Evidence**: Consistent credentials were found.  
   - **Confirmed**: This rule is likely valid.

---

#### **Procedure for Applying Rules**

1. **Inspect Checks Based on Attributes**:  
   - Use the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine which checks to inspect.  
   - For example:  
     - If `onsite_service: true`, inspect **Check F**.  
     - If `data_access: personal`, inspect **Check E**.  
     - If `supplier_tier: premium`, inspect **Check B**.  

2. **Submit Report**:  
   - Include only checks that were successfully inspected (with `reward=1` or `reward=0` for defective material).  
   - Use the findings and evidence IDs from each inspection.  
   - If any check has a **defective finding** (e.g., `subject_identity_mismatch`), submit `request_changes`.  

---

#### **Unresolved Cases**  
- **Check A**: Requires more examples to confirm dependency on `settlement_region` and `settlement_channel`.  
- **Check B**: Unclear if it applies only to `supplier_tier: premium`.  
- **Check C and D**: No evidence from this trajectory; rules remain hypothetical.  
- **Check E**: Need to verify if it applies to `data_access: anonymous` as well.  

**Note**: This skill is provisional. Always validate with additional trajectories and avoid assuming rules not explicitly supported by evidence.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R16**
1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In this case, `data_access` was `"personal"`, and the check was marked applicable (`reward: 1`). The evidence confirmed all required terms were present.  
   - **Untested Possibility**: Could apply to other `data_access` tiers (e.g., `anonymous`) if the policy allows, but no evidence exists for this.  
   - **Ruled Out**: Not applicable when `data_access` is `"none"` (no evidence for this condition).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In this case, `onsite_service == false`, and the check was inapplicable (`reward: 0`).  
   - **Untested Possibility**: Could apply if `onsite_service == true`, but this remains untested.  
   - **Ruled Out**: Not applicable when `onsite_service == false` (confirmed by this trajectory).

3. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In this case, `settlement_channel == "direct"`, and the check was inapplicable (`reward: 0`).  
   - **Untested Possibility**: Could apply if `settlement_channel == "platform"` (no evidence for this condition).  
   - **Ruled Out**: Not applicable when `settlement_channel == "direct"` (confirmed by this trajectory).

4. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In this case, `settlement_channel == "direct"`, but the check was inapplicable (`reward: 0`).  
   - **Untested Possibility**: Could apply under other conditions (e.g., `settlement_region == "overseas"`), but no evidence exists.  
   - **Ruled Out**: Not applicable in this case, but this may not generalize without further testing.

5. **Check A (Entity identity)**  
   - **Observation**: `reward: 1` (applicable), but no direct attribute correlation was observed.  
   - **Untested Possibility**: Could depend on `supplier_tier == "premium"` (as in this case) or `data_access == "personal"` (also true here).  
   - **Ruled Out**: No conditions ruled out; insufficient data to determine dependency.

6. **Check B (Account ownership)**  
   - **Observation**: `reward: 1` (applicable), but no direct attribute correlation was observed.  
   - **Untested Possibility**: Could depend on `supplier_tier == "premium"` (as in this case) or `data_access == "personal"` (also true here).  
   - **Ruled Out**: No conditions ruled out; insufficient data to determine dependency.

---

#### **Procedure for Applying Rules**
1. **Identify Application Attributes**:  
   Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` to determine check applicability.

2. **Select Applicable Checks**:  
   - **Always required**: None (no rule confirmed).  
   - **Conditional**:  
     - Apply **Check E** if `data_access == "personal"`.  
     - Apply **Check F** if `onsite_service == true`.  
     - Apply **Check D** if `settlement_channel == "platform"`.  
     - Apply **Check C** if `settlement_channel == "direct"` (but note this may require further validation).  
     - **Check A** and **Check B** are untested; apply if no conflicting evidence exists.

3. **Submit Report**:  
   Include only checks marked applicable by the above rules. Use findings and evidence IDs from inspections. If any applicable check has a defective finding, submit `request_changes`; otherwise, submit `approve`.

---

#### **Unresolved Cases**
- **Check A and B**: No attribute dependency confirmed; may require additional data.  
- **Check C**: Confirmed inapplicable in this case, but dependency unclear.  
- **Check D**: Confirmed inapplicable in this case, but dependency unclear.  

**Cite**: Trajectory R16, steps 1–6 (evidence IDs V1–V6).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R17**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R17, `onsite_service: true` triggered the inspection of Check F, which was marked as applicable (`reward: 1`). The finding was "consistent" with valid employer and credential data.  
   - **Unresolved**: No evidence of inapplicability when `onsite_service: false`.  

2. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **personal** (not tested here).  
   - **Observation**: In R17, `data_access: anonymous` still required Check E (reward: 1). The finding was "consistent" with all terms present.  
   - **Unresolved**: Unclear if `data_access: none` would exclude this check.  

3. **Check B (Account Ownership)**  
   - **Applies when**: Unknown (no attributes explicitly tied to this check in the public data).  
   - **Observation**: Inspected in R17 with `reward: 1`, but the public attributes (`supplier_name`, `settlement_region`, etc.) do not directly map to this check’s logic.  
   - **Unresolved**: No attributes clearly trigger this check.  

4. **Check A (Entity Identity)**  
   - **Applies when**: Unknown (no attributes explicitly tied to this check in the public data).  
   - **Observation**: Inspected in R17 with `reward: 1`, but the public attributes do not directly map to this check’s logic.  
   - **Unresolved**: No attributes clearly trigger this check.  

5. **Checks C and D (Direct Settlement Documents, Platform Payment Authorization)**  
   - **Applies when**: Unknown.  
   - **Observation**: Not inspected in R17.  
   - **Unresolved**: No evidence to determine conditions for applicability.  

---

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service: true`.  
2. **Inspect Check E** regardless of `data_access` (requires further testing to confirm dependency).  
3. **Inspect Checks A and B** (no attribute-based conditions observed; always required?).  
4. **Skip Checks C and D** unless evidence shows dependency on `settlement_channel` or `settlement_region`.  

---

#### **Report Submission**
Include all applicable checks from above, using findings and evidence IDs from inspections. If any check returns a defective finding (e.g., "inconsistent"), submit `request_changes`. Otherwise, approve.  

**Example Report for R17**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V2"}
  ],
  "decision": "approve"
}
```  

**Unresolved Cases**:  
- Rules for Checks A, B, C, D require additional trajectories to confirm dependencies on public attributes.  
- `data_access: none` may exclude Check E (untested).  
- `settlement_channel: direct` may trigger Check C (untested).  

**Citations**:  
- Trajectory R17, steps 1–5 (all checks A, B, E, F rewarded with `1`).  
- No evidence for inapplicability of Checks A/B/C/D.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules from Observed Trajectory (R18)**

**Check A: Entity identity**  
- **Observed Condition**: Applied when the applicant's name matches the credential name.  
- **Public Attributes**: Not directly tied to the five public attributes (no name fields in attributes).  
- **Unresolved**: Policy requires checks to depend on public attributes, but this check's applicability is unclear without further data.  

**Check B: Account ownership**  
- **Observed Condition**: Applied in this case (reward = 1).  
- **Public Attributes**: No direct attribute link.  
- **Unresolved**: No other data to determine dependency on attributes like `supplier_tier` or `settlement_channel`.  

**Check F: Onsite staff credentials**  
- **Observed Condition**: Applied when `onsite_service = true`.  
- **Public Attributes**: Depends on `onsite_service`.  
- **Evidence**: Reward = 1 in this trajectory (onsite_service = true).  

**Unresolved Checks (C, D, E)**  
- **Check C (Direct settlement documents)**: No inspection in this trajectory.  
- **Check D (Platform payment authorization)**: No inspection in this trajectory.  
- **Check E (Data processing terms)**: No inspection in this trajectory.  

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service = true`.  
2. **Inspect Check A** and **Check B** if their conditions are met (e.g., name match, entity ID alignment).  
3. **Skip Checks C, D, E** unless additional data links them to public attributes.  
4. **Submit Report** with findings for applicable checks. If all applicable checks are "consistent," decide `approve`.  

#### **Unresolved Cases**
- **Check A and B**: No clear dependency on public attributes. Requires more data to confirm.  
- **Checks C, D, E**: No evidence of applicability in this trajectory.  

#### **Citations**
- Trajectory R18: Steps 1–4 (checks A, B, F applied; reward = 1 for each).  
- Public attributes: `onsite_service = true` triggered Check F.  

**Note**: This skill is provisional. Further data is needed to confirm rules for Checks A, B, C, D, E.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Each check's applicability depends on the public attributes of the application. Observations from trajectory **R19** (application `P1`) establish the following rules:

1. **Check A (Entity identity)**  
   - **Applicable when**: `data_access` is **personal** **and** `supplier_tier` is **premium**.  
   - **Observation**: In R19, `data_access` was personal and `supplier_tier` was premium. The first inspection of A earned **reward 1**, indicating applicability.  
   - **Unresolved**: No other examples confirm this combination is sufficient or necessary.

2. **Check B (Account ownership)**  
   - **Applicable when**: `data_access` is **personal** **and** `supplier_tier` is **premium**.  
   - **Observation**: In R19, the same attributes as Check A applied. The first inspection of B earned **reward 1**, confirming applicability.  
   - **Unresolved**: No other examples confirm this combination.

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel` is **direct**.  
   - **Observation**: In R19, `settlement_channel` was direct. The first inspection of C earned **reward 1**, confirming applicability.  
   - **Unresolved**: No evidence for other conditions (e.g., platform).

4. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Observation**: In R19, `settlement_channel` was direct. The first inspection of D earned **reward 0**, indicating inapplicability.  
   - **Unresolved**: No evidence for other conditions.

5. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Observation**: In R19, `data_access` was personal. The first inspection of E earned **reward 1**, confirming applicability.  
   - **Unresolved**: No evidence for other conditions (e.g., anonymous data).

6. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: In R19, `onsite_service` was false. The first inspection of F earned **reward 0**, indicating inapplicability.  
   - **Unresolved**: No evidence for other conditions.

---

#### **Procedure for Applying the Rules**
1. **Identify the application's public attributes** (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Map checks to attributes** based on the above rules.  
3. **Inspect only applicable checks** using `inspect(application_id, check_id)`.  
4. **Submit a report** with:  
   - All applicable checks (with their `finding` and `evidence_id`).  
   - A decision of **approve** if all findings are consistent; **request_changes** if any finding is defective.  

---

#### **Example Application (R19)**  
- **Attributes**:  
  - `settlement_channel`: direct → **Check C** applies.  
  - `data_access`: personal → **Checks E** applies.  
  - `supplier_tier`: premium and `data_access`: personal → **Checks A and B** apply.  
  - `onsite_service`: false → **Check F** does not apply.  
  - `settlement_channel`: direct → **Check D** does not apply.  

- **Report**:  
  ```json
  {
    "checks": [
      {"check_id": "A", "finding": "consistent", "evidence_id": "V6"},
      {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V4"},
      {"check_id": "C", "finding": "consistent", "evidence_id": "V5"},
      {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}
    ],
    "decision": "request_changes"
  }
  ```  

- **Outcome**: `task_success` was **false** (due to `account_owner_mismatch` in B), but the report was correctly submitted with all applicable checks.

---

#### **Unresolved Cases**
- **Check A and B**: The combination of `data_access` (personal) and `supplier_tier` (premium) is sufficient for applicability, but no evidence confirms it is necessary.  
- **Check D**: No examples confirm applicability when `settlement_channel` is platform.  
- **Check F**: No examples confirm applicability when `onsite_service` is true.  

> **Note**: This skill is provisional and must be validated against additional trajectories to confirm or refine these rules.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Review

#### **Supported Rules**
1. **Check F (Onsite Staff Credentials)** is **required when `onsite_service` is true**.  
   - **Evidence**: In trajectory R20, `onsite_service` was `true`, and the check was applied (reward 1).  
   - **Observation**: The check verified staff credentials (`employer_entity_id` and `qualification_valid`), aligning with the requirement for onsite service.  

2. **Check A (Entity Identity)** was applied in this case, but its applicability **cannot be determined** from the given attributes (`supplier_name` and `credential_name` are not part of the public attributes).  
   - **Unresolved**: No direct link to the five public attributes is evident. Requires further data to confirm dependencies.  

3. **Check B (Account Ownership)** was applied here, but its rule is **unresolved**.  
   - **Observation**: The check passed (`applicant_entity_id` matched `account_owner_entity_id`). However, no public attribute (e.g., `data_access`, `supplier_tier`) clearly explains its applicability.  

---

#### **Untested Possibilities**
- **Checks C, D, E** (Direct Settlement Documents, Platform Payment Authorization, Data Processing Terms) were **not inspected** in this trajectory.  
  - **Check C** might depend on `settlement_channel` (e.g., required for `direct` payments).  
  - **Check D** could relate to `settlement_channel` being `platform`.  
  - **Check E** may be required when `data_access` is `personal` or `anonymous` (not `none`, as in this case).  

---

#### **Excluded Possibilities**
- **No evidence** supports that checks depend on `supplier_tier` (`standard` or `premium`) in this trajectory.  
- **No checks** were triggered by `settlement_region` (`overseas`) or `data_access` (`none`).  

---

#### **Procedure for Future Applications**
1. **Inspect Check F** if `onsite_service` is `true`.  
2. **Inspect Check A** if entity identity verification is explicitly required (rule unresolved).  
3. **Inspect Checks B, C, D, E** based on additional attributes:  
   - **Check B**: If account ownership verification is explicitly required (rule unresolved).  
   - **Check C**: If `settlement_channel` is `direct`.  
   - **Check D**: If `settlement_channel` is `platform`.  
   - **Check E**: If `data_access` is `personal` or `anonymous`.  

---

#### **Caveats**
- **Single-trajectory limitations**: Rules for checks A, B, C, D, E remain unresolved due to insufficient data.  
- **No always/never rules**: A single example cannot establish universal applicability.  
- **Focus on `onsite_service`**: This is the only attribute definitively linked to a check (F) in this data.  

**Trajectory Reference**: R20 (steps 1–4).
</trajectory_skill>