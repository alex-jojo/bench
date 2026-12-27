<trajectory_skill id="R01">


### Skill: Supplier Review Applicability Rules  
**Description:**  
Based on the trajectory, the applicability of each check depends on at most two of the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  

---

### **Check A: Entity Identity**  
- **Applicability:** Always required.  
- **Observations:**  
  - Applied when `data_access` is `personal` (trajectory: reward 1, finding "consistent").  
  - No attribute dependency explicitly tied to the check, but `data_access` is `personal` in this case.  
- **Unresolved:** No evidence rules out applicability in other scenarios.  

---

### **Check B: Account Ownership**  
- **Applicability:** Always required.  
- **Observations:**  
  - Applied when `supplier_tier` is `standard` (trajectory: reward 1, finding "consistent").  
  - No attribute dependency explicitly tied to the check, but `supplier_tier` is `standard` in this case.  
- **Unresolved:** No evidence rules out applicability in other scenarios.  

---

### **Check C: Direct Settlement Documents**  
- **Applicability:** Requires `settlement_channel` to be `direct`.  
- **Observations:**  
  - Applied when `settlement_channel` is `direct` (trajectory: reward 1, finding "consistent").  
  - **Untested possibility:** If `settlement_channel` is `platform`, this check does not apply.  
- **Evidence:** Trajectory step 2 (reward 1) confirms applicability for `direct`.  

---

### **Check D: Platform Payment Authorization**  
- **Applicability:** Requires `settlement_channel` to be `platform`.  
- **Observations:**  
  - **Not applied** in this case (trajectory: reward 0, finding "consistent").  
  - **Rules out:** When `settlement_channel` is `direct`, this check does not apply.  
- **Unresolved:** No evidence for applicability in other scenarios.  

---

### **Check E: Data Processing Terms**  
- **Applicability:** Requires `data_access` to be `personal`.  
- **Observations:**  
  - Applied when `data_access` is `personal` (trajectory: reward 1, finding "consistent").  
  - **Untested possibility:** If `data_access` is `anonymous`, this check may not apply.  
- **Evidence:** Trajectory step 5 (reward 1) confirms applicability for `personal`.  

---

### **Check F: Onsite Staff Credentials**  
- **Applicability:** Requires `onsite_service` to be `true`.  
- **Observations:**  
  - Applied when `onsite_service` is `true` (trajectory: reward 1, finding "consistent").  
  - **Untested possibility:** If `onsite_service` is `false`, this check does not apply.  
- **Evidence:** Trajectory step 1 (reward 1) confirms applicability for `true`.  

---

### **Unresolved Cases**  
- **Check D:** No evidence confirms applicability when `settlement_channel` is `platform`.  
- **Check A/B:** No explicit attribute dependency is tied to these checks, but they are always required based on the trajectory.  
- **Check E:** No evidence rules out applicability for `data_access` other than `personal`.  

---

### **Procedure for Applying Rules**  
1. **Check C:** If `settlement_channel` is `direct`, apply.  
2. **Check D:** If `settlement_channel` is `platform`, apply.  
3. **Check E:** If `data_access` is `personal`, apply.  
4. **Check F:** If `onsite_service` is `true`, apply.  
5. **Check A/B:** Always apply, regardless of attributes.  

**Submit a report** with all applicable checks, their findings, and evidence IDs (e.g., `V1`, `V2`, etc.), and decide `approve` if all findings are consistent.  

**Example Report (from trajectory):**  
```json
{
  "checks": [
    {"check_id": "F", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
```  

**Note:** Always include all applicable checks, even if defects are found.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Supplier Review Applicability Rules

#### **Applicable Checks and Conditions**  
Based on the trajectory, the following checks are determined to apply under specific conditions:  

1. **Check A (Entity Identity)**  
   - **Condition**: `data_access = "anonymous"` and `supplier_tier = "standard"`  
   - **Observation**: The check was inspected and found consistent (reward: 1). The application has `data_access: "anonymous"` and `supplier_tier: "standard"`.  

2. **Check B (Account Ownership)**  
   - **Condition**: `supplier_tier = "standard"`  
   - **Observation**: The check was inspected and found consistent (reward: 1). The application has `supplier_tier: "standard"`.  

3. **Check C (Direct Settlement Documents)**  
   - **Condition**: `settlement_channel = "direct"`  
   - **Observation**: The check was inspected but found inconsistent (reward: 0). The application has `settlement_channel: "platform"`, which rules out applicability.  

4. **Check D (Platform Payment Authorization)**  
   - **Condition**: `settlement_channel = "platform"`  
   - **Observation**: Untested. The application has `settlement_channel: "platform"`, but the check was not inspected.  

5. **Check E (Data Processing Terms)**  
   - **Condition**: `data_access = "personal"`  
   - **Observation**: The check is untested. The application has `data_access: "anonymous"`, which may rule out applicability.  

6. **Check F (Onsite Staff Credentials)**  
   - **Condition**: `onsite_service = true`  
   - **Observation**: The check is untested. The application has `onsite_service: false`, which may rule out applicability.  

---

#### **Unresolved Cases**  
- **Check D**: Not inspected in this trajectory. The condition `settlement_channel = "platform"` is met, but the check’s applicability remains unconfirmed.  
- **Check E**: Not inspected. The condition `data_access = "personal"` is not met, but this does not definitively rule out applicability.  
- **Check F**: Not inspected. The condition `onsite_service = true` is not met, but this does not definitively rule out applicability.  

---

#### **Policy Inference**  
- **Check A** applies when `data_access` is "anonymous" and `supplier_tier` is "standard".  
- **Check B** applies when `supplier_tier` is "standard".  
- **Check C** is not applicable when `settlement_channel` is "platform".  
- **Other checks (D, E, F)** are untested and require further evidence to confirm their conditions.  

---

#### **Procedure for Application**  
For a new application, inspect all checks based on the five public attributes:  
1. **Check A**: If `data_access = "anonymous"` and `supplier_tier = "standard"`.  
2. **Check B**: If `supplier_tier = "standard"`.  
3. **Check C**: If `settlement_channel = "direct"`.  
4. **Check D**: If `settlement_channel = "platform"`.  
5. **Check E**: If `data_access = "personal"`.  
6. **Check F**: If `onsite_service = true`.  

Submit a report with findings and evidence IDs for all applicable checks, and decide "approve" or "request_changes" based on observed results.  

**Note**: Untested checks (D, E, F) require additional evidence to determine their applicability.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill Output

**Provisional Skill: Supplier Review Applicability Rules**  
Based on the recorded trajectory (R06, step 5), the following checks are applicable under specific conditions derived from the application's public attributes. Untested checks (D, F) are unresolved and require further evidence.

---

#### **Applicable Checks**  
1. **Check A (Entity Identity)**  
   - **Condition**: Supplier name (`supplier_name`) matches the credential name (`credential_name`).  
   - **Evidence**: In R06, `supplier_name` and `credential_name` were both "S1", resulting in a "consistent" finding.  
   - **Rule**: Applies when `supplier_name` equals `credential_name`.  

2. **Check B (Account Ownership)**  
   - **Condition**: Applicant entity ID (`applicant_entity_id`) matches the account owner entity ID (`account_owner_entity_id`).  
   - **Evidence**: In R06, both were "U1", leading to a "consistent" finding.  
   - **Rule**: Applies when `applicant_entity_id` equals `account_owner_entity_id`.  

3. **Check C (Direct Settlement Documents)**  
   - **Condition**: Settlement region (`settlement_region`) and channel (`settlement_channel`) are valid.  
   - **Evidence**: In R06, `settlement_region` was "overseas" and `settlement_channel` was "direct", with document validation passing.  
   - **Rule**: Applies when `settlement_region` and `settlement_channel` meet the application date's validity criteria.  

4. **Check E (Data Processing Terms)**  
   - **Condition**: Data access (`data_access`) is "personal" and supplier tier (`supplier_tier`) is "premium".  
   - **Evidence**: In R06, `data_access` was "personal" and `supplier_tier` was "premium", with terms present.  
   - **Rule**: Applies when `data_access` is "personal" and `supplier_tier` is "premium".  

---

#### **Unresolved Checks**  
- **Check D (Platform Payment Authorization)**  
  - **Untested**: Not inspected in R06.  
  - **Possible Condition**: May depend on `settlement_channel` (platform) and `data_access` (personal).  
  - **Note**: No evidence to confirm applicability.  

- **Check F (Onsite Staff Credentials)**  
  - **Untested**: Not inspected in R06.  
  - **Possible Condition**: May depend on `onsite_service` (true) and `data_access` (personal).  
  - **Note**: No evidence to confirm applicability.  

---

#### **Report Submission Procedure**  
1. **Inspect all applicable checks** (A, B, C, E) using `inspect(application_id, check_id)`.  
2. **Submit findings** with `submit_report(application_id, report)`, including:  
   - `checks`: Array of applicable checks with `finding` and `evidence_id`.  
   - `decision`: "approve" if all checks are consistent; "request_changes" if any finding is defective.  
3. **Final Decision**: Based on consistent findings for A, B, C, E, the decision is "approve" (as in R06).  

---

#### **Key Observations**  
- **Ruled Out**: No checks were explicitly disallowed in this trajectory.  
- **Untested**: Checks D and F remain unresolved due to lack of inspection.  
- **Policy**: Each check depends on at most two attributes, independent of IDs or material quality.  

**Citation**: Trajectory R06, steps 1–5.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill Output

**Provisional Skill: Supplier Review Applicability Rules**  
Based on the trajectory and public attributes, the following checks are applicable under specific conditions:

1. **Check A (Entity Identity)**  
   - **Applicable when**: `data_access` is "personal".  
   - **Observation**: The check was applied (reward 1) with a consistent finding.  
   - **Evidence**: The applicant's name matched the credential (facts: `applicant_name` = `credential_name`).  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier` is "premium".  
   - **Observation**: The check was applied (reward 1) but found a mismatch (`account_owner_mismatch`).  
   - **Evidence**: The account owner's entity ID (`U2`) did not match the applicant's (`U1`).  

3. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel` is "platform".  
   - **Observation**: The check was applied (reward 1) with a consistent finding.  
   - **Evidence**: The authorized entity and signature were verified (facts: `authorized_entity_id` = `applicant_entity_id`, `signature_verified` = true).  

4. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is "personal".  
   - **Observation**: The check was applied (reward 1) with a consistent finding.  
   - **Evidence**: Terms included "purpose_limitation", "access_control", and "deletion".  

5. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is true.  
   - **Observation**: The check was applied (reward 1) with a consistent finding.  
   - **Evidence**: The staff member's employer and qualification were validated (facts: `employer_entity_id` = `applicant_entity_id`, `qualification_valid` = true).  

**Untested Possibility**:  
- **Check C (Direct Settlement Documents)** is not applicable here because `settlement_channel` is "platform" (not "direct"). This rules out its applicability in cases where the channel is direct.  

**Resolved Conditions**:  
- **Check C** is **not applicable** when `settlement_channel` is "platform".  
- **Check B** is **applicable** when `supplier_tier` is "premium", but its outcome (mismatch) requires a `request_changes` decision.  

**Procedure**:  
1. For each check, inspect based on the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
2. Submit a report containing only applicable checks, their findings, and evidence IDs.  
3. If any check reveals a defect (e.g., `account_owner_mismatch`), use `request_changes`.  

**Citation**:  
- Trajectory ID: `R09`, Step 4 (Check B), Step 2 (Check D), Step 1 (Check A), Step 5 (Check E), Step 3 (Check F).  
- Evidence IDs: `V1` (A), `V2` (D), `V3` (F), `V4` (B), `V5` (E).  

**Final Decision**:  
- Submit a report with checks A, B, D, E, F. Decision: `request_changes` due to `account_owner_mismatch` in Check B.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check A (Entity Identity)**  
**Applicability Rule**:  
- **Applies when**: The applicant's name matches the name on the credential.  
- **Evidence**:  
  - **Observation**: In trajectory `R17`, step 4, check A was inspected and found consistent (`finding: "consistent"`). The facts confirmed the applicant's name (`S1`) matched the credential's name (`S1`).  
  - **Reward**: 1 (indicating correct applicability).  
- **Untested Possibility**: A mismatch in names could lead to a defective finding, but no evidence in this trajectory confirms this.  

#### **Check B (Account Ownership)**  
**Applicability Rule**:  
- **Applies when**: The account owner's entity ID matches the applicant's entity ID.  
- **Evidence**:  
  - **Observation**: In trajectory `R17`, step 1, check B was inspected and found consistent (`finding: "consistent"`). The facts confirmed both entity IDs (`U1`).  
  - **Reward**: 1 (correct applicability).  
- **Untested Possibility**: A mismatch in entity IDs could invalidate the check, but no evidence in this trajectory confirms this.  

#### **Check E (Data Processing Terms)**  
**Applicability Rule**:  
- **Applies when**: All three terms (`purpose limitation`, `access control`, `deletion`) are present in the data processing terms.  
- **Evidence**:  
  - **Observation**: In trajectory `R17`, step 2, check E was inspected and found consistent (`finding: "consistent"`). The facts confirmed all three terms were present.  
  - **Reward**: 1 (correct applicability).  
- **Untested Possibility**: Missing any term could invalidate the check, but no evidence in this trajectory confirms this.  

#### **Check F (Onsite Staff Credentials)**  
**Applicability Rule**:  
- **Applies when**: The employer's entity ID matches the applicant's entity ID.  
- **Evidence**:  
  - **Observation**: In trajectory `R17`, step 3, check F was inspected and found defective (`finding: "onsite_qualification_invalid"`). The facts confirmed the employer's ID matched (`U1`), but the qualification was invalid.  
  - **Reward**: 1 (correct applicability, but the finding was defective).  
- **Untested Possibility**: A mismatch in employer ID could invalidate the check, but no evidence in this trajectory confirms this.  

#### **Unresolved Cases**  
- **Check C (Direct Settlement Documents)**:  
  - **Applicability Rule**: Likely based on `settlement_channel` being `direct` (as in this trajectory).  
  - **Unresolved**: No evidence in this trajectory confirms this rule.  

- **Check D (Platform Payment Authorization)**:  
  - **Applicability Rule**: Likely based on `settlement_channel` being `platform`.  
  - **Unresolved**: No evidence in this trajectory confirms this rule.  

#### **Procedure for Applying Rules**  
1. **Check A**: Inspect if the applicant's name matches the credential.  
2. **Check B**: Inspect if the account owner's entity ID matches the applicant's.  
3. **Check E**: Inspect if all three data processing terms are present.  
4. **Check F**: Inspect if the employer's entity ID matches the applicant's.  
5. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `request_changes` if any finding is defective (e.g., check F in this case).  

#### **Final Report Decision**  
- **Decision**: `request_changes` (due to defective finding in check F).  
- **Included Checks**: A, B, E, F.  
- **Evidence IDs**: V4 (A), V1 (B), V2 (E), V3 (F).  

**Note**: The applicability of checks C and D remains unresolved due to insufficient evidence in this trajectory. Further records are needed to confirm their conditions.
</trajectory_skill>