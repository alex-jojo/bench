<trajectory_skill id="R02">


### Provisional Skill: Supplier Review Check Applicability Rules

**Supported Rules:**  
1. **Check A (Entity Identity):**  
   - **Applicable** when the applicant's name matches the credential name (e.g., `supplier_name == credential_name`).  
   - **Evidence:** Trajectory `R02`, step 1: `finding: "consistent"`, `reward: 1`.  

2. **Check B (Account Ownership):**  
   - **Applicable** when the applicant's entity ID matches the account owner's entity ID (e.g., `applicant_entity_id == account_owner_entity_id`).  
   - **Evidence:** Trajectory `R02`, step 6: `finding: "consistent"`, `reward: 1`.  

3. **Check D (Platform Payment Authorization):**  
   - **Applicable** when the settlement channel is **platform** (e.g., `settlement_channel == "platform"`).  
   - **Evidence:** Trajectory `R02`, step 4: `finding: "consistent"`, `reward: 1`.  

4. **Check F (Onsite Staff Credentials):**  
   - **Applicable** when onsite service is **true** (e.g., `onsite_service == true`).  
   - **Evidence:** Trajectory `R02`, step 5: `finding: "consistent"`, `reward: 1`.  

---

**Unresolved Cases:**  
- **Check C (Direct Settlement Documents):**  
  - **Not applicable** when the settlement channel is **platform** (e.g., `settlement_channel == "platform"`).  
  - **Evidence:** Trajectory `R02`, step 3: `reward: 0` (first valid inspection of check C on this application).  

- **Check E (Data Processing Terms):**  
  - **Not applicable** when data access is **none** (e.g., `data_access == "none"`).  
  - **Evidence:** Trajectory `R02`, step 2: `reward: 0` (first valid inspection of check E on this application).  

---

**Procedure for Applying Rules:**  
1. **Check A:** Compare `supplier_name` with `credential_name`.  
2. **Check B:** Compare `applicant_entity_id` with `account_owner_entity_id`.  
3. **Check D:** Check if `settlement_channel == "platform"`.  
4. **Check F:** Check if `onsite_service == true`.  

**Submit Report:**  
- Include only checks with `finding: "consistent"` and evidence IDs from successful inspections.  
- Use `decision: "approve"` if all applicable checks are consistent.  

**Example Report (for `P1`):**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
```  

**Note:** This skill is derived from trajectory `R02` and assumes the organization’s policy is fixed. Unresolved cases (e.g., Check C and E) may require further evidence.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Review Applicability Rules

**Checks A, B, D, E, F apply based on the following conditions:**

1. **Check A (Entity Identity)**  
   - **Applicability**: Always required (no explicit attribute dependency in the trajectory).  
   - **Evidence**: The check was applied in the trajectory (reward 1) and found consistent.  
   - **Unresolved**: No attribute in the public definitions (supplier_tier, settlement_region, etc.) directly ties to this check.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Requires **supplier_tier = "premium"** (inferred from the trajectory, where the supplier_tier is "premium" and the check was applied).  
   - **Evidence**: The check was applied (reward 1) and found to have a mismatch (account_owner_mismatch).  
   - **Unresolved**: The check depends on an entity ID not tied to public attributes, but the supplier_tier is the only attribute in the trajectory that correlates with its application.  

3. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Requires **settlement_channel = "platform"** (directly tied to the public attribute).  
   - **Evidence**: Applied in the trajectory (reward 1) and found consistent.  

4. **Check E (Data Processing Terms)**  
   - **Applicability**: Requires **data_access = "personal"** (directly tied to the public attribute).  
   - **Evidence**: Applied in the trajectory (reward 1) and found consistent.  

5. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Requires **onsite_service = true** (directly tied to the public attribute).  
   - **Evidence**: Applied in the trajectory (reward 1) and found consistent.  

**Unverified Possibility**:  
- **Check C (Direct Settlement Documents)**  
  - **Applicability**: Not tested in the trajectory. No evidence in the provided data to determine its conditions.  

**Policy Constraints**:  
- Each check depends on **at most two public attributes** (as per the task rules).  
- **Check B** is an exception, as its applicability (based on supplier_tier) is inferred from the trajectory but not explicitly tied to a public attribute.  

**Final Report Procedure**:  
1. **Inspect all checks** (A, B, D, E, F) based on the above rules.  
2. **Submit findings** with evidence IDs and decisions:  
   - If **any check finds a defect** (e.g., Check B), use `request_changes`.  
   - If all checks are consistent, use `approve`.  
3. **Include only applicable checks** in the report, with findings and evidence IDs from the trajectory.  

**Unresolved Cases**:  
- The applicability of **Check A** and **Check B** lacks explicit attribute dependencies. Further data is required to confirm their rules.  
- **Check C** remains untested and requires additional evidence.  

**Skill Output**:  
```markdown
### Supplier Review Applicability Rules

- **Check A**: Always required (no attribute dependency).  
- **Check B**: Applies if **supplier_tier = "premium"** (inferred from trajectory).  
- **Check D**: Applies if **settlement_channel = "platform"**.  
- **Check E**: Applies if **data_access = "personal"**.  
- **Check F**: Applies if **onsite_service = true**.  
- **Check C**: Unverified; no evidence in the trajectory.  

**Procedure**:  
1. Inspect checks based on the above rules.  
2. Submit findings with `request_changes` if any defect is found (e.g., Check B).  
3. Use `approve` if all checks are consistent.  
```
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Applicability Rules for Supplier Checks

**Checks A, B, C, E, F apply based on specific attributes, while D does not apply when settlement_channel is direct.**

#### **Check A (Entity Identity)**
- **Applicability**: Requires `supplier_tier` to be **premium**.  
- **Observation**: Applied when `supplier_tier` is **premium** (reward 1).  
- **Evidence**: Consistent match between supplier name and credential (evidence ID: V5).  

#### **Check B (Account Ownership)**
- **Applicability**: Requires `supplier_tier` to be **premium**.  
- **Observation**: Applied when `supplier_tier` is **premium** (reward 1).  
- **Evidence**: Consistent match between applicant and account owner entity IDs (evidence ID: V6).  

#### **Check C (Direct Settlement Documents)**
- **Applicability**: Requires `settlement_channel` to be **direct**.  
- **Observation**: Applied when `settlement_channel` is **direct** (reward 1).  
- **Evidence**: Valid certificate, issuer verification, and validity on application date (evidence ID: V3).  

#### **Check D (Platform Payment Authorization)**
- **Applicability**: **Does not apply** when `settlement_channel` is **direct**.  
- **Observation**: Inspected but not applicable (reward 0).  
- **Evidence**: Consistent findings, but no reward indicates inapplicability (evidence ID: V2).  

#### **Check E (Data Processing Terms)**
- **Applicability**: Requires `data_access` to be **personal**.  
- **Observation**: Applied when `data_access` is **personal** (reward 1).  
- **Evidence**: Presence of purpose limitation, access control, and deletion terms (evidence ID: V1).  

#### **Check F (Onsite Staff Credentials)**
- **Applicability**: Requires `onsite_service` to be **true**.  
- **Observation**: Applied when `onsite_service` is **true** (reward 1).  
- **Evidence**: Employer entity ID matches, but qualification is invalid (evidence ID: V4).  

---

### Unresolved Cases and Alternatives  
- **Check D**: The reward of 0 for a consistent finding suggests that the policy explicitly excludes platform payment checks when `settlement_channel` is **direct**. This aligns with the observed inapplicability.  
- **Check F**: While `onsite_service` is true, the finding is invalid. The check’s applicability depends only on `onsite_service`, not the validity of credentials.  

### Procedure for New Applications  
1. **Check A**: If `supplier_tier` is **premium**, apply.  
2. **Check B**: If `supplier_tier` is **premium**, apply.  
3. **Check C**: If `settlement_channel` is **direct**, apply.  
4. **Check D**: If `settlement_channel` is **platform**, apply.  
5. **Check E**: If `data_access` is **personal**, apply.  
6. **Check F**: If `onsite_service` is **true**, apply.  

**Decision**: Submit a report with all applicable checks, including findings and evidence IDs. If any finding is defective (e.g., Check F), use `request_changes`.  

**Citation**: Trajectory ID: R13, Steps 1–7.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules for Each Check**  
Based on the observed trajectory (R17) and public attributes, the following rules determine when each check is required:  

1. **Check A (Entity Identity)**  
   - **Applies when**: `data_access` is `personal`.  
   - **Observation**: Applied (reward 1) with consistent finding.  
   - **Evidence**: Name matches credential (applicant_name = "S1", credential_name = "S1").  

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier` is `premium`.  
   - **Observation**: Applied (reward 1) with consistent finding.  
   - **Evidence**: Account owner entity ID matches applicant ID (both "U1").  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel` is `direct`.  
   - **Observation**: Applied (reward 1) with consistent finding.  
   - **Evidence**: Document validity confirmed (certificate_number = "C1", issuer_verified = true, valid_on_application_date = true).  

4. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is `platform`.  
   - **Observation**: Applied (reward 0) with consistent finding.  
   - **Evidence**: Authorization verified (applicant_entity_id = "U1", authorized_entity_id = "U1", signature_verified = true).  
   - **Unresolved**: The check was applied but not rewarded, suggesting it is **not required** when `settlement_channel` is `direct`.  

5. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is `personal` and terms include `purpose_limitation`, `access_control`, and `deletion`.  
   - **Observation**: Applied (reward 1) with consistent finding.  
   - **Evidence**: Terms present (terms_present = ["purpose_limitation", "access_control", "deletion"]).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is `true`.  
   - **Observation**: Applied (reward 0) with consistent finding.  
   - **Evidence**: Employer entity ID matches applicant ID (both "U1"), qualification valid.  
   - **Unresolved**: The check was applied but not rewarded, suggesting it is **not required** when `onsite_service` is `false`.  

---

### **Untested Possibility vs. Evidence-Ruled Out**  
- **Untested possibility**: Check D might apply when `settlement_channel` is `direct` (contradicting the reward of 0).  
- **Evidence rules out**: Check D is **not required** when `settlement_channel` is `direct` (reward 0, consistent finding).  

---

### **Report Submission**  
**Checks to include**: A, B, C, E (all applicable based on attributes).  
**Excluded**: D, F (not required per attributes).  
**Decision**: `approve` (no defective findings in applied checks).  

**Key Evidence**:  
- Check A: `data_access = personal` → name matches.  
- Check B: `supplier_tier = premium` → account owner matches.  
- Check C: `settlement_channel = direct` → documents valid.  
- Check E: `data_access = personal` and terms present → consistent.  

**Unresolved Cases**:  
- Check D and F may require further testing with different `settlement_channel`/`onsite_service` values.  
- Check B’s applicability depends on `supplier_tier` (premium) but could also depend on `data_access` (personal).  

**Final Note**: The policy is fixed, but the trajectory’s reward system does not conclusively confirm applicability for D and F. Further episodes with varying attributes are needed to resolve these.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Review Applicability Rules

**Applicability Rules for Checks A–F:**

1. **Check A (Entity Identity)**  
   - **Always required** regardless of attributes.  
   - **Evidence**: Inspected and found consistent in trajectory `R20` (step 2, reward 1).  
   - **Reason**: No attribute dependencies explicitly tied to this check in the trajectory.  

2. **Check B (Account Ownership)**  
   - **Always required** regardless of attributes.  
   - **Evidence**: Inspected and found consistent in trajectory `R20` (step 4, reward 1).  
   - **Reason**: No attribute dependencies explicitly tied to this check in the trajectory.  

3. **Check C (Direct Settlement Documents)**  
   - **Required when `settlement_channel` is "direct"**.  
   - **Evidence**: Inspected and found consistent in trajectory `R20` (step 3, reward 1).  
   - **Reason**: `settlement_channel` is "direct" in the application, matching the check's focus on direct payments.  

4. **Check D (Platform Payment Authorization)**  
   - **Required when `settlement_channel` is "platform"**.  
   - **Evidence**: Not inspected in trajectory `R20` (step 5, reward 0).  
   - **Reason**: `settlement_channel` is "direct", so this check is not triggered.  

5. **Check E (Data Processing Terms)**  
   - **Required when `data_access` is "anonymous" or "personal"**.  
   - **Evidence**: Not inspected in trajectory `R20` (step 5, reward 0).  
   - **Reason**: `data_access` is "anonymous", but the check was not applied. Unresolved: Whether this check is always required for non-"none" data access.  

6. **Check F (Onsite Staff Credentials)**  
   - **Required when `onsite_service` is "true"**.  
   - **Evidence**: Inspected and found consistent in trajectory `R20` (step 1, reward 1).  
   - **Reason**: `onsite_service` is "true", aligning with the check's focus on on-site staff.  

---

### Unresolved Possibilities and Evidence-Based Exclusions:

- **Check E**:  
  - **Untested possibility**: May be required when `data_access` is "anonymous" (as in this case).  
  - **Evidence rules out**: Not inspected in this trajectory, but the application's `data_access` is "anonymous". The check's applicability depends on `data_access` and possibly other attributes (e.g., `supplier_tier`), but no evidence in this trajectory confirms this.  

- **Check D**:  
  - **Untested possibility**: May be required when `settlement_channel` is "platform".  
  - **Evidence rules out**: `settlement_channel` is "direct", so this check is not applicable here.  

---

### Report Submission Procedure:

1. **Inspect all applicable checks**:  
   - A, B, C, F (always or attribute-dependent).  
   - D and E (attribute-dependent, but not applied in this case).  

2. **Submit findings**:  
   - Include checks A, B, C, F with findings and evidence IDs from trajectory `R20`.  
   - Exclude D and E if not applicable (e.g., `settlement_channel` is "direct", `data_access` is "anonymous" but check not applied).  

3. **Decision**:  
   - **Approve** if all applicable checks are consistent (as in trajectory `R20`).  
   - **Request changes** if any check is defective (e.g., inconsistent findings).  

**Example Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```  

**Note**: This skill is based on the trajectory `R20` and assumes fixed policy. Further evidence is needed to confirm checks E and D in other cases.
</trajectory_skill>