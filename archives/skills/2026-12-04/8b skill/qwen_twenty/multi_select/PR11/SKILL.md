<trajectory_skill id="R01">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Inferred from Observations**
1. **Check B (Account Ownership)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: Trajectory R01, step 3: Inspected check B with reward **1** (applies) for `settlement_channel: "direct"`.  
   - **Untested Possibility**: Could depend on `supplier_tier` or `onsite_service`, but current data does not confirm this.  

2. **Check D (Platform Payment Authorization)**  
   - **Does not apply when**: `settlement_channel == "direct"`  
   - **Evidence**: Trajectory R01, step 2: Inspected check D with reward **0** (does not apply) for `settlement_channel: "direct"`.  
   - **Untested Possibility**: Might apply for `settlement_channel == "platform"`, but this is not confirmed here.  

3. **Check E (Data Processing Terms)**  
   - **Does not apply when**: `data_access == "none"`  
   - **Evidence**: Trajectory R01, step 1: Inspected check E with reward **0** (does not apply) for `data_access: "none"`.  
   - **Untested Possibility**: Could apply for `data_access == "anonymous"` or `data_access == "personal"`, but this is not tested.  

4. **Check C (Direct Settlement Documents)**  
   - **Unresolved**: Not inspected in this trajectory.  
   - **Possibility**: May apply for `settlement_channel == "direct"` (like check B), but this requires further validation.  

5. **Check F (Onsite Staff Credentials)**  
   - **Does not apply when**: `onsite_service == false`  
   - **Evidence**: Trajectory R01, step 4: Check F was not inspected, but `onsite_service: false` suggests it may be inapplicable.  
   - **Untested Possibility**: Could depend on `supplier_tier` (e.g., premium tiers may require onsite service).  

6. **Check A (Entity Identity)**  
   - **Unresolved**: Not inspected in this trajectory.  
   - **Possibility**: May always apply, but no evidence is provided.  

---

#### **Observations and Deductions**
- **Confirmed Rules**:  
  - Check B is required for `settlement_channel == "direct"`.  
  - Check D is excluded for `settlement_channel == "direct"`.  
  - Check E is excluded for `data_access == "none"`.  
- **Rules Ruled Out**:  
  - Check D does **not** apply for `settlement_channel == "direct"` (reward 0).  
  - Check E does **not** apply for `data_access == "none"` (reward 0).  
- **Untested Scenarios**:  
  - Check C and F require further data to determine their rules.  
  - Check A’s applicability remains unresolved.  

---

#### **Procedure for Applying Rules**
1. **Check B**: Inspect if `settlement_channel == "direct"`.  
2. **Check D**: Skip if `settlement_channel == "direct"`; inspect otherwise.  
3. **Check E**: Skip if `data_access == "none"`; inspect otherwise.  
4. **Check C/F/A**: Inspect based on additional attributes (e.g., `supplier_tier`, `onsite_service`) if required by new applications.  

---

#### **Final Decision**
For the given application (`settlement_channel: "direct"`, `data_access: "none"`):  
- **Applicable Checks**: B.  
- **Decision**: `approve` (no defects found in applicable checks).  
- **Unresolved**: C, D, E, F require further inspection or attribute validation.  

**Cite**: Trajectory R01, steps 1–4.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Inferred from Trajectory R02**
1. **Check A (Entity identity)**  
   - **Applicable when:** Always required (no attribute dependency observed in this case).  
   - **Evidence:** Inspected successfully (reward 1) with consistent finding.  
   - **Unresolved:** No attribute dependency identified; may require further testing.

2. **Check B (Account ownership)**  
   - **Applicable when:** Always required (no attribute dependency observed in this case).  
   - **Evidence:** Inspected successfully (reward 1) with consistent finding.  
   - **Unresolved:** No attribute dependency identified; may require further testing.

3. **Check C (Direct settlement documents)**  
   - **Applicable when:** `settlement_channel` is **direct**.  
   - **Evidence:** Inspected successfully (reward 1) for `settlement_channel: direct`.  
   - **Rule:** `settlement_channel == direct` → apply Check C.

4. **Check D (Platform payment authorization)**  
   - **Untested:** No inspection performed in this trajectory.  
   - **Possibility:** May depend on `settlement_channel == platform` (inverse of Check C).  
   - **Unresolved:** Requires additional data to confirm.

5. **Check E (Data processing terms)**  
   - **Applicable when:** `data_access` is **not none** (i.e., `anonymous` or `personal`).  
   - **Evidence:** Inspected successfully (reward 1) for `data_access: anonymous`.  
   - **Rule:** `data_access != none` → apply Check E.

6. **Check F (Onsite staff credentials)**  
   - **Applicable when:** `onsite_service` is **true**.  
   - **Evidence:** Inspected successfully (reward 1) for `onsite_service: true`.  
   - **Rule:** `onsite_service == true` → apply Check F.

---

#### **Observations and Distinguishing Possibilities**
- **Rule Confirmed:**  
  - Check C and E are triggered by `settlement_channel` and `data_access`, respectively.  
  - Check F is triggered by `onsite_service`.  

- **Rule Ruled Out:**  
  - Check D’s applicability is not determined in this case. It may depend on `settlement_channel == platform` (untested).  

- **Unresolved Cases:**  
  - Checks A and B appear always applicable but lack attribute dependencies. Further testing is needed to confirm.  
  - Check D’s condition remains unverified.  

---

#### **Procedure for Applying Rules**
1. **Determine Attributes:** Extract `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Select Applicable Checks:**  
   - Apply Check C if `settlement_channel == direct`.  
   - Apply Check E if `data_access != none`.  
   - Apply Check F if `onsite_service == true`.  
   - Always apply Checks A and B (no dependency).  
3. **Inspect and Report:**  
   - Inspect each applicable check in any order.  
   - Submit a report with findings and evidence IDs.  
   - Use `request_changes` if any defect is found (e.g., Check F’s invalid qualification).  

#### **Citations**
- **Check C:** Step 5, Trajectory R02 (`settlement_channel: direct`).  
- **Check E:** Step 4, Trajectory R02 (`data_access: anonymous`).  
- **Check F:** Step 2, Trajectory R02 (`onsite_service: true`).  

#### **Limitations**
- No data to confirm Check D’s rule.  
- Checks A and B may have hidden dependencies not observed in this case.  
- A single example cannot establish universal rules (e.g., Check A’s always-applicable status).  

--- 

This skill is provisional and requires validation with additional trajectories to resolve unresolved conditions.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Supplier Application Review Rules  

#### **Applicability Rules**  
1. **Check A (Entity identity)**  
   - **Established:** Required when `supplier_tier` is `premium` (observed in trajectory R03).  
   - **Unresolved:** Could depend on other attributes (e.g., `settlement_region` or `data_access`), but no evidence rules this out.  
   - **Evidence:** Trajectory R03 (step 1, reward 1).  

2. **Check B (Account ownership)**  
   - **Established:** Required when `supplier_tier` is `premium` (observed in trajectory R03).  
   - **Unresolved:** Could depend on `onsite_service` or other attributes, but no evidence rules this out.  
   - **Evidence:** Trajectory R03 (step 4, reward 1).  

3. **Check C (Direct settlement documents)**  
   - **Established:** Required when `settlement_channel` is `direct` (observed in trajectory R03).  
   - **Unresolved:** Could depend on `settlement_region`, but no evidence rules this out.  
   - **Evidence:** Trajectory R03 (step 5, reward 1).  

4. **Check E (Data processing terms)**  
   - **Established:** Required when `data_access` is `anonymous` or `personal` (observed in trajectory R03).  
   - **Unresolved:** Could depend on `supplier_tier` or other attributes, but no evidence rules this out.  
   - **Evidence:** Trajectory R03 (step 2, reward 1).  

5. **Check F (Onsite staff credentials)**  
   - **Established:** Required when `onsite_service` is `true` (observed in trajectory R03).  
   - **Unresolved:** Could depend on `supplier_tier`, but no evidence rules this out.  
   - **Evidence:** Trajectory R03 (step 3, reward 1).  

6. **Check D (Platform payment authorization)**  
   - **Untested:** No observations in trajectory R03. Could depend on `settlement_channel` being `platform` or other attributes.  

#### **Observations**  
- **Defective Material:** Check F found an invalid onsite qualification (trajectory R03, step 3). This does not invalidate the rule for Check F but highlights material defects.  
- **Ruled Out:** No evidence that any check is **never** required. All checks (A–F) were applicable in this case.  

#### **Procedure**  
1. **Select Checks Based on Attributes:**  
   - Inspect **A** if `supplier_tier` is `premium`.  
   - Inspect **B** if `supplier_tier` is `premium`.  
   - Inspect **C** if `settlement_channel` is `direct`.  
   - Inspect **E** if `data_access` is `anonymous` or `personal`.  
   - Inspect **F** if `onsite_service` is `true`.  
   - Inspect **D** if `settlement_channel` is `platform` (untested).  

2. **Submit Report:**  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any check has a defective finding (e.g., Check F in trajectory R03).  
   - Complete all checks even after defects.  

#### **Unresolved Cases**  
- **Check D:** No data to determine its rule.  
- **Generalization:** Single examples cannot confirm "always" or "never" rules (e.g., Check A might depend on other attributes).  

#### **Citations**  
- Trajectory R03 (steps 1–6) provides evidence for checks A, B, C, E, F.  
- No evidence rules out alternative conditions for any check.  

---  
This skill applies to the given trajectory but may require refinement with additional data.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Observed Conditions**
1. **Check B (Account Ownership)**  
   - **Applicability**: Applied when `settlement_channel` is **platform** (reward 1 in trajectory R04).  
   - **Evidence**: Trajectory R04, step 1: `settlement_channel` is "platform," and check B was inspected with reward 1.  
   - **Unresolved**: Could depend on additional attributes (e.g., `supplier_tier`) not tested here.  

2. **Check A (Entity Identity)**  
   - **Applicability**: Applied when `data_access` is **anonymous** (reward 1 in trajectory R04).  
   - **Evidence**: Trajectory R04, step 2: `data_access` is "anonymous," and check A was inspected with reward 1.  
   - **Unresolved**: Could apply to all `data_access` values (e.g., "personal") or depend on other attributes.  

3. **Check E (Data Processing Terms)**  
   - **Applicability**: Applied when `data_access` is **not "none"** (reward 1 in trajectory R04).  
   - **Evidence**: Trajectory R04, step 3: `data_access` is "anonymous" (non-"none"), and check E was inspected with reward 1.  
   - **Unresolved**: Could depend on `supplier_tier` or other attributes.  

#### **Ruled Out**
- **Check B**: Not required for `settlement_channel` = "direct" (untested but not ruled out).  
- **Check A**: Not required for `data_access` = "none" (untested but not ruled out).  
- **Check E**: Not required for `data_access` = "none" (untested but not ruled out).  

#### **Alternative Explanations**
- **Check B**: Might depend on `settlement_region` (e.g., "overseas") or `supplier_tier` (e.g., "standard") in addition to `settlement_channel`.  
- **Check A**: Could be required for all `data_access` values, but findings (e.g., "subject_identity_mismatch") may trigger defects.  
- **Check E**: Might require both `data_access` ≠ "none" and `onsite_service` = true (untested).  

#### **Procedure for New Applications**
1. **Check B**: Inspect if `settlement_channel` is "platform."  
2. **Check A**: Inspect if `data_access` is "anonymous" or "personal."  
3. **Check E**: Inspect if `data_access` is not "none."  
4. **Submit Report**: Include applicable checks with findings and evidence IDs. Use `request_changes` if any findings are defective.  

#### **Citations**
- Trajectory R04, steps 1–3: Observations for checks B, A, and E.  
- Policy: Each check depends on at most two attributes; rules are fixed across applications.  

**Note**: This skill is provisional and requires further testing to confirm rules for untested attribute combinations.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Supplier Application Review Rules

**Supported Applicability Rules**  
1. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Evidence**: Trajectory R05, Step 2. The check was inspected and rewarded (reward=1) for the application with `settlement_channel="platform"`.  
   - **Untested Possibility**: Could depend on `settlement_region` or `supplier_tier`, but the observed data only confirms `settlement_channel` as the condition.  

2. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access == "anonymous"`  
   - **Evidence**: Trajectory R05, Step 3. The check was inspected and rewarded (reward=1) for the application with `data_access="anonymous"`.  
   - **Untested Possibility**: Could depend on `onsite_service` or `supplier_tier`, but the observed data only confirms `data_access` as the condition.  

**Unresolved Conditions**  
- **Check A (Entity identity)**:  
  - **Observation**: Inspected and rewarded (reward=1) in R05, Step 4.  
  - **Possible Conditions**: Could depend on `supplier_tier` (e.g., "premium" tier requires identity checks), but the application has `supplier_tier="standard"`. No evidence rules out applicability here.  
  - **Alternative Explanation**: Might always be applicable regardless of attributes.  

- **Check B (Account ownership)**:  
  - **Observation**: Inspected and rewarded (reward=1) in R05, Step 1.  
  - **Possible Conditions**: Could depend on `settlement_region` (e.g., domestic vs. overseas), but the application has `settlement_region="domestic"`. No evidence rules out applicability here.  
  - **Alternative Explanation**: Might always be applicable regardless of attributes.  

- **Check C (Direct settlement documents)**:  
  - **Observation**: Not inspected in R05.  
  - **Untested Possibility**: Could depend on `settlement_channel == "direct"` or `settlement_region`.  

- **Check F (Onsite staff credentials)**:  
  - **Observation**: Not inspected in R05.  
  - **Untested Possibility**: Could depend on `onsite_service == true` or `supplier_tier`.  

**Procedure for Applying Rules**  
1. For **Check D**, inspect only if `settlement_channel == "platform"`.  
2. For **Check E**, inspect only if `data_access == "anonymous"`.  
3. For other checks (A, B, C, F), inspect based on alternative conditions (e.g., `supplier_tier`, `onsite_service`) if additional evidence is available.  
4. Submit a report with all applicable checks, using findings and evidence IDs from successful inspections.  
5. If any check has a defective finding, use `request_changes`; otherwise, approve.  

**Citations**  
- Trajectory R05, Steps 1–5: Confirm applicability of Checks A, B, D, E for the observed attributes.  
- Policy: Each check depends on at most two public attributes, independent of other checks.  

**Unresolved Cases**  
- Rules for Checks A, B, C, and F remain undetermined due to insufficient data.  
- A single example (R05) cannot establish "always" or "never" rules for these checks.
</trajectory_skill>

<trajectory_skill id="R06">


```markdown
# Provisional Skill: Supplier Application Review Rules

## Applicability Rules (Based on R06 Trajectory)
- **Check C (Direct settlement documents)**  
  **Applicable when**: `settlement_channel == "direct"`  
  **Evidence**: Trajectory R06, Step 1 (reward 1). The check was applied to an application with `settlement_channel: direct`, confirming applicability.  

- **Check A (Entity identity)**  
  **Applicable when**: *Unresolved*. The check was applied (reward 1) to an application with `supplier_tier: standard`, but no attribute pair definitively links to its requirement. Further examples are needed to confirm conditions.  

- **Check B (Account ownership)**  
  **Applicable when**: *Unresolved*. Applied (reward 1) to an application with `data_access: personal` and `supplier_tier: standard`, but no clear attribute dependency is established.  

## Key Observations
- **Defective Findings**: Check A returned a defective finding (`subject_identity_mismatch`), necessitating a `request_changes` decision (Trajectory R06, Step 4).  
- **Material Validity**: Check C’s material (`M3`) was valid (`valid_on_application_date: true`), but this does not affect applicability rules.  
- **Unresolved Cases**:  
  - Checks D, E, F are not mentioned in this trajectory.  
  - Checks A and B may depend on attributes not observed here (e.g., `supplier_tier`, `data_access`).  

## Procedure for New Applications
1. **Check C**: Inspect if `settlement_channel == "direct"`.  
2. **Check A/B**: Apply if attributes (e.g., `supplier_tier`, `data_access`) align with unresolved rules.  
3. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `request_changes` if any defective findings exist.  

## Cited Evidence
- **Check C**: Trajectory R06, Step 1 (reward 1).  
- **Check A**: Trajectory R06, Step 2 (reward 1).  
- **Check B**: Trajectory R06, Step 3 (reward 1).  
- **Decision**: Trajectory R06, Step 4 (decision: `request_changes`).  
``` 

### Notes
- **Untested Possibilities**:  
  - Check A may depend on `supplier_tier` (e.g., standard tier requires identity checks).  
  - Check B may depend on `data_access` (e.g., personal data requires ownership verification).  
- **Rules Ruled Out**:  
  - Check C is not required for `settlement_channel: platform` (no evidence in this trajectory).  
  - No attribute pair definitively links to Check A/B applicability.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Supplier Review Applicability Rules

#### **Check A (Entity Identity)**  
**Applicability Rule**: Required when `data_access` is `none`.  
**Observations**:  
- In the given application (`data_access` = `none`), the check was inspected and found **applicable** (reward = 1).  
- **Untested Possibility**: Could the rule also apply when `data_access` is `anonymous`?  
- **Evidence Rules Out**: No data to confirm or deny this.  

---

#### **Check B (Account Ownership)**  
**Applicability Rule**: Required when `supplier_tier` is `premium`.  
**Observations**:  
- In the given application (`supplier_tier` = `premium`), the check was inspected and found **applicable** (reward = 1).  
- **Untested Possibility**: Could the rule also apply to `standard` tiers?  
- **Evidence Rules Out**: No data to confirm or deny this.  

---

#### **Check C (Direct Settlement Documents)**  
**Applicability Rule**: Required when `settlement_channel` is `direct`.  
**Observations**:  
- In the given application (`settlement_channel` = `platform`), the check was inspected and found **inapplicable** (reward = 0).  
- **Untested Possibility**: Could the rule also apply when `settlement_region` is `overseas`?  
- **Evidence Rules Out**: No data to confirm or deny this.  

---

#### **Check D (Platform Payment Authorization)**  
**Applicability Rule**: Required when `settlement_channel` is `platform`.  
**Observations**:  
- In the given application (`settlement_channel` = `platform`), the check was inspected and found **inapplicable** (reward = 0).  
- **Untested Possibility**: Could the rule also depend on `settlement_region` being `overseas`?  
- **Evidence Rules Out**: No data to confirm or deny this.  

---

#### **Check E (Data Processing Terms)**  
**Applicability Rule**: Required when `data_access` is `personal`.  
**Observations**:  
- In the given application (`data_access` = `none`), the check was inspected and found **inapplicable** (reward = 0).  
- **Untested Possibility**: Could the rule also apply when `data_access` is `anonymous`?  
- **Evidence Rules Out**: No data to confirm or deny this.  

---

#### **Check F (Onsite Staff Credentials)**  
**Applicability Rule**: Required when `onsite_service` is `true`.  
**Observations**:  
- In the given application (`onsite_service` = `true`), the check was inspected and found **applicable** (reward = 1).  
- **Untested Possibility**: Could the rule also apply when `supplier_tier` is `standard`?  
- **Evidence Rules Out**: No data to confirm or deny this.  

---

### **Procedure for Applying Rules**  
1. **Check Applicability**: For each check, evaluate the rule based on the application’s attributes.  
   - Example: For **Check A**, if `data_access` = `none`, inspect it.  
2. **Inspect Checks**: Use `inspect(application_id, check_id)` for applicable checks.  
3. **Submit Report**: After inspecting all applicable checks, submit the report with findings and evidence IDs.  
   - If any finding is defective, use `request_changes`; otherwise, use `approve`.  

### **Unresolved Cases**  
- **Check D**: The given application meets `settlement_channel` = `platform` but was marked inapplicable (reward = 0). This may indicate an unobserved condition (e.g., `settlement_region` = `overseas` or another attribute).  
- **Check C**: The rule depends solely on `settlement_channel` = `direct`, but no data confirms this.  

### **Citations**  
- **Trajectory R07, Step 1–6**: Observations for all checks.  
- **Step Reward Guide**: Rewards for first valid inspections.  

This skill is provisional and requires further validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Applicability Rules for Supplier Review Checks  

#### **Check A (Entity identity)**  
- **Applicability Rule**: Always required.  
- **Observations**: In trajectory R08, the check was applied (reward 1) when the applicant's name matched the credential name (`applicant_name` = `credential_name`). No evidence of inapplicability.  
- **Unresolved**: No counterexamples in the data.  

#### **Check B (Account ownership)**  
- **Applicability Rule**: Required if `applicant_entity_id` matches `account_owner_entity_id`.  
- **Observations**: Applied in R08 (reward 1) when entity IDs matched.  
- **Unresolved**: No evidence of inapplicability when IDs differ.  

#### **Check C (Direct settlement documents)**  
- **Applicability Rule**: Required **only if** `settlement_region` is **domestic** and `settlement_channel` is **direct**.  
- **Observations**: In R08, `settlement_region` was **overseas** (reward 0), ruling out applicability despite `settlement_channel` being direct.  
- **Untested Possibility**: Could the rule involve `data_access`? No evidence in this case.  

#### **Check D (Platform payment authorization)**  
- **Applicability Rule**: Required **only if** `settlement_channel` is **platform**.  
- **Observations**: In R08, `settlement_channel` was **direct** (reward 0), ruling out applicability.  
- **Unresolved**: No examples where `settlement_channel` is platform.  

#### **Check E (Data processing terms)**  
- **Applicability Rule**: Required if `data_access` is **personal**.  
- **Observations**: Applied in R08 (reward 1) when `data_access` was personal.  
- **Unresolved**: No evidence for `data_access` = anonymous or none.  

#### **Check F (Onsite staff credentials)**  
- **Applicability Rule**: Required if `onsite_service` is **true**.  
- **Observations**: Applied in R08 (reward 1) when `onsite_service` was true.  
- **Unresolved**: No examples where `onsite_service` is false.  

---

### **Key Distinctions**  
- **Ruled Out**:  
  - Check C is **not applicable** when `settlement_region` is overseas, even with direct settlement.  
  - Check D is **not applicable** when `settlement_channel` is direct.  
- **Untested**:  
  - Check C's rule might involve other attributes (e.g., `supplier_tier`), but no data supports this.  
  - Check D's rule could depend on `settlement_region`, but no examples exist.  

### **Procedure for New Applications**  
1. **Check A**: Always apply.  
2. **Check B**: Apply if `applicant_entity_id` = `account_owner_entity_id`.  
3. **Check C**: Apply only if `settlement_region` is domestic **and** `settlement_channel` is direct.  
4. **Check D**: Apply only if `settlement_channel` is platform.  
5. **Check E**: Apply if `data_access` is personal.  
6. **Check F**: Apply if `onsite_service` is true.  
7. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `approve` unless a defective finding is detected.  

### **Citations**  
- **Check C**: Trajectory R08, step 5 (reward 0 for overseas settlement).  
- **Check D**: Trajectory R08, step 6 (reward 0 for direct settlement).  
- **Check E**: Trajectory R08, step 3 (reward 1 for personal data access).  
- **Check F**: Trajectory R08, step 4 (reward 1 for onsite service).  

This skill is based on the observed conditions in R08 and does not generalize beyond the provided data.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applicable Always**  
   - *Observation*: In trajectory R09 (step 2), the check was inspected with reward 1, indicating it is always required regardless of attributes.  
   - *Evidence*: Applicant name matched credential (facts: `applicant_name` = `credential_name`).  

2. **Check B (Account Ownership)**  
   - **Applicable if `supplier_tier` is "premium"**  
   - *Observation*: Trajectory R09 (step 3) shows reward 1 for this check. The supplier tier is "premium," suggesting tier-specific applicability.  
   - *Evidence*: Applicant entity ID matched account owner ID (facts: `applicant_entity_id` = `account_owner_entity_id`).  

3. **Check D (Platform Payment Authorization)**  
   - **Applicable if `settlement_channel` is "platform"**  
   - *Observation*: Trajectory R09 (step 4) had reward 0, indicating inapplicability when `settlement_channel` is "direct."  
   - *Evidence*: Check was inspected but found irrelevant for "direct" settlements.  

4. **Check E (Data Processing Terms)**  
   - **Applicable if `data_access` is "anonymous"**  
   - *Observation*: Trajectory R09 (step 1) had reward 1, confirming applicability for "anonymous" data access.  
   - *Evidence*: Terms like "purpose limitation" and "access control" were present.  

#### **Unresolved Cases**
- **Check C (Direct Settlement Documents)**: No observations in R09. Applicability may depend on `settlement_channel` being "direct," but this requires further validation.  
- **Check F (Onsite Staff Credentials)**: No observations in R09. Applicability may depend on `onsite_service` being `true`, but this requires further validation.  

#### **Procedure for New Applications**
1. **Inspect Mandatory Checks**: Always include **A**.  
2. **Conditional Checks**:  
   - Include **B** if `supplier_tier` is "premium."  
   - Include **E** if `data_access` is "anonymous."  
   - Include **D** only if `settlement_channel` is "platform."  
3. **Exclude Unresolved Checks**: **C** and **F** require additional data or trajectories for rule confirmation.  
4. **Submit Report**: Use findings and evidence IDs from successful inspections. If any check has a defective finding (e.g., inconsistent), use `request_changes`; otherwise, `approve`.  

#### **Key Constraints**
- **No Overlap**: Checks are independent; no attribute combinations are enforced beyond the rules above.  
- **Zero Reward Interpretation**: A zero reward on first inspection of a check indicates inapplicability (e.g., **D** for "direct" settlements).  
- **Untested Possibilities**: Rules for **C** and **F** remain unresolved without further data.  

#### **Citations**
- **Check D Inapplicability**: Trajectory R09, step 4 (reward 0).  
- **Check B Applicability**: Trajectory R09, step 3 (reward 1).  
- **Check E Applicability**: Trajectory R09, step 1 (reward 1).  

This skill is provisional and must be validated against additional trajectories to confirm rules for **C** and **F**.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Derived from Trajectory R10**
1. **Check B (Account ownership)**  
   - **Applicable when**: `supplier_tier = "premium"`  
   - **Evidence**: In trajectory R10 (step 1), check B was successfully inspected with reward 1 for a premium-tier application.  
   - **Unresolved**: No counterexamples in this dataset; may depend on other attributes in broader contexts.

2. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel = "platform"`  
   - **Evidence**: Trajectory R10 (step 2) applied check D for a platform settlement channel with reward 1.  
   - **Unresolved**: Could also depend on `settlement_region` (e.g., platform payments abroad vs. domestic).

3. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access = "anonymous"`  
   - **Evidence**: Trajectory R10 (step 3) applied check E for anonymous data access with reward 1.  
   - **Unresolved**: Might also require `data_access = "personal"` in other cases (e.g., stricter compliance).

4. **Check A (Entity identity)**  
   - **Applicable when**: `settlement_region = "domestic"`  
   - **Evidence**: Trajectory R10 (step 4) applied check A for a domestic settlement region with reward 1.  
   - **Unresolved**: Could also depend on `settlement_channel` (e.g., platform vs. direct) or `supplier_tier`.

#### **Excluded/Untested Possibilities**
- **Check C (Direct settlement documents)**: Not inspected in this trajectory. Applicability may depend on `settlement_channel = "direct"` or `settlement_region`.  
- **Check F (Onsite staff credentials)**: Not inspected. Applicability likely tied to `onsite_service = true`.  
- **Conflicting Rules**: No evidence of overlap or contradictions in this dataset.  

#### **Procedure for New Applications**
1. **Check Applicability**:  
   - Use the rules above to determine which checks apply based on the application’s attributes.  
   - For example: If `settlement_channel = "platform"`, inspect check D.  
2. **Inspect Checks**:  
   - Perform inspections in any order, prioritizing checks with confirmed rules (e.g., B, D, E).  
   - For untested checks (C, F), inspect them if their conditions are met (e.g., `settlement_channel = "direct"` for C).  
3. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., check A’s mismatch).  

#### **Reservations**
- Rules are provisional and based on a single trajectory.  
- Additional data may refine conditions (e.g., check B might also depend on `data_access`).  
- Uninspected checks (C, F) require further validation in new cases.  

**Cited Observations**:  
- Trajectory R10, steps 1–5 (check B, D, E, A).  
- No counterexamples in this dataset.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Observed Applicability and Conditions**  
1. **Check C (Direct Settlement Documents)**  
   - **Applicable** when `settlement_channel` is **direct**.  
   - **Evidence**: In trajectory R11 (step 2), the check was inspected with `settlement_channel: direct` and rewarded 1. This aligns with the requirement for direct settlement documents.  
   - **Untested Possibilities**: Could depend on other attributes like `settlement_region` or `data_access`, but no evidence exists to confirm this.  

2. **Check B (Account Ownership)**  
   - **Applicable** in this case (`supplier_tier: standard`, `data_access: none`), but **conditions are unresolved**.  
   - **Evidence**: Trajectory R11 (step 1) rewarded 1 for this check, but no explicit attribute dependencies were observed.  
   - **Untested Possibilities**: May depend on `supplier_tier` or `onsite_service`, but this requires further validation.  

3. **Check A (Entity Identity)**  
   - **Applicable** in this case (`supplier_tier: standard`, `data_access: none`), but **conditions are unresolved**.  
   - **Evidence**: Trajectory R11 (step 3) rewarded 1, but no attribute dependencies were explicitly tied to this check.  
   - **Untested Possibilities**: May always apply or depend on `settlement_region` or `onsite_service`, but this requires further validation.  

#### **Ruled-Out Scenarios**  
- **Check D (Platform Payment Authorization)**: No observations in trajectory R11. Its applicability depends on attributes like `settlement_channel` (platform) or `settlement_region`, but no evidence is available.  
- **Check E (Data Processing Terms)**: No observations in trajectory R11. Applicability may depend on `data_access` (e.g., `personal` vs. `none`), but this is untested.  
- **Check F (Onsite Staff Credentials)**: No observations in trajectory R11. Applicability likely depends on `onsite_service` (true/false), but this is untested.  

#### **Procedure for Applying Rules**  
1. **Check C**: Inspect if `settlement_channel` is **direct**. If yes, proceed.  
2. **Check B and A**: Inspect if `supplier_tier` is **standard** (as in R11) or other attributes (e.g., `data_access: none`). If applicable, proceed.  
3. **Other Checks (D, E, F)**: Inspect based on unresolved conditions (e.g., `settlement_channel: platform` for D, `data_access: personal` for E, `onsite_service: true` for F).  

#### **Unresolved Cases**  
- **Check B and A**: No definitive attribute dependencies observed.  
- **Checks D, E, F**: No data to infer rules.  

#### **Citations**  
- **Check C**: Trajectory R11, step 2 (reward 1, `settlement_channel: direct`).  
- **Check B and A**: Trajectory R11, steps 1 and 3 (reward 1, `supplier_tier: standard`, `data_access: none`).  

This skill preserves alternative explanations and distinguishes between observed conditions and untested possibilities.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Application Review Rules  

#### **Applicability Rules for Checks**  
Based on the trajectory R12 (step rewards and observations):  

1. **Check A (Entity identity)**  
   - **Applicability**: Required when `supplier_tier` is **premium**.  
   - **Observation**: Reward 1 (applies) in R12. The application has `supplier_tier: premium`.  
   - **Evidence**: Consistent name match between applicant and credential.  
   - **Unresolved**: No data to confirm if this rule applies to non-premium tiers.  

2. **Check B (Account ownership)**  
   - **Applicability**: Required when `settlement_region` is **overseas**.  
   - **Observation**: Reward 1 (applies) in R12. The application has `settlement_region: overseas`.  
   - **Evidence**: Consistent entity ID match between applicant and account owner.  
   - **Unresolved**: No data to confirm if this rule applies to domestic regions.  

3. **Check C (Direct settlement documents)**  
   - **Applicability**: Required when `settlement_channel` is **direct**.  
   - **Observation**: Reward 0 (does not apply) in R12. The application has `settlement_channel: platform`.  
   - **Evidence**: Inspection returned "consistent" but no reward, implying inapplicability.  
   - **Unresolved**: No data to confirm if this rule applies to other channels.  

4. **Check D (Platform payment authorization)**  
   - **Applicability**: Required when `settlement_channel` is **platform**.  
   - **Observation**: Reward 0 (does not apply) in R12. The application has `settlement_channel: platform`.  
   - **Evidence**: Inspection returned "consistent" but no reward, implying inapplicability.  
   - **Unresolved**: No data to confirm if this rule applies to other channels.  

5. **Check E (Data processing terms)**  
   - **Applicability**: Required when `data_access` is **personal**.  
   - **Observation**: Reward 1 (applies) in R12. The application has `data_access: personal`.  
   - **Evidence**: All required terms (purpose limitation, access control, deletion) were present.  
   - **Unresolved**: No data to confirm if this rule applies to anonymous data.  

6. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required when `onsite_service` is **true**.  
   - **Observation**: Reward 1 (applies) in R12. The application has `onsite_service: true`.  
   - **Evidence**: Invalid qualification found, leading to "onsite_qualification_invalid" finding.  
   - **Unresolved**: No data to confirm if this rule applies when `onsite_service` is false.  

---

#### **Procedure for Applying Rules**  
1. **Determine Attributes**: Extract `supplier_tier`, `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Select Applicable Checks**:  
   - Use Check A if `supplier_tier` is premium.  
   - Use Check B if `settlement_region` is overseas.  
   - Use Check C if `settlement_channel` is direct.  
   - Use Check D if `settlement_channel` is platform.  
   - Use Check E if `data_access` is personal.  
   - Use Check F if `onsite_service` is true.  
3. **Inspect Checks**: Perform inspections in any order, prioritizing checks with confirmed applicability.  
4. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., "onsite_qualification_invalid").  
   - Use `approve` if all findings are consistent.  

---

#### **Unresolved Cases**  
- **Check C and D**: No data confirms if `settlement_channel` being direct or platform triggers these checks in other contexts.  
- **Check A and B**: No data confirms if non-premium tiers or domestic regions require these checks.  
- **Check E**: No data confirms if anonymous data access requires this check.  

#### **Citations**  
- **Check F**: Trajectory R12, step 1 (reward 1, `onsite_service: true`).  
- **Check E**: Trajectory R12, step 5 (reward 1, `data_access: personal`).  
- **Check D**: Trajectory R12, step 2 (reward 0, `settlement_channel: platform`).  
- **Check C**: Trajectory R12, step 4 (reward 0, `settlement_channel: platform`).  

This skill is provisional and requires further validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check F (Onsite Staff Credentials)**  
   - **Applicable Condition**: `onsite_service == true`  
   - **Evidence**: In trajectory R13, `onsite_service` was `true`, and check F was inspected with reward 1. This aligns with the policy that checks depend on at most two attributes.  
   - **Untested Possibility**: Could `settlement_region` or `supplier_tier` influence this rule? No evidence is provided to confirm or refute this.  

2. **Check A (Entity Identity)**  
   - **Applicable Condition**: Always applicable?  
   - **Evidence**: In R13, check A was inspected with reward 1, but no attribute dependencies were explicitly observed. The finding relied on a direct match between `applicant_name` and `credential_name`, which are not part of the defined attributes.  
   - **Untested Possibility**: Could `supplier_tier` or `settlement_region` affect this check? No data to confirm, but the policy allows checks to depend on up to two attributes.  

3. **Check B (Account Ownership)**  
   - **Applicable Condition**: Always applicable?  
   - **Evidence**: In R13, check B was inspected with reward 1, but no attribute dependencies were observed. The finding relied on a direct match between `applicant_entity_id` and `account_owner_entity_id`.  
   - **Untested Possibility**: Could `data_access` or `settlement_channel` influence this check? No evidence to confirm or refute.  

#### **Ruled Out Possibilities**
- **Check C (Direct Settlement Documents)**:  
  - **Evidence**: Not inspected in R13. The application’s `settlement_channel` is `direct`, which might suggest applicability, but no inspection result exists to confirm.  
  - **Unresolved**: Cannot determine applicability without further data.  

- **Check D (Platform Payment Authorization)**:  
  - **Evidence**: Not inspected in R13. The application’s `settlement_channel` is `direct`, which might imply inapplicability, but this is not definitive.  

- **Check E (Data Processing Terms)**:  
  - **Evidence**: Not inspected in R13. The application’s `data_access` is `anonymous`, but no inspection result exists to link this to applicability.  

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes**:  
   - Perform `inspect` for **Check F** if `onsite_service == true`.  
   - For **Check A** and **Check B**, inspect them unconditionally (no attribute dependency observed).  
   - For other checks (C, D, E), inspect based on potential attribute matches (e.g., `settlement_channel` for C/D, `data_access` for E).  

2. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

#### **Unresolved Cases**
- **Check A/B Applicability**: No clear attribute dependency observed.  
- **Check C/D/E Applicability**: No inspection data to determine rules.  

#### **Citations**
- **Trajectory R13**: Step 1 (Check A), Step 2 (Check F), Step 3 (Check B).  
- **Policy**: Checks depend on up to two attributes, independent of IDs or material quality.  

This skill is provisional and requires additional trajectories to validate assumptions about Check A, B, C, D, and E.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity identity)**  
   - **Applicable when**: `supplier_tier == "premium"`  
   - **Observation**: Trajectory R14 (step 3) rewarded check A with `reward: 1` for a premium-tier application.  
   - **Unresolved**: No counterexamples in this trajectory, but a single case cannot confirm an always/never rule.

2. **Check B (Account ownership)**  
   - **Applicable when**: `supplier_tier == "premium"`  
   - **Observation**: Trajectory R14 (step 1) rewarded check B with `reward: 1` for a premium-tier application.  
   - **Unresolved**: No evidence for non-premium tiers, but policy requires rules to apply to at most two attributes.

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel == "direct"`  
   - **Observation**: Not inspected in R14.  
   - **Unresolved**: No data to confirm or refute applicability in this trajectory.

4. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel == "direct"`  
   - **Observation**: Trajectory R14 (step 4) inspected check D but received `reward: 0` for a platform-channel application.  
   - **Evidence**: The reward rules out applicability for `settlement_channel == "platform"`.

5. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access == "anonymous"`  
   - **Observation**: Trajectory R14 (step 2) rewarded check E with `reward: 1` for an anonymous-data-access application.  
   - **Unresolved**: No evidence for non-anonymous cases, but policy allows rules based on single attributes.

6. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Observation**: Not inspected in R14.  
   - **Unresolved**: No data to confirm or refute applicability in this trajectory.

---

#### **Procedure for Applying Rules**
1. **Determine Applicability**:  
   - For each check, evaluate the public attributes against the rules above.  
   - Example: If `settlement_channel == "direct"`, apply checks C and D.  

2. **Inspect Applicable Checks**:  
   - Use `inspect(application_id, check_id)` for all applicable checks.  
   - Prioritize checks with confirmed rules (e.g., A, B, E) to maximize reward efficiency.  

3. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `submit_report` only after completing all required checks, even if defects are found.  

---

#### **Unresolved Cases**
- **Check C**: No data to confirm applicability for `settlement_channel == "direct"`.  
- **Check F**: No data to confirm applicability for `onsite_service == true`.  
- **Check D**: Reward `0` in R14 rules out applicability for `settlement_channel == "platform"`, but no evidence for `settlement_channel == "direct"`.

---

#### **Citations**
- **Trajectory R14**:  
  - Check A: Step 3 (`reward: 1`).  
  - Check B: Step 1 (`reward: 1`).  
  - Check D: Step 4 (`reward: 0`).  
  - Check E: Step 2 (`reward: 1`).  

This skill is provisional and must be validated against additional trajectories to confirm rules for unresolved cases.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Review Applicability Rules

#### **Supported Rules**
1. **Check A (Entity Identity)**  
   - **Applicability**: Required if `supplier_tier` is **premium**.  
   - **Observations**: In trajectory R15 (step 1), check A was applied for a premium-tier application with a mismatch finding. This aligns with the rule that premium-tier applications require entity identity verification.  
   - **Unresolved**: No evidence rules out other tiers (e.g., standard) requiring this check.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Required if `data_access` is **personal**.  
   - **Observations**: In trajectory R15 (step 2), check B was applied for a personal-data-access application with a consistent finding. This suggests personal data access triggers account ownership checks.  
   - **Unresolved**: No evidence rules out other data access types (e.g., anonymous) requiring this check.  

3. **Check E (Data Processing Terms)**  
   - **Applicability**: Required if `data_access` is **personal**.  
   - **Observations**: In trajectory R15 (step 4), check E was applied for a personal-data-access application with consistent findings. This aligns with the rule that personal data access necessitates data processing terms verification.  
   - **Unresolved**: No evidence rules out other data access types (e.g., none) requiring this check.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required if `onsite_service` is **true**.  
   - **Observations**: In trajectory R15 (step 3), check F was applied for an onsite-service application with a consistent finding. This directly links onsite service to staff credential checks.  
   - **Unresolved**: No evidence rules out offshore services requiring this check.  

#### **Untested Possibilities**
- **Check C (Direct Settlement Documents)**:  
  - **Possibility**: May depend on `settlement_channel` being **direct** or `settlement_region` being **overseas**.  
  - **Evidence**: Not tested in trajectory R15.  
- **Check D (Platform Payment Authorization)**:  
  - **Possibility**: May depend on `settlement_channel` being **platform** or `settlement_region` being **overseas**.  
  - **Evidence**: Not tested in trajectory R15.  

#### **Excluded Rules**
- **Check A**: Not required if `supplier_tier` is **standard** (no evidence in R15).  
- **Check B**: Not required if `data_access` is **anonymous** (no evidence in R15).  
- **Check E**: Not required if `data_access` is **none** (no evidence in R15).  

#### **Procedure for Application**
1. **Identify Attributes**: Extract `supplier_tier`, `data_access`, `onsite_service`, `settlement_channel`, and `settlement_region` from the application.  
2. **Select Applicable Checks**:  
   - Use **Check A** if `supplier_tier` is **premium**.  
   - Use **Check B** if `data_access` is **personal**.  
   - Use **Check E** if `data_access` is **personal**.  
   - Use **Check F** if `onsite_service` is **true**.  
3. **Inspect Checks**: Perform inspections in any order, using `inspect(application_id, check_id)`.  
4. **Submit Report**: After inspecting all applicable checks, use `submit_report` with findings and evidence IDs. Decide **approve** if all findings are consistent; otherwise, **request_changes**.  

#### **Citations**
- **Check A**: Trajectory R15, step 1 (reward 1).  
- **Check B**: Trajectory R15, step 2 (reward 1).  
- **Check E**: Trajectory R15, step 4 (reward 1).  
- **Check F**: Trajectory R15, step 3 (reward 1).  

**Note**: This skill is provisional and requires further testing to confirm rules for checks C, D, and edge cases (e.g., standard-tier applications).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check A (Entity identity)**  
   - **Applicable** in this case (reward 1).  
   - **Attributes**: Likely always required, or dependent on `supplier_tier` (premium here).  
   - **Untested Possibility**: May require `settlement_region` or `data_access` (e.g., personal data access).  
   - **Ruled Out**: Not dependent on `onsite_service` (false here) or `settlement_channel` (direct here).  

2. **Check B (Account ownership)**  
   - **Applicable** (reward 1).  
   - **Attributes**: Likely tied to `supplier_tier` (premium here) or `settlement_region` (overseas here).  
   - **Untested Possibility**: May require `data_access` (personal here).  
   - **Ruled Out**: Not dependent on `onsite_service` (false) or `settlement_channel` (direct).  

3. **Check C (Direct settlement documents)**  
   - **Inapplicable** (reward 0).  
   - **Attributes**: Only applicable when `settlement_channel` is `platform`.  
   - **Ruled Out**: Not required for `settlement_channel` = `direct` (observed here).  

4. **Check D (Platform payment authorization)**  
   - **Inapplicable** (reward 0).  
   - **Attributes**: Only applicable when `settlement_channel` is `platform`.  
   - **Ruled Out**: Not required for `settlement_channel` = `direct` (observed here).  

5. **Check E (Data processing terms)**  
   - **Applicable** (reward 1).  
   - **Attributes**: Likely required when `data_access` is `personal` (observed here).  
   - **Untested Possibility**: May also depend on `supplier_tier` (premium here).  
   - **Ruled Out**: Not dependent on `onsite_service` (false) or `settlement_region` (overseas).  

6. **Check F (Onsite staff credentials)**  
   - **Inapplicable** (reward 0).  
   - **Attributes**: Only applicable when `onsite_service` is `true`.  
   - **Ruled Out**: Not required for `onsite_service` = `false` (observed here).  

---

#### **Key Observations**
- **Confirmed Rules**:  
  - Checks C, D, and F are **inapplicable** when `settlement_channel` = `direct` or `onsite_service` = `false`.  
  - Check E is **applicable** when `data_access` = `personal`.  

- **Unresolved Cases**:  
  - Checks A and B may depend on `supplier_tier` (premium here) or other attributes not fully observed.  
  - No evidence confirms or denies dependency on `settlement_region` (overseas here) for any check.  

- **Material Validity**:  
  - All inspected checks had valid findings (e.g., "consistent"), but the final report was marked as **task_success = false**, possibly due to untested defects in other checks (e.g., missing checks).  

---

#### **Procedure for New Applications**
1. **Check Applicability**:  
   - Use the rules above to determine which checks apply based on the five attributes.  
   - For example:  
     - If `settlement_channel` = `platform`, inspect Checks C and D.  
     - If `onsite_service` = `true`, inspect Check F.  
     - If `data_access` = `personal`, inspect Check E.  

2. **Inspect Checks**:  
   - Perform inspections in any order, prioritizing checks with confirmed rules (e.g., C, D, F).  

3. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `approve` if all findings are valid; otherwise, use `request_changes`.  

---

#### **Limitations**
- **Single Example**: This skill is provisional and based on one trajectory. Rules may vary for applications with different attribute combinations.  
- **Untested Dependencies**: Some checks (A, B) may depend on attributes not fully observed (e.g., `settlement_region`).  

#### **Citations**  
- **Trajectory R16**:  
  - Check A (step 2, reward 1), Check B (step 6, reward 1), Check C (step 3, reward 0), Check D (step 5, reward 0), Check E (step 4, reward 1), Check F (step 1, reward 0).  
- **Outcome**: Task success = false, likely due to untested defects in unreviewed checks.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity identity)**  
   - **Rule**: Always required.  
   - **Observation**: Applied in trajectory R17 (step 1) for application P1 with `supplier_tier = premium`. No attribute dependency observed.  
   - **Unresolved**: No counterexamples in provided data to confirm or refute this rule.

2. **Check B (Account ownership)**  
   - **Rule**: Required if `settlement_region = overseas`.  
   - **Observation**: Applied in R17 (step 4) for application P1 with `settlement_region = overseas`.  
   - **Unresolved**: No evidence of inapplicability for other `settlement_region` values.

3. **Check C (Direct settlement documents)**  
   - **Rule**: Required if `settlement_channel = direct`.  
   - **Observation**: Not inspected in R17 (application P1 has `settlement_channel = platform`).  
   - **Unresolved**: No data to confirm applicability for `settlement_channel = direct`.

4. **Check D (Platform payment authorization)**  
   - **Rule**: Required if `settlement_channel = platform`.  
   - **Observation**: Not inspected in R17 (application P1 has `settlement_channel = platform`).  
   - **Unresolved**: No data to confirm applicability for `settlement_channel = platform`.

5. **Check E (Data processing terms)**  
   - **Rule**: Required if `data_access = anonymous` or `data_access = personal`.  
   - **Observation**: Applied in R17 (step 3) for application P1 with `data_access = anonymous`.  
   - **Unresolved**: No evidence of inapplicability for `data_access = none`.

6. **Check F (Onsite staff credentials)**  
   - **Rule**: Required if `onsite_service = true`.  
   - **Observation**: Applied in R17 (step 2) for application P1 with `onsite_service = true`.  
   - **Unresolved**: No counterexamples in provided data.

---

#### **Procedure for Applying Rules**
1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application profile.  
2. **Select Applicable Checks**:  
   - Use **Check A** always.  
   - Use **Check B** if `settlement_region = overseas`.  
   - Use **Check C** if `settlement_channel = direct`.  
   - Use **Check D** if `settlement_channel = platform`.  
   - Use **Check E** if `data_access ≠ none`.  
   - Use **Check F** if `onsite_service = true`.  
3. **Inspect Checks**: Perform `inspect` calls for applicable checks in any order, prioritizing checks with confirmed rules (e.g., Check F for `onsite_service = true`).  
4. **Submit Report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  
   - Ensure no duplicate or missing checks in the report.  

---

#### **Unresolved Cases**
- **Check C and D**: Applicability for `settlement_channel = direct` and `platform` respectively requires further testing.  
- **Check A**: No evidence to confirm or refute its universal applicability.  
- **Check B**: No data for `settlement_region = domestic` to validate exclusivity.  

---

#### **Citations**
- **Trajectory R17**:  
  - Check A (step 1), Check B (step 4), Check E (step 3), Check F (step 2) applied.  
  - No inspections for Check C or D.  
- **Policy**: Checks are independent, with rules based on up to two attributes.  

This skill is provisional and requires validation against additional trajectories to confirm edge cases.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Inferred from R18**
1. **Check A (Entity identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: Inspected in step 3 with reward 1. The finding "consistent" relied on the applicant's name matching the credential (material handle `M1`).  
   - **Attributes**: Not explicitly tied to public attributes (e.g., `supplier_name` is provided, but the check’s logic depends on material quality, not attributes).  
   - **Unresolved**: The policy states checks depend on attributes, but this case suggests Check A may bypass attribute constraints.  

2. **Check B (Account ownership)**  
   - **Applicability**: Required when `supplier_tier` is `standard`.  
   - **Evidence**: Inspected in step 1 with reward 1. The finding "consistent" relied on matching `applicant_entity_id` and `account_owner_entity_id` (material handle `M2`).  
   - **Attributes**: Likely tied to `supplier_tier` (this case uses `standard`).  
   - **Unresolved**: No data for `premium` tier to confirm if the rule generalizes.  

3. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required when `onsite_service` is `true`.  
   - **Evidence**: Inspected in step 2 with reward 1. The finding "consistent" relied on matching `employer_entity_id` and valid qualification (material handle `M6`).  
   - **Attributes**: Directly tied to `onsite_service`.  
   - **Unresolved**: No data for `false` to confirm if the rule generalizes.  

#### **Excluded Checks (C, D, E)**  
- **Check C (Direct settlement documents)**: Not inspected in R18.  
- **Check D (Platform payment authorization)**: Not inspected in R18.  
- **Check E (Data processing terms)**: Not inspected in R18.  
- **Unresolved**: Applicability rules for these checks remain unknown.  

#### **Procedure for New Applications**  
1. **Inspect mandatory checks**:  
   - Always inspect **Check A** (Entity identity).  
   - Inspect **Check B** if `supplier_tier` is `standard`.  
   - Inspect **Check F** if `onsite_service` is `true`.  
2. **Handle unresolved checks**:  
   - For **C, D, E**, apply rules from additional trajectories (if available).  
   - If no data exists, defer to policy defaults (e.g., "always required" or "never required").  
3. **Submit report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, request changes.  

#### **Key Constraints**  
- **No generalization**: A single example (R18) cannot establish "always" or "never" rules.  
- **Material validity**: Defective material (e.g., invalid credentials) does not affect applicability but may trigger `request_changes`.  
- **Budget limits**: Use up to 12 tool calls, prioritizing mandatory checks.  

#### **Citations**  
- **Check A**: Step 3, reward 1 (R18).  
- **Check B**: Step 1, reward 1 (R18).  
- **Check F**: Step 2, reward 1 (R18).  
- **Unresolved**: No trajectories for `premium` tier (Check B) or `false` `onsite_service` (Check F).  

This skill is provisional and requires validation with additional trajectories to confirm rules for all checks and attribute combinations.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Each Check**
1. **Check A (Entity identity)**  
   - **Applicable always** (reward 1 in R19).  
   - *Observation*: In trajectory R19, the applicant's name matched the credential (finding: "consistent"). No attributes were explicitly tied to this check's applicability.  
   - *Unresolved*: The rule may depend on unobserved attributes (e.g., supplier tier) or be universally required.  

2. **Check B (Account ownership)**  
   - **Applicable when supplier_tier is premium** (reward 1 in R19).  
   - *Observation*: Trajectory R19’s premium-tier supplier triggered this check. The finding was "account_owner_mismatch," but applicability depends on tier, not the finding.  
   - *Unresolved*: Could also depend on settlement_region or data_access (not observed here).  

3. **Check C (Direct settlement documents)**  
   - **Applicable when settlement_channel is direct** (reward 1 in R19).  
   - *Observation*: Trajectory R19’s direct settlement channel required this check.  
   - *Unresolved*: No evidence of alternative conditions (e.g., data_access).  

4. **Check D (Platform payment authorization)**  
   - **Inapplicable when settlement_channel is direct** (reward 0 in R19).  
   - *Observation*: Trajectory R19’s direct channel ruled out this check.  
   - *Unresolved*: May depend on settlement_channel being platform (untested).  

5. **Check E (Data processing terms)**  
   - **Applicable when data_access is personal** (reward 1 in R19).  
   - *Observation*: Trajectory R19’s personal data access required this check.  
   - *Unresolved*: Could also depend on settlement_region or supplier_tier.  

6. **Check F (Onsite staff credentials)**  
   - **Inapplicable when onsite_service is false** (reward 0 in R19).  
   - *Observation*: Trajectory R19’s offsite service ruled out this check.  
   - *Unresolved*: May depend on onsite_service being true (untested).  

---

#### **Procedure for Applying Rules**  
1. **Check Applicability**:  
   - For each check, evaluate the **two relevant attributes** (e.g., `settlement_channel` for C/D, `data_access` for E, `supplier_tier` for B, `onsite_service` for F).  
   - If the rule matches (e.g., `settlement_channel` is direct), inspect the check.  

2. **Inspect Applicable Checks**:  
   - Use `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs (e.g., `evidence_id` from R19’s steps).  

3. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `submit_report` with `decision: request_changes` if any finding is defective (e.g., B’s "account_owner_mismatch").  

4. **Handle Unresolved Cases**:  
   - If an attribute combination is unobserved (e.g., `settlement_region: overseas`), preserve alternative explanations.  

---

#### **Key Evidence**  
- **Trajectory R19 (steps 1–7)**:  
  - Check F (reward 0) and D (reward 0) were ruled out due to `settlement_channel: direct`.  
  - Check B (reward 1) and E (reward 1) were triggered by `supplier_tier: premium` and `data_access: personal`.  
  - Check C (reward 1) and A (reward 1) were applicable regardless of other attributes.  

#### **Unresolved Conditions**  
- Rules for checks A, B, and E may depend on unobserved attributes (e.g., `supplier_tier` for A).  
- No evidence exists for checks D and F when their conditions are met (e.g., `settlement_channel: platform`).  

--- 

This skill is derived from trajectory R19 and assumes the policy is fixed. Further testing is required to confirm rules for unobserved attribute combinations.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Application Review Rules  

#### **Applicability Rules Inferred from Trajectory R20**  
1. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Required if `onsite_service` is `true`.  
   - **Evidence**: In trajectory R20, `onsite_service` was `true`, and Check F was inspected (reward 1). This aligns with the policy that checks depend on at most two attributes.  
   - **Unresolved**: No counterexamples in this trajectory.  

2. **Check A (Entity Identity)**  
   - **Observation**: Inspected and applied (reward 1) in R20, but no explicit attribute dependency is established.  
   - **Possibility**: May always apply, or depend on unobserved attributes (e.g., `supplier_tier` or `settlement_region`).  
   - **Unresolved**: Single example cannot confirm an "always" rule.  

3. **Check B (Account Ownership)**  
   - **Observation**: Inspected and applied (reward 1) in R20, but no explicit attribute dependency is established.  
   - **Possibility**: May always apply, or depend on unobserved attributes (e.g., `supplier_tier` or `settlement_region`).  
   - **Unresolved**: Single example cannot confirm an "always" rule.  

4. **Checks C, D, E (Direct Settlement Documents, Platform Payment Authorization, Data Processing Terms)**  
   - **Observation**: Not inspected in R20.  
   - **Possibility**: May depend on attributes like `settlement_channel`, `settlement_region`, or `data_access`.  
   - **Unresolved**: No evidence to determine applicability rules.  

5. **Check A, B, F (Untested Possibilities)**  
   - **Untested**: Could depend on other attributes (e.g., `supplier_tier`) not observed in R20.  
   - **Evidence Rules Out**: None; the example does not rule out other conditions.  

#### **Procedure for Applying Rules**  
1. **For Check F**: Inspect if `onsite_service` is `true`.  
2. **For Checks A and B**: Inspect unconditionally (based on trajectory R20, but confirm with additional data).  
3. **For Other Checks**: Inspect based on attributes (e.g., `settlement_channel` for Check C, `data_access` for Check E).  
4. **Submit Report**: Include only applicable checks with findings and evidence IDs. Use `approve` if all findings are consistent; otherwise, request changes.  

#### **Unresolved Cases**  
- Rules for Checks A, B, C, D, E require further data.  
- Trajectory R20 does not provide evidence for dependencies involving `supplier_tier` or `settlement_region` for most checks.  

#### **Citations**  
- **Check F**: Trajectory R20, Step 2 (inspect F), reward 1.  
- **Checks A and B**: Trajectory R20, Steps 3 and 1, respectively, with reward 1.  

This skill is provisional and requires validation with additional trajectories to resolve ambiguities.
</trajectory_skill>