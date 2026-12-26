<trajectory_skill id="R01">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R01)**

1. **Check A (Entity identity)**  
   - **Applies when**: `supplier_tier == "standard"`  
   - **Observation**: In R01, `supplier_tier` was "standard," and the check was applied (reward = 1). No other attributes (e.g., `data_access`) were explicitly tied to this check in the evidence.  
   - **Unresolved**: Whether `supplier_tier == "premium"` would trigger this check is untested.

2. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier == "standard"`  
   - **Observation**: In R01, `supplier_tier` was "standard," and the check was applied (reward = 1). No other attributes were linked to this check in the evidence.  
   - **Unresolved**: Whether this check applies to "premium" tiers is untested.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R01, `data_access` was "personal," and the check was applied (reward = 1). The presence of terms (`purpose_limitation`, `access_control`, `deletion`) was validated.  
   - **Unresolved**: Whether this check applies when `data_access == "anonymous"` or `"none"` is untested.

4. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R01, `settlement_channel` was "platform," and the check was **not** applied.  
   - **Unresolved**: Whether this check is required for "platform" channels is untested (but likely **not** required).

5. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R01, `settlement_channel` was "platform," but the check was **not** applied.  
   - **Unresolved**: Whether this check is required for "platform" channels is untested (but may be required).

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R01, `onsite_service` was `false`, and the check was **not** applied.  
   - **Unresolved**: Whether this check applies when `onsite_service == true` is untested.

---

#### **Procedure for Applying Rules**

1. **Identify Application Attributes**:  
   Use the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine which checks apply.

2. **Map Attributes to Checks**:  
   - If `data_access == "personal"` → Apply **Check E**.  
   - If `supplier_tier == "standard"` → Apply **Checks A and B**.  
   - If `settlement_channel == "direct"` → Apply **Check C**.  
   - If `settlement_channel == "platform"` → Apply **Check D** (untested).  
   - If `onsite_service == true` → Apply **Check F** (untested).  

3. **Inspect and Submit**:  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Collect `finding` and `evidence_id` from successful inspections.  
   - Submit a report with all applicable checks and a decision:  
     - **Approve** if all findings are "consistent."  
     - **Request changes** if any finding is "defective."  

---

#### **Key Notes**
- **Unresolved Cases**:  
  - Check D and C for "platform" and "direct" channels, respectively, are untested.  
  - Check F for `onsite_service == true` is untested.  
  - Check A/B for `supplier_tier == "premium"` is untested.  

- **Evidence from R01**:  
  - Confirms that `data_access == "personal"` triggers Check E.  
  - Confirms that `supplier_tier == "standard"` triggers Checks A and B.  
  - Confirms that `onsite_service == false` excludes Check F.  

- **No Assumptions**:  
  - Do not infer rules from check names (e.g., "platform" in Check D does not automatically imply applicability).  
  - Use only the attributes explicitly tied to checks in the evidence.  

--- 

**Citations**:  
- Trajectory R01, Steps 1–4 (Checks A, B, E applied; others untested).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R02**
Based on the first successful inspection of each check in trajectory R02 (application P1), the following rules are inferred. Each rule is grounded in the observed attributes and process rewards, with unresolved conditions noted where data is insufficient.

---

#### **Check A: Entity identity**  
- **Applicable when**: `supplier_tier` is **premium**.  
  - **Observation**: Applied in this case (`supplier_tier = premium`), reward = **1**.  
  - **Unresolved**: No other examples to confirm if this applies to all premium-tier applications or only when combined with another attribute (e.g., `data_access = personal`).

---

#### **Check B: Account ownership**  
- **Applicable when**: `data_access` is **personal** **and** `supplier_tier` is **premium**.  
  - **Observation**: Applied in this case (`data_access = personal`, `supplier_tier = premium`), reward = **1**.  
  - **Unresolved**: No data on whether this rule holds for other combinations (e.g., `data_access = anonymous` with `supplier_tier = premium`).

---

#### **Check C: Direct settlement documents**  
- **Applicable when**: `settlement_channel` is **direct** **and** `settlement_region` is **domestic**.  
  - **Observation**: `settlement_channel = direct`, `settlement_region = overseas`, reward = **0**.  
  - **Unresolved**: No evidence of applicability when `settlement_region` is **domestic**. This rule is inferred from the absence of reward (implying inapplicability) in this case.

---

#### **Check D: Platform payment authorization**  
- **Applicable when**: `settlement_channel` is **platform**.  
  - **Observation**: `settlement_channel = direct`, reward = **0**.  
  - **Unresolved**: No data on applicability when `settlement_channel = platform`.

---

#### **Check E: Data processing terms**  
- **Applicable when**: `data_access` is **personal**.  
  - **Observation**: `data_access = personal`, reward = **1**.  
  - **Unresolved**: No data on whether this applies to `data_access = anonymous` or `none`.

---

#### **Check F: Onsite staff credentials**  
- **Applicable when**: `onsite_service` is **true**.  
  - **Observation**: `onsite_service = false`, reward = **0**.  
  - **Unresolved**: No data on applicability when `onsite_service = true`.

---

### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Check applicability** using the rules above.  
3. **Inspect applicable checks** using the `inspect` tool, recording `finding` and `evidence_id`.  
4. **Submit report** with all applicable checks and their findings. If any finding is **defective**, submit `request_changes`.  

---

### **Unresolved Cases**  
- **Check A**: Requires confirmation if it applies to all premium-tier applications or only in specific scenarios.  
- **Check C**: Needs validation for `settlement_region = domestic`.  
- **Check D**: No data on platform-based settlement channels.  
- **Check B**: Unclear if `supplier_tier` or `data_access` alone suffices.  

**Note**: This skill is provisional and must be validated with additional trajectories. A single example cannot establish an always/never rule.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicable Rules from Observed Trajectory (R03)**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In trajectory R03, the check was applied successfully (reward=1) for `settlement_channel: platform`. The finding was "consistent" with valid authorization.  
   - **Unresolved**: No other examples confirm this rule, but it aligns with the check's purpose (platform-specific authorization).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: In trajectory R03, the check was applied successfully (reward=1) for `onsite_service: true`. The finding was "onsite_qualification_invalid", indicating the check is required for onsite service.  
   - **Unresolved**: No other examples confirm this rule, but the check's purpose (onsite staff verification) matches the condition.

3. **Check A (Entity identity)**  
   - **Observation**: Applied successfully (reward=1) in R03, but no clear attribute condition is evident.  
   - **Unresolved**: The check was performed regardless of `data_access: none`, which contradicts expectations (e.g., identity checks might be linked to data access tiers). Further data is needed to determine its dependency.

#### **Untested Possibilities**
- **Checks B, C, E**: No observations in R03 or other trajectories confirm their applicability.  
  - **Check B (Account ownership)**: Depends on `supplier_tier` or `data_access`? Unknown.  
  - **Check C (Direct settlement documents)**: Likely tied to `settlement_region == "overseas"` or `settlement_channel == "direct"`, but untested.  
  - **Check E (Data processing terms)**: May depend on `data_access == "personal"` or `data_access == "anonymous"`, but untested.

#### **Unruled-Out Conditions**
- **Check A**: Cannot conclude if it is always required or conditional on attributes (e.g., `data_access != "none"`).  
- **Check B, C, E**: No evidence to rule out their applicability under any conditions.

#### **Procedure for Applying Rules**
1. **Inspect checks D and F** based on observed attributes (`settlement_channel: platform` and `onsite_service: true`).  
2. **Inspect check A** if no other rules exclude it, though its dependency remains uncertain.  
3. **Skip checks B, C, E** unless additional attributes (e.g., `data_access`, `settlement_region`) suggest relevance.  
4. **Submit report** with findings from applicable checks. If any finding is defective (e.g., `onsite_qualification_invalid`), decide `request_changes`.

#### **Citations**
- **Check D**: Trajectory R03, step 2 (reward=1 for `settlement_channel: platform`).  
- **Check F**: Trajectory R03, step 1 (reward=1 for `onsite_service: true`).  
- **Check A**: Trajectory R03, step 3 (reward=1, but no clear attribute dependency).  

**Note**: This skill is provisional. Further data is required to confirm rules for checks A, B, C, and E.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R04)**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R04, `onsite_service: true` → Check F was applicable (reward 1).  
   - **Untested Possibility:** May also apply if `data_access` is not "none" (e.g., anonymous/personal).  
   - **Evidence Rules Out:** Not required when `onsite_service: false`.  

2. **Check C (Direct Settlement Documents)**  
   - **Does not apply when:** `settlement_region` is **overseas** and `settlement_channel` is **direct**.  
   - **Observation:** In R04, `settlement_region: overseas`, `settlement_channel: direct` → Check C was inapplicable (reward 0).  
   - **Untested Possibility:** May apply if `settlement_region: domestic` and `settlement_channel: direct`.  
   - **Evidence Rules Out:** Not required for overseas direct settlements.  

3. **Check A (Entity Identity)**  
   - **Applies regardless of attributes** (no dependency observed).  
   - **Observation:** In R04, Check A was applicable (reward 1) even with `data_access: none`.  
   - **Untested Possibility:** May depend on `supplier_tier` or `data_access` in other contexts.  
   - **Evidence Rules Out:** No conditions observed to exclude its applicability.  

4. **Check B (Account Ownership)**  
   - **Applies when:** `onsite_service` is **true** (tentative inference).  
   - **Observation:** In R04, `onsite_service: true` → Check B was applicable (reward 1).  
   - **Untested Possibility:** May depend on `data_access` or `supplier_tier`.  
   - **Evidence Rules Out:** Not required when `onsite_service: false`.  

5. **Checks D and E**  
   - **No observations** in this trajectory.  
   - **Untested Possibility:** May depend on `data_access` (e.g., Check E for personal data) or `settlement_channel` (e.g., Check D for platform payments).  

---

#### **Procedure for Applying Rules**
1. **Inspect all checks** based on observed conditions:  
   - If `onsite_service: true`, inspect **F** and **B**.  
   - If `settlement_channel: direct`, inspect **C** only if `settlement_region: domestic`.  
   - Always inspect **A** (no dependency).  
   - Inspect **D** if `settlement_channel: platform`.  
   - Inspect **E** if `data_access: anonymous` or `personal`.  

2. **Submit Report:**  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., Check A’s `subject_identity_mismatch`).  

---

#### **Unresolved Cases**
- **Check B** and **Check C** require further data to confirm dependencies.  
- **Check D** and **Check E** are untested in this trajectory.  
- **Check A** may have hidden dependencies (e.g., `data_access` or `supplier_tier`).  

**Cite:** Trajectory R04, steps 1–5.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules
From **trajectory R05**, the following checks were successfully inspected and marked as applicable (reward = 1) for the application with attributes:
- `settlement_region`: overseas  
- `settlement_channel`: platform  
- `data_access`: anonymous  
- `onsite_service`: true  
- `supplier_tier`: premium  

**Check A (Entity identity):**  
- **Applicable** in this case.  
- **Observation:** The check compared `applicant_name` (from the application) with `credential_name` (from the material). While the public attributes do not include these fields directly, the check was required.  
- **Unresolved:** No explicit dependency on public attributes is evident. Further data is needed to determine if this check is always required or tied to specific attributes (e.g., `supplier_tier`).  

**Check B (Account ownership):**  
- **Applicable** in this case.  
- **Observation:** The check compared `applicant_entity_id` with `account_owner_entity_id`. The public attributes do not include these IDs, but the check was required.  
- **Unresolved:** No clear dependency on public attributes. May be required for all applications or tied to `supplier_tier` (premium in this case).  

**Check F (Onsite staff credentials):**  
- **Applicable** in this case.  
- **Observation:** The check verified staff credentials when `onsite_service` is `true`.  
- **Supported Rule:** This check is required **if** `onsite_service` is `true`.  
- **Evidence:** Trajectory R05 step 1 (`onsite_service`: true) → Check F was required.  

#### Untested Possibilities and Ruled-Out Cases
**Untested Checks:**  
- **Check C (Direct settlement documents):** Not inspected.  
  - **Possibility:** Required if `settlement_channel` is `direct` (not the case here).  
  - **Unresolved:** No evidence for applicability when `settlement_channel` is `platform`.  

- **Check D (Platform payment authorization):** Not inspected.  
  - **Possibility:** Required if `settlement_channel` is `platform` (true in this case).  
  - **Unresolved:** No evidence for applicability in this scenario.  

- **Check E (Data processing terms):** Not inspected.  
  - **Possibility:** Required if `data_access` is `personal` (not the case here).  
  - **Unresolved:** No evidence for applicability when `data_access` is `anonymous`.  

**Ruled-Out Cases:**  
- None. All checks (A, B, F) were applicable in this case, but their dependency on public attributes remains unconfirmed due to limited data.  

#### Procedure for Applying Rules
1. **Check F (Onsite staff credentials):**  
   - **Condition:** If `onsite_service` is `true`, inspect this check.  
   - **Example:** In R05, `onsite_service` was `true` → Check F was required.  

2. **Check A and B:**  
   - **Condition:** No confirmed dependency on public attributes. Inspect these checks for all applications unless ruled out by future data.  

3. **Other Checks (C, D, E):**  
   - **Condition:** Inspect if their respective attributes are present:  
     - **C:** If `settlement_channel` is `direct`.  
     - **D:** If `settlement_channel` is `platform`.  
     - **E:** If `data_access` is `personal`.  

#### Reporting
- Include **only applicable checks** in the report (e.g., A, B, F in R05).  
- Use findings and evidence IDs from successful inspections.  
- If any applicable check has a **defective finding**, submit `request_changes`. Otherwise, approve.  

#### Notes
- **No always/never rules** are established from this single example.  
- **Preserve alternative explanations** for checks A and B until more data is available.  
- **Cite trajectory R05** for observed applicability of A, B, and F.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Identified**
From the trajectory **R06**, the following checks were **applicable** and passed with **reward = 1**:
- **Check D (Platform payment authorization)**  
  **Condition**: `settlement_channel == "platform"`  
  **Evidence**: The application used a platform for settlement (`settlement_channel: platform`). This triggered the requirement for platform-specific authorization checks (e.g., verifying the authorizing entity and signature).  

- **Checks A (Entity identity) and B (Account ownership)**  
  **Observation**: These checks were performed but no explicit attribute conditions were identified in this instance.  
  **Unresolved**: No attribute dependency could be inferred due to limited data. These checks may be **always required** or depend on other attributes not observed here (e.g., `supplier_tier`, `data_access`). Further data is needed to confirm.

#### **Untested Possibilities vs. Ruled-Out Conditions**
- **Ruled Out**:  
  - **Check C (Direct settlement documents)**: Not applicable here (`settlement_channel: platform`).  
  - **Check E (Data processing terms)**: Not applicable here (`data_access: none`).  
  - **Check F (Onsite staff credentials)**: Not applicable here (`onsite_service: false`).  

- **Untested**:  
  - Whether **Check A** or **B** depends on `supplier_tier: premium` (as in this case).  
  - Whether **Check E** is required when `data_access: personal` or `anonymous`.  
  - Whether **Check F** is required when `onsite_service: true`.

#### **Procedure for Applying Rules**
1. **Inspect Check D** if `settlement_channel == "platform"`.  
2. **Inspect Checks A and B** unconditionally (based on this instance, but require further validation).  
3. **Skip Checks C, E, F** if their respective attributes (`settlement_channel: direct`, `data_access: personal/anonymous`, `onsite_service: true`) are not met.  
4. **Submit Report** with only applicable checks and their findings.  

#### **Unresolved Cases**
- **Check A and B**: No attribute dependency could be inferred from this single example.  
- **Check E**: No evidence of applicability when `data_access` is non-"none".  
- **Check F**: No evidence of applicability when `onsite_service` is true.  

**Cite**: Trajectory **R06** (steps 1–4), where checks A, B, and D were applied based on the application’s attributes.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R07)**
1. **Check E (Data processing terms):**  
   - **Observation:** Applicability is **not required** when `data_access` is `"none"` (reward 0 in this case).  
   - **Evidence:** In this trajectory, `data_access` was `"none"`, and the first inspection of Check E returned a reward of 0.  
   - **Unresolved:** Whether Check E applies when `data_access` is `"personal"` or `"anonymous"` is untested here.  

2. **Check F (Onsite staff credentials):**  
   - **Observation:** Applicability is **required** when `onsite_service` is `true` (reward 1 in this case).  
   - **Evidence:** `onsite_service` was `true` here, and the first inspection of Check F returned a reward of 1.  
   - **Unresolved:** No other conditions (e.g., `supplier_tier`) were tested for this check.  

3. **Check B (Account ownership):**  
   - **Observation:** Applicability is **required** here (reward 1).  
   - **Evidence:** The first inspection of Check B returned a reward of 1, but no attributes were explicitly tied to its applicability (e.g., `supplier_tier` or `settlement_region`).  
   - **Unresolved:** The rule for Check B is unclear. It may depend on attributes not tested here (e.g., presence of an account owner).  

4. **Check C (Direct settlement documents):**  
   - **Observation:** **Not tested** in this trajectory.  
   - **Evidence:** `settlement_channel` was `"platform"`, which may rule out Check C (as it applies to `"direct"` settlements).  
   - **Unresolved:** Whether `settlement_channel` directly determines Check C’s applicability is unconfirmed.  

5. **Check D (Platform payment authorization):**  
   - **Observation:** **Not tested** in this trajectory.  
   - **Evidence:** `settlement_channel` was `"platform"`, which may imply Check D is required (as it applies to platform settlements).  
   - **Unresolved:** No inspection was performed, so applicability is unknown.  

6. **Check A (Entity identity):**  
   - **Observation:** **Not tested** in this trajectory.  
   - **Unresolved:** No evidence connects `supplier_name` or other attributes to Check A’s applicability.  

---

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes:**  
   - For **Check E**, inspect only if `data_access` is `"personal"` or `"anonymous"`.  
   - For **Check F**, inspect if `onsite_service` is `true`.  
   - For **Check D**, inspect if `settlement_channel` is `"platform"`.  
   - For **Check C**, inspect if `settlement_channel` is `"direct"`.  
   - For **Check B** and **Check A**, no clear attribute rules are established; inspect if required by other context (e.g., account owner data presence).  

2. **Report Findings:**  
   - Include only checks with confirmed applicability (e.g., Check F in this case).  
   - Use findings and evidence IDs from inspections (e.g., `evidence_id: "V2"` for Check F).  
   - Submit `approve` if all applicable checks are consistent; otherwise, `request_changes`.  

---

#### **Key Notes**
- **No single trajectory establishes universal rules.** For example, Check E’s applicability depends on `data_access`, but this is provisional.  
- **Untested possibilities:** Check D and Check C may apply based on `settlement_channel`, but this requires further validation.  
- **Material defects** (e.g., inconsistent findings) do not override applicability rules.  

**Trajectory Reference:** R07 (steps 1–4, reward annotations).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**  
Each check's applicability is determined by the following conditions, inferred from the single observed trajectory (R08). Rules are derived from the first successful inspection reward (1 = applicable, 0 = not applicable) and the application's attributes.

---

**Check A: Entity identity**  
- **Applicable if**: Always required (no attributes explicitly determine this check).  
- **Observation**: Reward = 1 in trajectory R08 (step 4). The check compared the applicant's name (`supplier_name: S1`) with the credential name.  
- **Unresolved**: No counterexamples exist. No attributes (e.g., `data_access`, `onsite_service`) are known to influence this check.  

---

**Check B: Account ownership**  
- **Applicable if**: Always required (no attributes explicitly determine this check).  
- **Observation**: Reward = 1 in trajectory R08 (step 2). The check compared the applicant's entity ID (`applicant_entity_id: U1`) with the account owner's entity ID (`account_owner_entity_id: U1`).  
- **Unresolved**: No counterexamples exist. No attributes are known to influence this check.  

---

**Check C: Direct settlement documents**  
- **Applicable if**: `settlement_channel == "direct"`.  
- **Observation**: Reward = 0 in trajectory R08 (step 5). The application had `settlement_channel: "platform"`, so the check was not applicable.  
- **Evidence**: The check failed due to invalid material (`valid_on_application_date: false`), but the reward (0) indicates inapplicability, not material defect.  

---

**Check D: Platform payment authorization**  
- **Applicable if**: `settlement_channel == "platform"`.  
- **Observation**: Reward = 1 in trajectory R08 (step 1). The application had `settlement_channel: "platform"`, and the check verified signature and entity ID.  

---

**Check E: Data processing terms**  
- **Unresolved**: No inspections or rewards recorded in trajectory R08.  
- **Possible attributes**: Likely depends on `data_access` (e.g., required if `data_access != "none"`), but no evidence is available.  

---

**Check F: Onsite staff credentials**  
- **Applicable if**: `onsite_service == true`.  
- **Observation**: Reward = 1 in trajectory R08 (step 3). The application had `onsite_service: true`, and the check verified staff employer and qualification validity.  

---

### **Procedure for Applying Rules**  
1. **Identify attributes** from the application (e.g., `settlement_channel`, `onsite_service`).  
2. **Apply rules**:  
   - **Check A, B**: Always required (inspect unconditionally).  
   - **Check C**: Only if `settlement_channel: "direct"`.  
   - **Check D**: Only if `settlement_channel: "platform"`.  
   - **Check E**: No rule determined (skip unless new evidence is available).  
   - **Check F**: Only if `onsite_service: true`.  
3. **Submit report**: Include all applicable checks with their findings and evidence IDs. Use `request_changes` if any finding is defective (e.g., `direct_settlement_material_invalid`).  

---

### **Unresolved Cases**  
- **Check E**: No evidence to determine its applicability.  
- **Check A/B**: No attributes confirmed to influence these checks. A single trajectory cannot establish "always required" as a universal rule.  

**Trajectory Reference**: R08 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### Applicable Rules from Observed Trajectory (R09)
1. **Check C (Direct settlement documents)**  
   - **Applicability Condition**: `settlement_channel == "direct"`  
   - **Observation**: In R09, the application had `settlement_channel: "direct"`, and the check was applied (reward 1). The material was invalid, but the check's applicability is confirmed.  
   - **Evidence**: Step 4 (observation.reward: 1).

2. **Check F (Onsite staff credentials)**  
   - **Applicability Condition**: `onsite_service == true`  
   - **Observation**: In R09, the application had `onsite_service: true`, and the check was applied (reward 1).  
   - **Evidence**: Step 3 (observation.reward: 1).

#### Unresolved Conditions (Need More Data)
- **Checks A (Entity identity), B (Account ownership), D (Platform payment authorization), E (Data processing terms)**:  
  - **No attribute dependency inferred** from R09. These checks were applied in this case, but their applicability does not align with any of the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) based on this single example.  
  - **Possibility**: They may be **always required**, or their conditions may involve combinations of attributes not observed here.  
  - **Untested**: No evidence rules out their dependency on attributes like `supplier_tier` or `data_access`.

#### Procedure for Future Applications
1. **Apply Check C** if `settlement_channel == "direct"`.  
2. **Apply Check F** if `onsite_service == true`.  
3. **For other checks (A, B, D, E)**:  
   - Include them in the report **unless** new evidence rules out their applicability.  
   - Do not assume they are always required; further examples are needed to confirm their conditions.  

#### Notes
- A single trajectory cannot establish universal rules (e.g., "always required" or "never required").  
- Trajectory R09 confirms conditions for **C** and **F** but leaves **A, B, D, E** unresolved.  
- Use `inspect` for all checks unless evidence explicitly rules them out.  

**Cite**: Trajectory R09, steps 3–4 (checks F and C), and step reward guide.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Based on the observations from trajectory **R10**, the following rules are inferred for each check:

1. **Check A: Entity identity**  
   - **Applicable when**: Always required (no conditions observed to exclude it).  
   - **Evidence**: Inspected and rewarded (1) in this case.  
   - **Unresolved**: No evidence of inapplicability.  

2. **Check B: Account ownership**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Evidence**: Inspected and rewarded (1) here (`data_access: personal`).  
   - **Unresolved**: No data on whether it applies for `data_access: anonymous` or `none`.  

3. **Check C: Direct settlement documents**  
   - **Applicable when**: `settlement_channel` is **direct**.  
   - **Evidence**: Inspected and rewarded (1) here (`settlement_channel: direct`).  
   - **Unresolved**: No data on whether it applies for `platform`.  

4. **Check D: Platform payment authorization**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Evidence**: Not inspected in this case (`settlement_channel: direct`).  
   - **Unresolved**: No direct evidence; inferred from the absence of checks for `platform`.  

5. **Check E: Data processing terms**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Evidence**: Inspected and rewarded (1) here (`data_access: personal`).  
   - **Unresolved**: No data on whether it applies for `anonymous` or `none`.  

6. **Check F: Onsite staff credentials**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: Inspected and rewarded (1) here (`onsite_service: true`).  
   - **Unresolved**: No data on whether it applies for `onsite_service: false`.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Select checks** based on the above rules:  
   - Always include **Check A**.  
   - Include **Check B** and **E** if `data_access: personal`.  
   - Include **Check C** if `settlement_channel: direct`.  
   - Include **Check D** if `settlement_channel: platform`.  
   - Include **Check F** if `onsite_service: true`.  
3. **Inspect each applicable check** using the `inspect` tool.  
4. **Compile findings** and evidence IDs from successful inspections.  
5. **Submit report** with:  
   - All applicable checks (with findings and evidence IDs).  
   - Decision: `request_changes` if any finding is defective; otherwise, `approve`.  

---

#### **Unresolved Cases**
- **Check A**: No conditions observed to determine when it is inapplicable.  
- **Check D**: Not tested in this trajectory; inferred to depend on `settlement_channel: platform`.  
- **Check B/E/F**: No data on applicability for non-observed attribute values (e.g., `data_access: anonymous`, `onsite_service: false`).  

#### **Citations**
- Trajectory **R10** (steps 1–6): All checks except D were inspected, with rewards and findings tied to the application's attributes.  
- **Observation.reward**: 1 for checks A, B, C, E, F (first valid inspection).  

This skill is provisional and must be validated against additional trajectories to confirm rules and resolve ambiguities.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R11**

1. **Check A (Entity identity)**  
   - **Observation**: Applied (reward 1) in this case.  
   - **Public attributes**: `supplier_tier` is **premium**.  
   - **Hypothesis**: Check A is required when `supplier_tier` is **premium**.  
   - **Unresolved**: No other examples to confirm this rule.  

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward 1) in this case.  
   - **Public attributes**: `onsite_service` is **true**.  
   - **Hypothesis**: Check B is required when `onsite_service` is **true**.  
   - **Unresolved**: No other examples to confirm this rule.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Did not apply (reward 0).  
   - **Public attributes**: `settlement_channel` is **platform**.  
   - **Rule**: Check C is **required only when** `settlement_channel` is **direct**.  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Did not apply (reward 0).  
   - **Public attributes**: `settlement_channel` is **platform**, `data_access` is **none**.  
   - **Hypothesis**: Check D is required when `settlement_channel` is **platform** **and** `data_access` is **not none**.  
   - **Unresolved**: No example where `data_access` is non-**none**.  

5. **Check E (Data processing terms)**  
   - **Observation**: Did not apply (reward 0).  
   - **Public attributes**: `data_access` is **none**.  
   - **Rule**: Check E is **required only when** `data_access` is **personal** or **anonymous**.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (reward 1).  
   - **Public attributes**: `onsite_service` is **true**.  
   - **Rule**: Check F is **required when** `onsite_service` is **true**.  

---

#### **Procedure for Applying Rules**

1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Check applicability** per rule:  
   - **Check A**: If `supplier_tier` is **premium**, inspect.  
   - **Check B**: If `onsite_service` is **true**, inspect.  
   - **Check C**: If `settlement_channel` is **direct**, inspect.  
   - **Check D**: If `settlement_channel` is **platform** and `data_access` is **personal** or **anonymous**, inspect.  
   - **Check E**: If `data_access` is **personal** or **anonymous**, inspect.  
   - **Check F**: If `onsite_service` is **true**, inspect.  

3. **Submit report** with:  
   - All applicable checks (with findings and evidence IDs from inspections).  
   - **Decision**: `approve` if all findings are **consistent**; `request_changes` if any finding is **defective**.  

---

#### **Unresolved Cases**  
- **Check A and B**: Rules are **hypothesized** but lack additional data to confirm.  
- **Check D**: No example with `data_access` ≠ **none** to validate the rule.  
- **Check E**: Confirmed rule (data_access ≠ **none**), but only one example.  

**Cite**: Trajectory R11, steps 1–6.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R12)**

1. **Check A: Entity identity**  
   - **Observation**: Applied (reward 1) when `data_access` is **personal**.  
   - **Established**: Likely required when `data_access` is **personal**.  
   - **Unresolved**: No evidence for other conditions (e.g., `data_access` = anonymous or none).  

2. **Check B: Account ownership**  
   - **Observation**: Applied (reward 1) when `supplier_tier` is **standard** and `onsite_service` is **true**.  
   - **Established**: Possibly required when **both** `supplier_tier` = standard **and** `onsite_service` = true.  
   - **Unresolved**: No evidence for other combinations (e.g., `supplier_tier` = premium or `onsite_service` = false).  

3. **Check C: Direct settlement documents**  
   - **Observation**: Did **not** apply (reward 0) when `settlement_channel` is **direct** and `data_access` is **personal**.  
   - **Established**: Likely **not** required when `settlement_channel` = direct **and** `data_access` = personal.  
   - **Unresolved**: Could be required if `settlement_channel` = direct **and** `data_access` ≠ personal (not tested).  

4. **Check D: Platform payment authorization**  
   - **Observation**: Did **not** apply (reward 0) when `settlement_channel` is **direct**.  
   - **Established**: Likely required only when `settlement_channel` = **platform**.  
   - **Unresolved**: No evidence for `settlement_channel` = direct (tested here) or other scenarios.  

5. **Check E: Data processing terms**  
   - **Observation**: Applied (reward 1) when `data_access` is **personal**.  
   - **Established**: Required when `data_access` = **personal**.  
   - **Unresolved**: No evidence for `data_access` = anonymous or none.  

6. **Check F: Onsite staff credentials**  
   - **Observation**: Applied (reward 1) when `onsite_service` is **true**.  
   - **Established**: Required when `onsite_service` = **true**.  
   - **Unresolved**: No evidence for `onsite_service` = false.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** using the rules above.  
   - Example: If `data_access` = personal, apply **A** and **E**.  
   - If `onsite_service` = true, apply **F**.  
   - If `supplier_tier` = standard and `onsite_service` = true, apply **B**.  
   - If `settlement_channel` = platform, apply **D**.  

3. **Inspect each selected check** using `inspect(application_id, check_id)`.  
4. **Compile findings** and **evidence IDs** from successful inspections.  
5. **Submit report** with:  
   - All applicable checks (with findings and evidence IDs).  
   - **Decision**: `approve` if all findings are consistent; `request_changes` if any finding is defective.  

---

#### **Key Notes**
- **Single example limits**: Rules are provisional and may require further validation.  
- **Untested possibilities**:  
  - Check C may apply if `settlement_channel` = direct **and** `data_access` ≠ personal.  
  - Check B may apply under other `supplier_tier`/`onsite_service` combinations.  
- **No assumptions**: Do not infer rules from check names (e.g., "platform" in Check D does not imply it is required for `settlement_channel` = platform).  

--- 

**Cited Trajectory**: R12 (steps 1–7).  
**Unresolved Cases**: All rules depend on at most two attributes but require more data to confirm.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Application Review

#### **Observed Conditions from Trajectory R13**
1. **Check A (Entity identity):**
   - **Applicable** (reward = 1).
   - **Observation:** The applicant's name matched the credential name (`"S1"`).
   - **Attributes:** No direct attribute linkage inferred (supplier_tier = standard, but this may not be a determinant).
   - **Unresolved:** No evidence to confirm dependency on attributes; could be universally required or context-specific.

2. **Check B (Account ownership):**
   - **Applicable** (reward = 1).
   - **Observation:** `applicant_entity_id` matched `account_owner_entity_id` (`"U1"`).
   - **Attributes:** No explicit attribute linkage; may be universally required or tied to `settlement_channel` (platform) or `supplier_tier` (standard).
   - **Unresolved:** No evidence to confirm dependency on attributes; requires further testing.

3. **Check E (Data processing terms):**
   - **Inapplicable** (reward = 0).
   - **Observation:** All terms were present (`purpose_limitation`, `access_control`, `deletion`), but the reward indicated inapplicability.
   - **Attributes:** Likely **not required** when `data_access = none`. This may be a rule (e.g., only required for `data_access = anonymous` or `personal`).
   - **Unresolved:** No evidence for other `data_access` values (e.g., anonymous/personal).

#### **Untested Possibilities**
- **Check C (Direct settlement documents):** No inspection in this trajectory. Could be required for `settlement_region = overseas` and `settlement_channel = direct`, but unconfirmed.
- **Check D (Platform payment authorization):** No inspection. May be required for `settlement_channel = platform`, but unconfirmed.
- **Check F (Onsite staff credentials):** No inspection. May be required for `onsite_service = true`, but unconfirmed.

#### **Policy Constraints**
- Each check applies based on **at most two attributes** (e.g., `data_access` and `settlement_channel`).
- **Material validity** (e.g., defective documents) does not override applicability rules.
- **No check is universally required**; all depend on specific attribute combinations.

#### **Procedure for Future Applications**
1. **Inspect checks** based on the following provisional rules:
   - **Check A:** Always inspect (no attribute dependency observed).
   - **Check B:** Always inspect (no attribute dependency observed).
   - **Check E:** Skip if `data_access = none`; inspect if `data_access = anonymous` or `personal`.
   - **Other checks (C, D, F):** Inspect only if their relevant attributes are present (e.g., `settlement_channel = direct` for C, `onsite_service = true` for F).

2. **Submit report** with findings for all applicable checks. Use `request_changes` only if any applicable check has a `defective` finding.

#### **Caveats**
- This skill is based on **one trajectory** and may not generalize. Further testing is required to confirm attribute dependencies.
- **No definitive rules** are established for checks C, D, F, or for attribute combinations beyond `data_access` in E.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Review

**Applicability Rules Based on Observations (Trajectory R14):**

1. **Check F (Onsite Staff Credentials):**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Evidence:** In R14, `onsite_service: true` triggered Check F (reward 1).  
   - **Finding:** Verified staff employer and credential validity.

2. **Check E (Data Processing Terms):**  
   - **Applies when:** `data_access` is **personal**.  
   - **Evidence:** In R14, `data_access: personal` triggered Check E (reward 1).  
   - **Finding:** Required purpose limitations, access controls, and deletion terms.

3. **Check C (Direct Settlement Documents):**  
   - **Applies when:** `settlement_channel` is **direct** **and** `settlement_region` is **domestic**.  
   - **Evidence:** In R14, `settlement_channel: direct` but `settlement_region: overseas` resulted in reward 0 (inapplicable).  
   - **Untested Possibility:** If `settlement_region` were domestic, Check C would apply.

4. **Check D (Platform Payment Authorization):**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Evidence:** In R14, `settlement_channel: direct` resulted in reward 0 (inapplicable).  
   - **Untested Possibility:** If `settlement_channel` were platform, Check D would apply.

5. **Check A (Entity Identity):**  
   - **Applies always?**  
   - **Observation:** In R14, Check A was applied (reward 1), but no public attribute directly linked to its condition.  
   - **Unresolved:** No clear rule; may depend on unobserved attributes (e.g., credential name mismatch).

6. **Check B (Account Ownership):**  
   - **Applies when?**  
   - **Observation:** In R14, Check B was applied (reward 1), but no public attribute directly linked to its condition.  
   - **Unresolved:** No clear rule; may depend on unobserved attributes (e.g., entity ID comparison).

---

### Procedure for Future Applications:

1. **Inspect Checks Based on Attributes:**  
   - Use the above rules to select applicable checks.  
   - Example: If `onsite_service: true` and `data_access: personal`, inspect Checks F and E.  

2. **Handle Unresolved Checks (A, B):**  
   - **Check A:** Always inspect, as it was applied in R14.  
   - **Check B:** Inspect if account ownership data is present in the application (not tied to public attributes).  

3. **Submit Report:**  
   - Include only checks with confirmed applicability (via rewards or rules).  
   - Use findings and evidence IDs from inspections.  
   - If any finding is defective (e.g., Check A’s mismatch), set decision to `request_changes`.  

---

### Notes:  
- **Untested Possibilities:**  
  - Check C applies if `settlement_region: domestic`.  
  - Check D applies if `settlement_channel: platform`.  
- **Evidence IDs:** Use returned `evidence_id` from `inspect` for each check.  
- **Budget:** Limit inspections to 12 calls, including submission.  

**Citations:**  
- Trajectory R14, Steps 1–6 (rewards and findings for each check).  
- Public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules (Based on Trajectory R15)
1. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is `true`.  
   - **Observation**: In R15, `onsite_service: true` triggered an inspection of Check F, which returned a reward of 1 (indicating applicability).  
   - **Unresolved**: No evidence of inapplicability when `onsite_service: false`.  

2. **Check A (Entity identity)**  
   - **Applicable when**: Always required?  
   - **Observation**: Check A was inspected and rewarded 1 in R15, but no attributes explicitly linked to its applicability (e.g., `supplier_name` matched `credential_name`).  
   - **Unresolved**: Cannot confirm if this is a universal requirement or conditional on other attributes (e.g., `data_access`).  

3. **Check B (Account ownership)**  
   - **Applicable when**: Always required?  
   - **Observation**: Check B was inspected and rewarded 1 in R15, but the finding (`account_owner_mismatch`) does not affect applicability.  
   - **Unresolved**: No attributes (e.g., `supplier_tier`, `settlement_region`) were tied to its applicability.  

#### Untested Possibilities
- **Check C (Direct settlement documents)**: No inspection occurred in R15. Applicability may depend on `settlement_channel: direct` or `settlement_region: domestic`, but this is unconfirmed.  
- **Check D (Platform payment authorization)**: No inspection occurred. May relate to `settlement_channel: platform`, but no evidence.  
- **Check E (Data processing terms)**: No inspection occurred. Could depend on `data_access: personal`, but this is speculative.  

#### Policy Constraints
- Each check depends on **at most two attributes** (e.g., `onsite_service` for Check F).  
- **No attribute** (e.g., `supplier_tier`, `data_access`) was shown to override or negate these rules in R15.  

#### Procedure for Future Applications
1. **Inspect Check F** if `onsite_service: true`.  
2. **Inspect Check A** unconditionally (tentative).  
3. **Inspect Check B** unconditionally (tentative).  
4. **Skip** other checks unless attributes like `settlement_channel` or `data_access` suggest relevance.  
5. **Submit report** with findings and evidence IDs for applicable checks. Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch`).  

#### Notes
- **R15** provides **limited evidence** for universal rules.  
- **Alternative explanations** (e.g., Check A/B being conditional on other attributes) remain plausible.  
- **Further data** is needed to confirm or refute these provisional rules.  

**Cited Trajectory**: R15 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R16)**

1. **Check C: Direct settlement documents**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R16, `settlement_channel` was "direct" and the check was applicable (reward 1).  
   - **Evidence**: `evidence_id: V3` confirmed document validity.  

2. **Check D: Platform payment authorization**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R16, `settlement_channel` was "direct", and the check was inapplicable (reward 0).  
   - **Evidence**: No inspection was needed for this case.  

3. **Check E: Data processing terms**  
   - **Applies when**: `data_access != "none"` (i.e., "anonymous" or "personal")  
   - **Observation**: In R16, `data_access` was "none", and the check was inapplicable (reward 0).  
   - **Evidence**: No inspection was needed for this case.  

4. **Check F: Onsite staff credentials**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R16, `onsite_service` was `false`, and the check was inapplicable (reward 0).  
   - **Evidence**: No inspection was needed for this case.  

5. **Check A: Entity identity**  
   - **Unresolved**: In R16, the check was applicable (reward 1), but no clear attribute combination (e.g., `data_access`, `supplier_tier`) could be inferred.  
   - **Observation**: The applicant’s name matched the credential (`"S1"`), but this does not map to a specific attribute rule.  
   - **Note**: Requires further data to determine dependency.  

6. **Check B: Account ownership**  
   - **Unresolved**: In R16, the check was applicable (reward 1), but no attribute combination (e.g., `data_access`, `supplier_tier`) could be inferred.  
   - **Observation**: The applicant’s entity ID matched the account owner (`"U1"`), but this does not map to a specific attribute rule.  
   - **Note**: Requires further data to determine dependency.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attribute conditions**:  
   - Use the above rules to determine which checks to inspect.  
   - Example: If `settlement_channel == "direct"`, inspect **Check C**.  

2. **Handle unresolved checks (A and B)**:  
   - For **Check A** and **Check B**, inspect them if no clear attribute rule is established.  
   - Document findings and evidence IDs as per inspection results.  

3. **Submit report**:  
   - Include only applicable checks (with their `finding` and `evidence_id`).  
   - If any finding is **defective**, set `decision: "request_changes"`.  
   - Otherwise, set `decision: "approve"`.  

---

#### **Unresolved Cases**
- **Check A** and **Check B** require additional trajectories to determine their applicability rules.  
- **No evidence** in R16 links these checks to specific attributes (e.g., `data_access`, `supplier_tier`).  

---

#### **Cited Evidence**
- **Trajectory R16**:  
  - Steps 1–6: Observations for checks A–F.  
  - `reward` values indicate applicability (1) or inapplicability (0) for checks C, D, E, F.  
  - `evidence_id` values (e.g., `V3`, `V5`) confirm findings.  

This skill is provisional and requires validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R17)**

1. **Check A (Entity identity)**  
   - **Applies when**: `settlement_region` is **domestic**.  
   - **Observation**: Applied in R17 where `settlement_region` was `domestic`.  
   - **Unresolved**: No evidence for other conditions (e.g., `overseas`).  

2. **Check B (Account ownership)**  
   - **Applies when**: Always required (no attribute dependency observed).  
   - **Observation**: Applied in R17 regardless of `supplier_tier` (`standard`).  
   - **Unresolved**: Cannot confirm if conditional on other attributes (e.g., `supplier_tier`).  

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: Not applied in R17 (`settlement_channel` was `platform`).  
   - **Unresolved**: No evidence for `platform` or `domestic` scenarios.  

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: Applied in R17 where `settlement_channel` was `platform`.  
   - **Unresolved**: No evidence for `direct` or `domestic` scenarios.  

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: Not applied in R17 (`data_access` was `anonymous`).  
   - **Unresolved**: No evidence for `anonymous` or `standard` tiers.  

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: Not applied in R17 (`onsite_service` was `false`).  
   - **Unresolved**: No evidence for `true` or `premium` tiers.  

---

#### **Procedure for Applying Rules and Submitting Reports**

1. **Review Application Attributes**  
   - Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  

2. **Select Applicable Checks**  
   - Use the above rules to determine which checks apply based on the attributes.  
   - Example: If `settlement_channel` is `platform`, include **Check D**.  

3. **Inspect and Collect Evidence**  
   - Call `inspect(application_id, check_id)` for each applicable check.  
   - Record `finding` and `evidence_id` from successful inspections.  

4. **Submit Report**  
   - Use `submit_report` with:  
     - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id` (only for applicable checks).  
     - `decision`: `approve` if all applicable checks are `consistent`; `request_changes` if any finding is defective.  

---

#### **Key Notes**  
- **Untested Possibilities**:  
  - Check B may depend on `supplier_tier` (e.g., required only for `premium`).  
  - Check E may apply to `personal` data access, but this is unconfirmed.  
- **Ruled Out**:  
  - Check C is not required for `platform` or `domestic` scenarios (based on R17).  
  - Check F is not required when `onsite_service` is `false` (as in R17).  
- **Limitations**:  
  - Single example (R17) cannot confirm always/never rules.  
  - Attributes like `supplier_tier` may influence checks not yet observed.  

**Cite**: Trajectory R17 (steps 1–4) for observed conditions and check applicability.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R18** (application **P1**), the following rules are inferred for check applicability:

1. **Check A (Entity identity):**  
   - **Always required.**  
   - Observed in this case, though no attributes explicitly trigger it. No counterexamples provided.

2. **Check B (Account ownership):**  
   - **Required when supplier_tier is "premium".**  
   - Applied here for a **premium** tier application. No evidence for other tiers.

3. **Check C (Direct settlement documents):**  
   - **Required only if settlement_channel is "direct".**  
   - Not applied here (channel is "platform"), consistent with this rule.

4. **Check D (Platform payment authorization):**  
   - **Required if settlement_channel is "platform".**  
   - Not inspected in this case (channel is "platform"), suggesting a potential oversight.  
   - **Unresolved:** No evidence confirms whether this check is required for "platform" channels.

5. **Check E (Data processing terms):**  
   - **Required if data_access is "personal" or "anonymous".**  
   - Applied here for **data_access = "personal"**. No evidence for "none".

6. **Check F (Onsite staff credentials):**  
   - **Required if onsite_service is true.**  
   - Applied here for **onsite_service = true**. No counterexamples provided.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Select applicable checks** using the rules above.  
   - Example: If `data_access = "personal"` and `onsite_service = true`, apply **Checks E and F**.

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
   - Use the returned `evidence_id` and `finding` in the report.

4. **Submit report** with all applicable checks:  
   - If **any** finding is **defective** (e.g., `onsite_qualification_invalid`), set `decision = "request_changes"`.  
   - Otherwise, set `decision = "approve"`.

---

#### **Unresolved Cases**
- **Check D** applicability for `settlement_channel = "platform"` is **unconfirmed**. No inspection in this trajectory.  
- **Check B** dependency on `supplier_tier` is inferred from one example; more data needed to confirm.  
- **Check A** has no apparent attribute dependency; always required per this case.

---

#### **Observations from R18**
- **Check F** found `onsite_qualification_invalid` despite being required (due to `onsite_service = true`).  
- **Check E** passed with `data_access = "personal"`.  
- **Check B** passed for `supplier_tier = "premium"`.  
- **Check A** passed with no attribute-based conditions.  

**Evidence IDs:**  
- A: `V1`, E: `V2`, B: `V3`, F: `V4`.  

**Decision:** `request_changes` due to Check F's defect.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

**Applicability Rules for Checks (based on observations from trajectory R19):**

1. **Check A (Entity identity):**  
   - **Applies when:** `data_access` is **not** `"none"` (i.e., `"anonymous"` or `"personal"`).  
   - **Observation:** In R19, `data_access` was `"anonymous"` and the check was **applicable** (reward=1).  

2. **Check B (Account ownership):**  
   - **Applies when:** `data_access` is **not** `"none"` (i.e., `"anonymous"` or `"personal"`).  
   - **Observation:** In R19, `data_access` was `"anonymous"` and the check was **applicable** (reward=1).  

3. **Check C (Direct settlement documents):**  
   - **Applies when:** `settlement_channel` is `"direct"`.  
   - **Observation:** In R19, `settlement_channel` was `"platform"` and the check was **inapplicable** (reward=0).  

4. **Check D (Platform payment authorization):**  
   - **Applies when:** `settlement_channel` is `"platform"` **and** `data_access` is `"personal"`.  
   - **Observation:** In R19, `settlement_channel` was `"platform"` but `data_access` was `"anonymous"`; the check was **inapplicable** (reward=0).  

5. **Check E (Data processing terms):**  
   - **Applies when:** `data_access` is `"personal"`.  
   - **Observation:** In R19, `data_access` was `"anonymous"` and the check was **inapplicable** (reward=0).  

6. **Check F (Onsite staff credentials):**  
   - **Applies when:** `onsite_service` is `true`.  
   - **Observation:** In R19, `onsite_service` was `false` and the check was **inapplicable** (reward=0).  

---

### Unresolved Cases and Limitations  
- **Check D:** No evidence confirms whether it applies when `settlement_channel` is `"platform"` and `data_access` is `"anonymous"` (not tested in this trajectory).  
- **Check E:** No evidence confirms whether it applies when `data_access` is `"anonymous"` (not tested in this trajectory).  
- **Check B:** No evidence confirms whether it applies when `data_access` is `"personal"` or if other attributes (e.g., `supplier_tier`) influence it.  

---

### Procedure for Applying Rules  
1. **Identify public attributes** of the current application (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Select applicable checks** based on the above rules.  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Compile findings and evidence IDs** from successful inspections.  
5. **Submit a report** with all applicable checks and their findings. If any check has a **defective finding** (e.g., `"account_owner_mismatch"`), set `decision` to `"request_changes"`; otherwise, use `"approve"`.  

---

### Example Application (from R19)  
- **Application ID:** `P1`  
- **Public Attributes:**  
  - `settlement_region`: `"overseas"`  
  - `settlement_channel`: `"platform"`  
  - `data_access`: `"anonymous"`  
  - `onsite_service`: `false`  
  - `supplier_tier`: `"standard"`  
- **Applicable Checks:**  
  - **Check A** (reward=1): `data_access` is `"anonymous"` → apply.  
  - **Check B** (reward=1): `data_access` is `"anonymous"` → apply.  
  - **Check C** (reward=0): `settlement_channel` is `"platform"` → skip.  
  - **Check D** (reward=0): `data_access` is `"anonymous"` → skip.  
  - **Check E** (reward=0): `data_access` is `"anonymous"` → skip.  
  - **Check F** (reward=0): `onsite_service` is `false` → skip.  
- **Report:**  
  ```json
  {
    "checks": [
      {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
      {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V6"}
    ],
    "decision": "request_changes"
  }
  ```  

**Note:** This skill is provisional and derived from a single trajectory. Further testing is required to confirm general rules.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed Conditions)**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Evidence**: In trajectory **R20**, `settlement_channel: direct` triggered inspection of Check C, which was labeled as applicable (`reward: 1`).  
   - **Untested Possibility**: Whether Check C applies when `settlement_channel: platform` (no evidence in this case).  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: In trajectory **R20**, `data_access: personal` triggered inspection of Check E, which was labeled as applicable (`reward: 1`).  
   - **Untested Possibility**: Whether Check E applies when `data_access: anonymous` or `none` (no evidence in this case).  

3. **Check A (Entity identity)**  
   - **Observation**: Inspected in trajectory **R20** (reward: 1), but no clear dependency on public attributes.  
   - **Possibility**: May be **always required** (no attributes observed to exclude it).  
   - **Unresolved**: No evidence to confirm or refute dependency on attributes.  

4. **Check B (Account ownership)**  
   - **Observation**: Inspected in trajectory **R20** (reward: 1), but no clear dependency on public attributes.  
   - **Possibility**: May be **always required** (no attributes observed to exclude it).  
   - **Unresolved**: No evidence to confirm or refute dependency on attributes.  

5. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In trajectory **R20**, `onsite_service: false` meant Check F was **not inspected** (no evidence of applicability).  
   - **Untested Possibility**: Whether Check F applies when `onsite_service: true` (no evidence in this case).  

6. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in trajectory **R20** (no evidence of applicability).  
   - **Possibility**: May apply when `settlement_channel: platform` (speculative, untested).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:  
   - If `settlement_channel: direct`, inspect **Check C**.  
   - If `data_access: personal`, inspect **Check E**.  
   - If `onsite_service: true`, inspect **Check F**.  
   - Always inspect **Check A** and **Check B** (no attribute dependency observed).  

2. **Submit report**:  
   - Include all applicable checks (with findings and evidence IDs).  
   - Use **`request_changes`** if any finding is defective (e.g., `account_owner_mismatch` in trajectory **R20**).  

---

#### **Unresolved Cases**
- **Check A and B**: No attribute dependencies observed; cannot confirm if they are always required or conditional.  
- **Check D**: No evidence of applicability in this case.  
- **Check F**: Only tested for `onsite_service: false` (no evidence for `true`).  

**Cite**: Trajectory **R20** (steps 1–5) for observed conditions.
</trajectory_skill>