<trajectory_skill id="R05">


### Provisional Skill: Supplier Application Review Rules

**Supported Rules:**
1. **Check D (Platform Payment Authorization)**  
   - **Applicability:** Required if `settlement_channel` is `platform`.  
   - **Evidence:** Trajectory R05 (Step 2): `settlement_channel` is `platform`, and check D was inspected with reward 1.  
   - **Finding:** Consistent if `authorized_entity_id` matches the applicant’s entity ID and `signature_verified` is true.

2. **Check E (Data Processing Terms)**  
   - **Applicability:** Required if `data_access` is `anonymous` or `personal`.  
   - **Evidence:** Trajectory R05 (Step 3): `data_access` is `anonymous`, and check E was inspected with reward 1.  
   - **Finding:** Consistent if all terms (`purpose_limitation`, `access_control`, `deletion`) are present.

3. **Check B (Account Ownership)**  
   - **Applicability:** Likely required if `settlement_channel` is `platform`.  
   - **Evidence:** Trajectory R05 (Step 1): `settlement_channel` is `platform`, and check B was inspected with reward 1.  
   - **Unresolved:** No direct attribute link confirmed; inferred from correlation with platform settlements.

4. **Check A (Entity Identity)**  
   - **Applicability:** Always required (no attribute dependency identified).  
   - **Evidence:** Trajectory R05 (Step 4): Check A was inspected with reward 1, and the finding was consistent when `applicant_name` matched the credential.  
   - **Unresolved:** No explicit attribute rule; assumed mandatory per policy.

**Unresolved Cases:**
- **Check C (Direct Settlement Documents):** Not inspected in this trajectory. Applicability may depend on `settlement_channel` being `direct`, but no evidence provided.  
- **Check F (Onsite Staff Credentials):** Not inspected. Applicability may depend on `onsite_service` being `true`, but no evidence provided.  

**Procedure for New Applications:**  
1. Inspect checks based on the above rules.  
2. For `settlement_channel` = `platform`, inspect D, B, and E.  
3. For `data_access` ≠ `none`, inspect E.  
4. Always inspect A.  
5. Submit a report with findings and evidence IDs. Use `approve` if all findings are consistent; otherwise, request changes.  

**Citations:**  
- Trajectory R05 (Steps 1–5) establishes applicability for checks A, B, D, and E.  
- No counterexamples or alternative rules are observed in this single trajectory.  

**Note:** This skill is provisional and requires validation with additional trajectories to confirm rules for checks C and F.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Observations**
1. **Check B (Account Ownership)**  
   - **Applicable when**: The applicant's entity ID matches the account owner's entity ID (observed in trajectory R10, step 1).  
   - **Evidence**: `applicant_entity_id == account_owner_entity_id` (facts from step 1).  
   - **Unresolved**: No other attribute combinations tested. May depend on supplier tier or other attributes not observed here.

2. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel == "platform"` (observed in trajectory R10, step 2).  
   - **Evidence**: `authorized_entity_id == applicant_entity_id` and `signature_verified == true` (facts from step 2).  
   - **Unresolved**: No data for `settlement_channel == "direct"`.

3. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access == "anonymous"` (observed in trajectory R10, step 3).  
   - **Evidence**: All required terms (`purpose_limitation`, `access_control`, `deletion`) present (facts from step 3).  
   - **Unresolved**: No data for `data_access == "personal"` or `data_access == "none"`.

4. **Check A (Entity Identity)**  
   - **Applicable always** (observed in trajectory R10, step 4).  
   - **Evidence**: `applicant_name != credential_name` (finding: "subject_identity_mismatch").  
   - **Unresolved**: No evidence to rule out dependency on attributes like `supplier_tier` or `onsite_service`.

#### **Observed Findings and Evidence IDs**
- **Check B**: Finding "consistent", Evidence ID `V1` (step 1).  
- **Check D**: Finding "consistent", Evidence ID `V2` (step 2).  
- **Check E**: Finding "consistent", Evidence ID `V3` (step 3).  
- **Check A**: Finding "subject_identity_mismatch", Evidence ID `V4` (step 4).  

#### **Decision Logic**
- **Approve** if all applicable checks pass.  
- **Request Changes** if any applicable check fails (e.g., Check A in this case).  

#### **Unresolved Cases**
- **Check B**: No evidence to confirm or deny dependency on `supplier_tier` or other attributes.  
- **Check A**: No attribute-based rule established; may require inspection regardless of attributes.  
- **Check C (Direct Settlement Documents)** and **Check F (Onsite Staff Credentials)**: Not inspected in this trajectory; applicability rules remain unknown.  

#### **Procedure for Future Applications**
1. Inspect **B**, **D**, **E** based on `settlement_channel` and `data_access`.  
2. Inspect **A** regardless of attributes (as observed).  
3. Inspect **C** and **F** if their applicability rules are later determined.  
4. Submit report with findings and decision based on results.  

#### **Citations**
- Trajectory R10, steps 1–5.  
- Policy: Checks depend on at most two attributes (e.g., `settlement_channel` for D, `data_access` for E).  

This skill is provisional and applies only to the observed conditions in the provided trajectory.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applicable when**: `supplier_tier == "premium"` (observed in trajectory R15).  
   - **Finding**: "subject_identity_mismatch" (material defect).  
   - **Untested**: Could depend on other attributes (e.g., `settlement_region`), but no evidence rules this out.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `data_access == "personal"` (observed in trajectory R15).  
   - **Finding**: "consistent" (material valid).  
   - **Untested**: Could depend on `settlement_channel` or `settlement_region`, but no evidence rules this out.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service == true` (observed in trajectory R15).  
   - **Finding**: "consistent" (material valid).  
   - **Untested**: Could depend on `data_access` or `supplier_tier`, but no evidence rules this out.  

4. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access == "personal"` (observed in trajectory R15).  
   - **Finding**: "consistent" (material valid).  
   - **Untested**: Could depend on `supplier_tier` or `settlement_region`, but no evidence rules this out.  

#### **Excluded Possibilities**
- **Check C (Direct Settlement Documents)**:  
  - **Not inspected** in trajectory R15. Applicability depends on `settlement_channel == "direct"` (observed as `direct` in R15), but no evidence confirms or denies its rule.  
- **Check D (Platform Payment Authorization)**:  
  - **Not inspected** in trajectory R15. Applicability depends on `settlement_channel == "platform"` (observed as `direct` in R15), but no evidence confirms or denies its rule.  

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Apply **Check A** if `supplier_tier == "premium"`.  
   - Apply **Check B** if `data_access == "personal"`.  
   - Apply **Check F** if `onsite_service == true`.  
   - Apply **Check E** if `data_access == "personal"`.  
2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `request_changes` if any finding is defective (e.g., Check A's "subject_identity_mismatch").  
   - Complete remaining checks even after defects.  

#### **Unresolved Cases**
- **Check C and D**: Applicability rules remain untested. Further examples are needed to determine dependencies (e.g., `settlement_channel` or `settlement_region`).  
- **Generalization**: Rules inferred from R15 may not apply to all applications (e.g., `supplier_tier == "standard"` or `data_access == "anonymous"`).  

#### **Citations**
- **Trajectory R15**:  
  - Step 1: Check A applied (`supplier_tier == "premium"`).  
  - Step 2: Check B applied (`data_access == "personal"`).  
  - Step 3: Check F applied (`onsite_service == true`).  
  - Step 4: Check E applied (`data_access == "personal"`).  

This skill is provisional and requires validation with additional trajectories to confirm or refine rules.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Supported Rules**
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Observations**: Applied in trajectory R17 (step 1, reward 1). The applicant's name matched the credential, but the policy indicates checks depend on attributes, not direct name comparisons. This suggests the rule is **always applicable**, as no attribute explicitly ties to this check.  
   - **Unresolved**: The policy states checks depend on attributes, but this check’s applicability is not tied to any attribute in the provided data.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Required if `supplier_tier` is **premium**.  
   - **Observations**: Applied in trajectory R17 (step 4, reward 1). The application’s `supplier_tier` was **premium**, and the account owner’s entity ID matched the applicant’s.  
   - **Ruled Out**: Not required for `standard` tier (untested in this dataset).  

3. **Check E (Data Processing Terms)**  
   - **Applicability**: Required if `data_access` is **anonymous**.  
   - **Observations**: Applied in trajectory R17 (step 3, reward 1). The application’s `data_access` was **anonymous**, and all required terms were present.  
   - **Unresolved**: Not tested for `personal` or `none` data access.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required if `onsite_service` is **true**.  
   - **Observations**: Applied in trajectory R17 (step 2, reward 1). The application’s `onsite_service` was **true**, and staff credentials were valid.  
   - **Ruled Out**: Not required for `false` (untested in this dataset).  

5. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Untested.  
   - **Unresolved**: The application’s `settlement_channel` was **platform**, but no inspection of Check C occurred. The policy suggests it may depend on `settlement_channel` (e.g., required for **direct**).  

6. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Untested.  
   - **Unresolved**: The application’s `settlement_channel` was **platform**, but no inspection of Check D occurred. The policy suggests it may depend on `settlement_channel` (e.g., required for **platform**).  

---

#### **Procedure for Applying Rules**
1. **Inspect Applicable Checks**:  
   - Always inspect **Check A** (entity identity).  
   - Inspect **Check B** if `supplier_tier` is **premium**.  
   - Inspect **Check E** if `data_access` is **anonymous**.  
   - Inspect **Check F** if `onsite_service` is **true**.  
   - Inspect **Check C** if `settlement_channel` is **direct**.  
   - Inspect **Check D** if `settlement_channel` is **platform**.  

2. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

---

#### **Key Distinguishing Observations**
- **Rule Confirmation**:  
  - Checks B, E, and F were confirmed to depend on `supplier_tier`, `data_access`, and `onsite_service`, respectively.  
- **Rule Exclusion**:  
  - Check A is **always required** (no attribute dependency observed).  
- **Unresolved**:  
  - Checks C and D depend on `settlement_channel`, but no data is available to confirm this.  

---

#### **Citations**
- **Trajectory R17**:  
  - Step 1: Check A applied (reward 1).  
  - Step 2: Check F applied (reward 1).  
  - Step 3: Check E applied (reward 1).  
  - Step 4: Check B applied (reward 1).  

This skill is derived from the observed applicability of checks in trajectory R17 and the fixed policy rules. Alternative explanations for untested checks (C and D) are preserved.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R18**
1. **Check A (Entity Identity)**  
   - **Applicable if** `data_access` is `none`.  
   - **Observation**: In trajectory R18, `data_access` was `none`, and check A was inspected with reward 1.  
   - **Unresolved**: No evidence rules out other conditions (e.g., `settlement_region` or `supplier_tier` affecting applicability).  

2. **Check B (Account Ownership)**  
   - **Applicable if** `supplier_tier` is `standard`.  
   - **Observation**: In trajectory R18, `supplier_tier` was `standard`, and check B was inspected with reward 1.  
   - **Unresolved**: No evidence rules out other conditions (e.g., `onsite_service` or `settlement_channel`).  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicable if** `onsite_service` is `true`.  
   - **Observation**: In trajectory R18, `onsite_service` was `true`, and check F was inspected with reward 1.  
   - **Unresolved**: No evidence rules out other conditions (e.g., `settlement_region` or `data_access`).  

#### **Excluded Possibilities**
- **Check C (Direct Settlement Documents)**: Not inspected in R18. Applicability may depend on `settlement_channel` (e.g., `direct`), but this is untested.  
- **Check D (Platform Payment Authorization)**: Not inspected in R18. Applicability may depend on `settlement_channel` (e.g., `platform`), but this is untested.  
- **Check E (Data Processing Terms)**: Not inspected in R18. Applicability may depend on `data_access` (e.g., `personal`), but this is untested.  

#### **Procedure for Applying Rules**
1. **Inspect Applicable Checks**:  
   - Use `inspect` for checks A, B, F if their conditions match the application's attributes (as derived above).  
   - For example:  
     - If `data_access` is `none`, inspect check A.  
     - If `supplier_tier` is `standard`, inspect check B.  
     - If `onsite_service` is `true`, inspect check F.  

2. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `submit_report` with `decision: approve` if all applicable checks pass; otherwise, use `request_changes`.  

#### **Citations**
- **Trajectory R18**:  
  - Check A: Step 3, reward 1.  
  - Check B: Step 1, reward 1.  
  - Check F: Step 2, reward 1.  

#### **Unresolved Cases**
- The rules for checks C, D, E remain untested. Their applicability may depend on other attribute combinations not observed in this trajectory.  
- A single example cannot establish an "always" or "never" rule. Further data is required to confirm or refute alternative conditions.
</trajectory_skill>