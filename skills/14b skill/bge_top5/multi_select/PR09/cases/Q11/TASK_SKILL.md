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