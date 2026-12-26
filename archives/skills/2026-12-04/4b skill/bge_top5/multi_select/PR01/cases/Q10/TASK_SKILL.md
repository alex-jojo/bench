<trajectory_skill id="R01">


### Provisional Skill: Applicability Rules for Supplier Checks  
Based on the trajectory **R01**, the following rules govern the applicability of checks for the current application (application_id: P1):  

---

#### **Check A: Entity Identity**  
- **Applicable when**: `onsite_service` is **true**.  
- **Observation**: The check was inspected (reward: 1), and the finding was "consistent."  
- **Untested possibility**: Could the check apply when `onsite_service` is false? No evidence in this trajectory.  

---

#### **Check B: Account Ownership**  
- **Applicable when**: `data_access` is **personal**.  
- **Observation**: The check was inspected (reward: 1), and the finding was "consistent."  
- **Untested possibility**: Could the check apply when `data_access` is "anonymous"? No evidence in this trajectory.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicable when**:  
  - `settlement_channel` is **direct** **and**  
  - `settlement_region` is **overseas**.  
- **Observation**: The check was inspected (reward: 1), and the finding was "consistent."  
- **Untested possibility**: Could the check apply when `settlement_region` is domestic? No evidence in this trajectory.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicable when**: `settlement_channel` is **platform**.  
- **Observation**: The check was inspected (reward: 0), and the finding was "consistent."  
- **Evidence rules out**: The check is **not applicable** when `settlement_channel` is **direct** (as in this case).  
- **Untested possibility**: Could the check apply when `settlement_channel` is "direct" but `data_access` is "personal"? No evidence in this trajectory.  

---

#### **Check E: Data Processing Terms**  
- **Applicable when**: `data_access` is **personal**.  
- **Observation**: The check was inspected (reward: 1), and the finding was "consistent."  
- **Untested possibility**: Could the check apply when `data_access` is "anonymous"? No evidence in this trajectory.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicable when**: `onsite_service` is **true**.  
- **Observation**: The check was inspected (reward: 1), and the finding was "consistent."  
- **Untested possibility**: Could the check apply when `onsite_service` is false? No evidence in this trajectory.  

---

### Key Inferences  
- **Check D** is **not applicable** in this case due to `settlement_channel` being "direct," aligning with the rule that it requires "platform" settlement.  
- **Check C** is **applicable** because `settlement_channel` is "direct" and `settlement_region` is "overseas."  
- **Checks A, B, E, F** are **always applicable** under the current attributes (e.g., `onsite_service` is true, `data_access` is personal).  

### Unresolved Cases  
- The applicability of **Check D** when `settlement_channel` is "direct" and `data_access` is "personal" remains untested.  
- The applicability of **Check A** when `onsite_service` is false is unverified.  

### Report Submission Procedure  
For a new application, inspect all checks based on the above rules. Submit a report containing:  
1. **Applicable checks** (A, B, C, E, F).  
2. **Findings** and **evidence IDs** from successful inspections.  
3. **Decision**: "approve" if all findings are consistent; "request_changes" if any defect is found.  

**Example**: For the current application, all checks were consistent, so the decision is "approve."
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: Supplier Application Check Applicability Rules  
**Based on trajectory R02 (steps 1–7)**  

#### **Applicability Rules**  
1. **Check A (Entity identity)**  
   - **Always required** (reward 1 in trajectory R02).  
   - **Conditions**: Not tied to public attributes (supplier_tier, settlement_region, etc.).  
   - **Evidence**: Consistent match between applicant name (S1) and credential name (S1).  

2. **Check B (Account ownership)**  
   - **Always required** (reward 1 in trajectory R02).  
   - **Conditions**: Not tied to public attributes.  
   - **Evidence**: Consistent match between applicant entity ID (U1) and account owner entity ID (U1).  

3. **Check C (Direct settlement documents)**  
   - **Required when** `settlement_channel = "direct"` (not applicable here).  
   - **Evidence**: Reward 0 (not applied) due to `settlement_channel = "platform"`.  
   - **Unresolved**: No evidence for cases where `settlement_channel = "direct"`.  

4. **Check D (Platform payment authorization)**  
   - **Required when** `settlement_channel = "platform"` (applied in trajectory R02).  
   - **Evidence**: Reward 1 (applied) with consistent verification of authorized entity (U1) and signature (verified).  

5. **Check E (Data processing terms)**  
   - **Required when** `data_access = "personal"` or `"anonymous"` (not applicable here).  
   - **Evidence**: Reward 0 (not applied) due to `data_access = "none"`.  
   - **Unresolved**: No evidence for cases where `data_access = "personal"` or `"anonymous"`.  

6. **Check F (Onsite staff credentials)**  
   - **Required when** `onsite_service = true` (applied in trajectory R02).  
   - **Evidence**: Reward 1 (applied) with consistent employer match (U1) and valid qualification.  

---

#### **Untested Possibilities**  
- **Check C**: May apply when `settlement_channel = "direct"`, but no evidence in this trajectory.  
- **Check E**: May apply when `data_access = "personal"` or `"anonymous"`, but no evidence in this trajectory.  

#### **Ruled Out**  
- **Check C**: Not applied in this case due to `settlement_channel = "platform"`.  
- **Check E**: Not applied in this case due to `data_access = "none"`.  

#### **Procedure**  
1. **Inspect** all checks based on public attributes:  
   - **Check A/B**: Always required.  
   - **Check C**: If `settlement_channel = "direct"`.  
   - **Check D**: If `settlement_channel = "platform"`.  
   - **Check E**: If `data_access = "personal"` or `"anonymous"`.  
   - **Check F**: If `onsite_service = true`.  
2. **Submit** a report with findings and evidence IDs for all applicable checks.  
3. **Decision**: `approve` if all checks are consistent; `request_changes` if any finding is defective.  

#### **Citations**  
- **Check C**: Trajectory R02, step 3 (reward 0).  
- **Check E**: Trajectory R02, step 4 (reward 0).  
- **Check D**: Trajectory R02, step 5 (reward 1).  
- **Check F**: Trajectory R02, step 6 (reward 1).  

**Note**: This skill preserves alternative explanations and avoids overgeneralization, as per the policy.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on the trajectory (R06, step 5)**, the following rules govern check applicability for the current application (P1):  

---

#### **Check A: Entity Identity**  
- **Applicable when**: Supplier tier is *premium* (as in this case).  
- **Evidence**: The applicant's name ("S1") matches the credential (observed in step 4, reward 1).  
- **Untested possibility**: Could depend on other attributes (e.g., data_access), but the trajectory does not confirm this.  

---

#### **Check B: Account Ownership**  
- **Applicable when**: Entity IDs match (as in this case, "U1" for both applicant and account owner).  
- **Evidence**: Consistent findings (step 1, reward 1).  
- **Untested possibility**: May depend on supplier tier or data_access, but no evidence in this case.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicable when**: Settlement channel is *direct* (as in this case).  
- **Evidence**: Consistent findings (step 2, reward 1).  
- **Ruled out**: Not required if channel is *platform* (e.g., settlement_region = overseas, but channel = platform).  

---

#### **Check E: Data Processing Terms**  
- **Applicable when**: Data access is *personal* (as in this case).  
- **Evidence**: Terms present ("purpose_limitation", "access_control", "deletion") (step 3, reward 1).  
- **Ruled out**: Not required if data access is *anonymous* or *none*.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicable when**: Settlement channel is *platform* (not the case here, channel = *direct*).  
- **Untested possibility**: Could depend on settlement_region (e.g., overseas).  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicable when**: Onsite_service is *true* (not the case here, onsite_service = *false*).  
- **Ruled out**: Not required if onsite_service is *false*.  

---

### **Report Submission Procedure**  
1. **Inspect all applicable checks** (A, B, C, E) based on attributes:  
   - **A**: Always required (per trajectory, but unverified for other tiers).  
   - **B**: Always required (per trajectory, but unverified for other tiers).  
   - **C**: Required when settlement_channel = *direct*.  
   - **E**: Required when data_access = *personal*.  
2. **Submit findings**: Use evidence IDs (V1–V4) from successful inspections.  
3. **Decision**: **Approve** if all checks are consistent; **Request changes** if any finding is defective.  

### **Unresolved Cases**  
- **Check A/B**: May depend on supplier tier or data_access, but no further evidence in this trajectory.  
- **Check D/F**: Untested in this case, but ruled out by attributes (channel/platform, onsite_service).  

**Cited Trajectory**: R06, steps 1–5.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules for Each Check:**

1. **Check A (Entity Identity):**  
   - **Applicable if** `settlement_region` is **overseas** **and** `data_access` is **personal**.  
   - **Evidence:** In the trajectory (R12, step 3), `settlement_region` is "overseas" and `data_access` is "personal", so Check A was applied and found consistent.

2. **Check B (Account Ownership):**  
   - **Applicable if** `supplier_tier` is **premium**.  
   - **Evidence:** In the trajectory (R12, step 5), `supplier_tier` is "premium", so Check B was applied and found consistent.

3. **Check C (Direct Settlement Documents):**  
   - **Applicable if** `settlement_channel` is **direct**.  
   - **Evidence:** In the trajectory (R12, step 4), `settlement_channel` is "direct", so Check C was applied and found consistent.

4. **Check D (Platform Payment Authorization):**  
   - **Applicable if** `settlement_channel` is **platform**.  
   - **Untested in this case**: The application has `settlement_channel` as "direct", so Check D was not applied. This remains untested and requires further evidence.

5. **Check E (Data Processing Terms):**  
   - **Applicable if** `data_access` is **personal**.  
   - **Evidence:** In the trajectory (R12, step 2), `data_access` is "personal", so Check E was applied and found consistent.

6. **Check F (Onsite Staff Credentials):**  
   - **Applicable if** `onsite_service` is **true**.  
   - **Evidence:** In the trajectory (R12, step 1), `onsite_service` is "true", so Check F was applied and found invalid (onsite qualification invalid).

---

### Key Distinguishable Possibilities:

- **Tested (Ruled Out):**  
  - **Check D** is not applicable in this case because `settlement_channel` is "direct", not "platform". If the application had `settlement_channel` as "platform", Check D would be required.

- **Untested (Requires Further Evidence):**  
  - **Check D** remains untested in this trajectory. Its applicability depends on `settlement_channel` being "platform", which was not observed here. No evidence rules it out definitively.

---

### Report Submission Procedure:

1. **Inspect All Applicable Checks:**  
   - Apply Checks A, B, C, E, F based on their respective attributes.  
   - Skip Check D if `settlement_channel` is "direct".

2. **Submit Report with Findings:**  
   - Include findings from all applicable checks (e.g., "onsite_qualification_invalid" for Check F).  
   - Use `request_changes` if any check is defective (e.g., Check F).  
   - Ensure no duplicate checks or missing checks based on the attributes.

3. **Final Decision:**  
   - **Approve** if all checks are consistent.  
   - **Request Changes** if any check is defective (e.g., Check F in this case).

---

### Cited Trajectory Evidence:
- **R12, step 1:** Check F applied (onsite_service: true → invalid).  
- **R12, step 2:** Check E applied (data_access: personal → consistent).  
- **R12, step 3:** Check A applied (settlement_region: overseas, data_access: personal → consistent).  
- **R12, step 4:** Check C applied (settlement_channel: direct → consistent).  
- **R12, step 5:** Check B applied (supplier_tier: premium → consistent).  

**Unobserved:** Check D (settlement_channel: direct → not applicable).  

--- 

**Skill Validity:** This skill is grounded in the trajectory's observed conditions and aligns with the policy that each check depends on at most two public attributes. Unresolved cases (e.g., Check D) require further testing.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check A: Entity Identity**  
**Applicability Rule**: Always required.  
**Observations**:  
- First valid inspection (step 5) returned a reward of **1**, confirming the check applies.  
- The applicant name ("S1") matches the credential name ("S1"), leading to a "consistent" finding.  
**Conditions**: Always applies regardless of attributes.  

---

#### **Check B: Account Ownership**  
**Applicability Rule**: Required when the account owner's entity ID **does not match** the applicant's entity ID.  
**Observations**:  
- First valid inspection (step 3) returned a reward of **1**, confirming the check applies.  
- The account owner's entity ID ("U2") does not match the applicant's ("U1"), resulting in a "account_owner_mismatch" finding.  
**Conditions**: Applies if `account_owner_entity_id ≠ applicant_entity_id`.  

---

#### **Check C: Direct Settlement Documents**  
**Applicability Rule**: Required when `settlement_channel = "direct"`.  
**Observations**:  
- First valid inspection (step 2) returned a reward of **0**, indicating the check is **not applicable**.  
- The settlement channel is "platform", so the check is skipped.  
**Conditions**: Applies only if `settlement_channel = "direct"`.  

---

#### **Check D: Platform Payment Authorization**  
**Applicability Rule**: Required when `settlement_channel = "platform"`.  
**Observations**:  
- First valid inspection (step 1) returned a reward of **1**, confirming the check applies.  
- The platform authorization is consistent, with matching entity IDs and verified signature.  
**Conditions**: Applies if `settlement_channel = "platform"`.  

---

#### **Check E: Data Processing Terms**  
**Applicability Rule**: Required when all three terms (`purpose_limitation`, `access_control`, `deletion`) are present.  
**Observations**:  
- First valid inspection (step 4) returned a reward of **1**, confirming the check applies.  
- The terms are explicitly listed as present, leading to a "consistent" finding.  
**Conditions**: Applies if all three terms are included in the data processing terms.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability Rule**: Required when `onsite_service = true`.  
**Observations**:  
- First valid inspection (step 6) returned a reward of **1**, confirming the check applies.  
- The onsite staff credentials are valid, with matching employer and qualification status.  
**Conditions**: Applies if `onsite_service = true`.  

---

### **Unresolved Cases**  
- **Check C**: The check is not required in this case because `settlement_channel = "platform"`, but the rule for `settlement_channel = "direct"` remains untested.  
- **Check B**: The "account_owner_mismatch" finding is specific to this application, but the rule for mismatched entity IDs applies generally.  

### **Final Report Procedure**  
1. **Inspect all checks** based on the five public attributes:  
   - **A**: Always required.  
   - **B**: If `account_owner_entity_id ≠ applicant_entity_id`.  
   - **C**: Only if `settlement_channel = "direct"`.  
   - **D**: Only if `settlement_channel = "platform"`.  
   - **E**: If all three data processing terms are present.  
   - **F**: Only if `onsite_service = true`.  
2. **Submit findings**: Include all applicable checks with their evidence IDs and findings.  
3. **Decision**: Use `request_changes` if any check returns a defect (e.g., "account_owner_mismatch"). Otherwise, use `approve`.  

**Example**: For this application, submit all checks (A, B, D, E, F) with findings, and decide `request_changes` due to the "account_owner_mismatch" in Check B.
</trajectory_skill>