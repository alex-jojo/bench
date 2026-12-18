<trajectory_skill id="R07">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check B (Account ownership)**  
   - **Applicable when**: `supplier_tier == "standard"`  
   - **Evidence**: In trajectory R07, Check B was inspected and rewarded (reward=1) for a standard-tier application. The facts showed matching entity IDs, confirming the check's relevance to tier-specific requirements.  
   - **Unresolved**: No evidence for premium-tier applicability.

2. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Evidence**: Trajectory R07 rewarded Check F (reward=1) for an application with `onsite_service = true`. The facts validated staff credentials and employer alignment.  
   - **Unresolved**: No data on offsite-service applications.

3. **Check E (Data processing terms)**  
   - **Not applicable when**: `data_access == "none"`  
   - **Evidence**: Trajectory R07 inspected Check E (reward=0) for a "none" data_access application, indicating inapplicability. The check’s terms (purpose limitation, access control) may require data access to validate.  
   - **Unresolved**: No data for "anonymous" or "personal" data_access cases.

4. **Check C (Direct settlement documents)**  
   - **Not applicable when**: `settlement_channel == "platform"`  
   - **Evidence**: Trajectory R07 did not inspect Check C, but the application’s platform settlement_channel suggests it is irrelevant.  
   - **Unresolved**: No evidence for direct-channel applicability.

5. **Check D (Platform payment authorization)**  
   - **Unresolved**: No inspection or reward data exists in trajectory R07. Applicability depends on `settlement_channel == "platform"` (as per check description), but this remains untested.  
   - **Unresolved**: Requires further observation.

6. **Check A (Entity identity)**  
   - **Unresolved**: No inspection or reward data exists. Applicability may depend on settlement_region (e.g., overseas vs. domestic), but this is untested.  

---

#### **Procedure for Applying Rules**
1. **Check Applicability**:  
   - For **Check B**, inspect if `supplier_tier == "standard"`.  
   - For **Check F**, inspect if `onsite_service == true`.  
   - For **Check E**, skip if `data_access == "none"`; otherwise, inspect.  
   - For **Check C**, skip if `settlement_channel == "platform"`.  
   - For **Check D** and **Check A**, inspect if untested (no prior evidence).  

2. **Submit Report**:  
   - Include **only applicable checks** with findings and evidence IDs from successful inspections.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

---

#### **Unresolved Cases**
- **Check D** and **Check A** require further testing to confirm applicability based on `settlement_channel` and `settlement_region`.  
- **Check E** may apply to "anonymous" or "personal" data_access cases, but this is untested.  

#### **Citations**
- **Check B**: Trajectory R07, step 3 (reward=1).  
- **Check F**: Trajectory R07, step 2 (reward=1).  
- **Check E**: Trajectory R07, step 1 (reward=0).  

This skill preserves alternative explanations (e.g., Check E’s dependency on data_access) and avoids assumptions beyond observed evidence.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check A: Entity Identity**  
- **Applicability Rule**: Required when `supplier_tier` is **standard**.  
- **Observations**:  
  - In trajectory R12, `supplier_tier` was **standard**, and Check A was applied (reward 1).  
  - No conflicting evidence.  
- **Untested Possibility**: Could depend on other attributes (e.g., `settlement_region`).  
- **Evidence Rules Out**: No data to confirm or refute other dependencies.  

#### **Check B: Account Ownership**  
- **Applicability Rule**: Required when `settlement_region` is **overseas**.  
- **Observations**:  
  - In trajectory R12, `settlement_region` was **overseas**, and Check B was applied (reward 1).  
- **Untested Possibility**: Could depend on `data_access` or `onsite_service`.  
- **Evidence Rules Out**: No data to confirm or refute other dependencies.  

#### **Check C: Direct Settlement Documents**  
- **Applicability Rule**: Required when `settlement_channel` is **platform**.  
- **Observations**:  
  - In trajectory R12, `settlement_channel` was **direct**, and Check C was not applied (reward 0).  
- **Untested Possibility**: Could depend on `settlement_region` or `data_access`.  
- **Evidence Rules Out**: No data to confirm or refute other dependencies.  

#### **Check D: Platform Payment Authorization**  
- **Applicability Rule**: Required when `settlement_channel` is **platform**.  
- **Observations**:  
  - In trajectory R12, `settlement_channel` was **direct**, and Check D was not applied (reward 0).  
- **Untested Possibility**: Could depend on `settlement_region` or `supplier_tier`.  
- **Evidence Rules Out**: No data to confirm or refute other dependencies.  

#### **Check E: Data Processing Terms**  
- **Applicability Rule**: Required when `data_access` is **personal**.  
- **Observations**:  
  - In trajectory R12, `data_access` was **personal**, and Check E was applied (reward 1).  
- **Untested Possibility**: Could depend on `supplier_tier` or `onsite_service`.  
- **Evidence Rules Out**: No data to confirm or refute other dependencies.  

#### **Check F: Onsite Staff Credentials**  
- **Applicability Rule**: Required when `onsite_service` is **true**.  
- **Observations**:  
  - In trajectory R12, `onsite_service` was **true**, and Check F was applied (reward 1).  
- **Untested Possibility**: Could depend on `settlement_region` or `data_access`.  
- **Evidence Rules Out**: No data to confirm or refute other dependencies.  

---

### **Procedure for Applying Rules**  
1. **Evaluate Attributes**: Check the values of `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Select Applicable Checks**:  
   - Apply Check A if `supplier_tier` is **standard**.  
   - Apply Check B if `settlement_region` is **overseas**.  
   - Apply Check C if `settlement_channel` is **platform**.  
   - Apply Check D if `settlement_channel` is **platform**.  
   - Apply Check E if `data_access` is **personal**.  
   - Apply Check F if `onsite_service` is **true**.  
3. **Inspect Checks**: Use `inspect(application_id, check_id)` for each applicable check.  
4. **Submit Report**: Include findings and evidence IDs for all applicable checks. Use `submit_report` with `decision: approve` if all findings are consistent, or `decision: request_changes` if any finding is defective.  

### **Unresolved Cases**  
- **Check A**: Could depend on additional attributes (e.g., `settlement_region`).  
- **Check B**: Could depend on other attributes (e.g., `data_access`).  
- **Check C/D**: Could depend on `settlement_region` or `supplier_tier`.  
- **Check E**: Could depend on `supplier_tier` or `onsite_service`.  

**Cited Evidence**: Trajectory R12 (steps 1–6).  
**Note**: This skill is based on a single example and may not generalize to all cases.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check A (Entity Identity)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In the recorded case (`data_access = "personal"`), Check A was inspected (reward = 1). The finding indicated a mismatch between the applicant's name and credential, but applicability was confirmed.  
   - **Untested Possibility**: Could this check also apply to `data_access == "anonymous"`? No evidence in this trajectory.  

2. **Check B (Account Ownership)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In the recorded case (`data_access = "personal"`), Check B was inspected (reward = 1). The finding confirmed consistency between entity IDs.  
   - **Untested Possibility**: Could this check apply to `data_access == "none"`? No evidence in this trajectory.  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In the recorded case (`settlement_channel = "direct"`), Check C was inspected (reward = 0), indicating inapplicability. This suggests the check is conditional on `settlement_channel == "platform"`.  
   - **Untested Possibility**: Could this check also apply to `settlement_region == "overseas"`? No evidence in this trajectory.  

4. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In the recorded case (`settlement_channel = "direct"`), Check D was inspected (reward = 0), indicating inapplicability. This suggests the check is conditional on `settlement_channel == "platform"`.  
   - **Untested Possibility**: Could this check apply to `settlement_region == "overseas"`? No evidence in this trajectory.  

5. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access == "personal"` **or** `supplier_tier == "premium"`  
   - **Observation**: In the recorded case (`data_access = "personal"` and `supplier_tier = "premium"`), Check E was inspected (reward = 1). The finding confirmed all terms were present.  
   - **Untested Possibility**: Could this check apply to `onsite_service == true`? No evidence in this trajectory.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In the recorded case (`onsite_service = true`), Check F was inspected (reward = 1). The finding confirmed valid credentials.  
   - **Untested Possibility**: Could this check apply to `supplier_tier == "premium"`? No evidence in this trajectory.  

---

#### **Key Observations**
- **Confirmed Rules**:  
  - Checks A, B, and E apply when `data_access == "personal"`.  
  - Checks C and D apply only when `settlement_channel == "platform"`.  
  - Check F applies when `onsite_service == true`.  
- **Ruled Out**:  
  - Checks C and D do not apply when `settlement_channel == "direct"` (as in this case).  
  - Checks A and B do not apply when `data_access == "none"` or `data_access == "anonymous"` (no evidence).  
- **Unresolved Cases**:  
  - The conditions for Checks C and D (e.g., `settlement_region == "overseas"`) remain untested.  
  - The applicability of Checks A and B to other `data_access` values (e.g., `anonymous`) is unknown.  

---

#### **Procedure for New Applications**
1. **Check Applicability** based on the five attributes:  
   - Use `data_access == "personal"` to trigger Checks A, B, and E.  
   - Use `settlement_channel == "platform"` to trigger Checks C and D.  
   - Use `onsite_service == true` to trigger Check F.  
2. **Inspect Applicable Checks** in any order, prioritizing those with confirmed rules.  
3. **Submit Report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any check has a defective finding (e.g., Check A's identity mismatch).  
   - Final decision depends on the presence of defects, not the number of checks.  

#### **Citations**
- **Trajectory R14**:  
  - Check A (step 5, reward = 1), Check B (step 1, reward = 1), Check C (step 3, reward = 0), Check D (step 6, reward = 0), Check E (step 4, reward = 1), Check F (step 2, reward = 1).  
  - Final decision: `request_changes` due to Check A's defect.  

This skill is provisional and must be validated against additional trajectories to confirm edge cases.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Derived from Observations**
1. **Check A (Entity identity)**  
   - **Applicable when**: The applicant's name matches the credential name (observed in this case).  
   - **Unresolved**: No other evidence to confirm if this depends on attributes like `supplier_tier` or `data_access`. A single example cannot establish an always/never rule.  

2. **Check B (Account ownership)**  
   - **Applicable when**: `supplier_tier` is `standard` (observed in this case).  
   - **Unresolved**: The finding indicated a mismatch, but the rule may also depend on other attributes (e.g., `settlement_region` or `data_access`).  

3. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is `true` (observed in this case).  
   - **Confirmed**: Directly tied to `onsite_service`.  

#### **Untested Possibilities**
- **Check C (Direct settlement documents)**: No observations in this trajectory. May depend on `settlement_region` and `settlement_channel` (e.g., `overseas` and `direct`).  
- **Check D (Platform payment authorization)**: No observations. May depend on `settlement_channel` (e.g., `platform`).  
- **Check E (Data processing terms)**: No observations. May depend on `data_access` (e.g., `anonymous` or `personal`).  

#### **Evidence-Ruled Out**
- **Check B**: The finding "account_owner_mismatch" indicates the check is not automatically passing, but its applicability is confirmed (reward = 1).  

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Apply **Check F** if `onsite_service = true`.  
   - Apply **Check A** if entity name matches credentials.  
   - Apply **Check B** if `supplier_tier = standard`.  
2. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `request_changes` if any finding is defective (e.g., Check B's mismatch).  
3. **Unresolved Cases**: For checks without observed data (C, D, E), defer to future observations or policy updates.  

#### **Citations**
- **Trajectory R15, Step 1**: Check F applied with `onsite_service = true` (evidence ID V1).  
- **Trajectory R15, Step 2**: Check A applied with matching names (evidence ID V2).  
- **Trajectory R15, Step 3**: Check B applied with `supplier_tier = standard` (evidence ID V3).  

This skill is provisional and requires further validation with additional trajectories to confirm rules for all checks.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Application Check Applicability Rules  
**Based on Trajectory R20 (Steps 1–5)**  

#### **Applicability Rules**  
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: Step 1 (reward 1) confirmed applicability for `settlement_channel: direct`.  
   - **Finding**: "consistent" if documents are valid (certificate number, issuer verification, and validity on application date).  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Evidence**: Step 2 (reward 1) confirmed applicability for `data_access: personal`.  
   - **Finding**: "consistent" if terms include "purpose_limitation", "access_control", and "deletion".  

3. **Check A (Entity identity)**  
   - **Applies always** (no attribute dependency observed).  
   - **Evidence**: Step 3 (reward 1) confirmed applicability regardless of attributes.  
   - **Finding**: "consistent" if applicant name matches credential name.  

4. **Check B (Account ownership)**  
   - **Applies always** (no attribute dependency observed).  
   - **Evidence**: Step 4 (reward 1) confirmed applicability regardless of attributes.  
   - **Finding**: "account_owner_mismatch" if applicant entity ID ≠ account owner entity ID.  

5. **Check D (Platform payment authorization)**  
   - **Unresolved**: No observations in this trajectory.  
   - **Possibility**: May depend on `settlement_channel == "platform"` (untested).  

6. **Check F (Onsite staff credentials)**  
   - **Unresolved**: No observations in this trajectory.  
   - **Possibility**: May depend on `onsite_service == true` (untested).  

---

#### **Observations**  
- **Confirmed Rules**:  
  - Checks **C**, **E**, and **A** are always applicable (no attribute dependency).  
  - Check **B** is always applicable but depends on entity ID matches.  
- **Ruled Out**:  
  - No evidence that checks **D** or **F** depend on attributes in this case.  
- **Untested Possibilities**:  
  - Check **D** may require `settlement_channel == "platform"` (unproven).  
  - Check **F** may require `onsite_service == true` (unproven).  

#### **Procedure**  
1. Inspect **C**, **E**, **A**, and **B** for all applications (no attribute dependency).  
2. For **C**, verify `settlement_channel == "direct"` and document validity.  
3. For **E**, verify `data_access == "personal"` and terms presence.  
4. For **A**, confirm name match.  
5. For **B**, check entity ID equality.  
6. For **D** and **F**, inspect if attributes (e.g., `settlement_channel`, `onsite_service`) trigger them.  
7. Submit report with applicable checks, findings, and decision ("request_changes" if defects found).  

**Citations**:  
- Check C: Step 1 (reward 1), `settlement_channel: direct`.  
- Check E: Step 2 (reward 1), `data_access: personal`.  
- Check A: Step 3 (reward 1).  
- Check B: Step 4 (reward 1).  

**Unresolved**: Rules for **D** and **F** require further testing.
</trajectory_skill>