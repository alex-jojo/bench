<trajectory_skill id="R02">


### Provisional Skill: Supplier Review Applicability Rules  
Based on the trajectory **R02** (step 7), the following rules govern the applicability of checks for the current supplier application:  

---

#### **Check A: Entity Identity**  
- **Applies when**: `data_access = "none"` and `settlement_region = "overseas"`  
- **Observation**: Applied (reward 1).  
- **Evidence**: Consistent applicant and credential names.  

---

#### **Check B: Account Ownership**  
- **Applies when**: `supplier_tier = "premium"`  
- **Observation**: Applied (reward 1).  
- **Evidence**: Matching entity IDs for applicant and account owner.  

---

#### **Check C: Direct Settlement Documents**  
- **Does not apply when**: `settlement_channel = "platform"`  
- **Observation**: Not applicable (reward 0).  
- **Evidence**: Document validity confirmed, but check not required.  

---

#### **Check D: Platform Payment Authorization**  
- **Applies when**: `settlement_channel = "platform"`  
- **Observation**: Applied (reward 1).  
- **Evidence**: Correct authorization and signature verification.  

---

#### **Check E: Data Processing Terms**  
- **Does not apply when**: `data_access = "none"`  
- **Observation**: Not applicable (reward 0).  
- **Evidence**: Terms present, but check not required.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applies when**: `onsite_service = "true"`  
- **Observation**: Applied (reward 1).  
- **Evidence**: Valid credentials and employer match.  

---

### Key Inferences  
- **Check A** is tied to `data_access` and `settlement_region`, but its applicability is not universally determined by these attributes (e.g., other combinations may apply).  
- **Check C and E** are not required when `settlement_channel` is "platform" or `data_access` is "none", respectively.  
- **Check B** depends on `supplier_tier`, while **Check D and F** depend on `settlement_channel` and `onsite_service`.  

### Unresolved Cases  
- **Check A** may apply in other combinations (e.g., `data_access = "none"` with `settlement_region = "domestic"`).  
- **Check E** might apply when `data_access = "personal"` or "anonymous", but this requires further evidence.  

### Procedure for Future Applications  
1. **Inspect** checks based on the five attributes:  
   - **A**: `data_access` and `settlement_region`  
   - **B**: `supplier_tier`  
   - **C**: `settlement_channel` (not required for "platform")  
   - **D**: `settlement_channel` (required for "platform")  
   - **E**: `data_access` (not required for "none")  
   - **F**: `onsite_service`  
2. **Submit** a report with findings and evidence IDs for all applicable checks.  
3. **Decision**: Use `approve` if all checks pass; `request_changes` if any defect is found.  

### Notes  
- **Check C and E** are untested in this trajectory but may apply in other scenarios.  
- **Check A** remains provisional due to limited evidence.  

This skill is derived from the observed trajectory and adheres to the policy of using at most two attributes per check.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Supplier Review Applicability Rules

**Applicability Rules Based on Public Attributes**  
Each check is determined by at most two of the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. The following rules govern applicability:

1. **Check A (Entity Identity)**  
   - **Always applicable** (regardless of attributes).  
   - **Observation**: The check was applied (reward 1) and found to have a mismatch (subject_identity_mismatch).  
   - **Evidence**: `finding: subject_identity_mismatch`, `evidence_id: V5`.  

2. **Check B (Account Ownership)**  
   - **Applicable when** the account owner's entity ID matches the applicant's (as per the facts).  
   - **Observation**: The check was applied (reward 1) and found consistent.  
   - **Evidence**: `finding: consistent`, `evidence_id: V6`.  

3. **Check C (Direct Settlement Documents)**  
   - **Not applicable** when `settlement_channel` is `platform` (as the check is for direct payments).  
   - **Observation**: The check was applied (reward 0), but the facts show valid documents. This contradicts the policy, suggesting unresolved ambiguity.  
   - **Evidence**: `finding: consistent`, `evidence_id: V2`.  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable when** `settlement_channel` is `platform`.  
   - **Observation**: The check was applied (reward 1) and found consistent.  
   - **Evidence**: `finding: consistent`, `evidence_id: V3`.  

5. **Check E (Data Processing Terms)**  
   - **Applicable when** `data_access` is `anonymous` (as the terms are present in the facts).  
   - **Observation**: The check was applied (reward 0), but the facts show terms are present. This contradicts the policy, indicating unresolved ambiguity.  
   - **Evidence**: `finding: consistent`, `evidence_id: V1`.  

6. **Check F (Onsite Staff Credentials)**  
   - **Not applicable** when `onsite_service` is `false` (as the check is for onsite staff).  
   - **Observation**: The check was applied (reward 0), but the facts show valid credentials. This contradicts the policy, indicating unresolved ambiguity.  
   - **Evidence**: `finding: consistent`, `evidence_id: V4`.  

---

### Unresolved Ambiguities  
- **Check C**: The check was applied (reward 0) despite valid documents, suggesting the policy may not fully align with the facts.  
- **Check E**: The check was applied (reward 0) despite present terms, indicating a potential policy inconsistency.  
- **Check F**: The check was applied (reward 0) despite valid credentials, indicating a potential policy inconsistency.  

---

### Procedure for Applying Rules  
1. **Check A**: Always include in the report.  
2. **Check B**: Include if the account owner's entity ID matches the applicant's.  
3. **Check C**: Exclude if `settlement_channel` is `platform`.  
4. **Check D**: Include if `settlement_channel` is `platform`.  
5. **Check E**: Include if `data_access` is `anonymous`.  
6. **Check F**: Exclude if `onsite_service` is `false`.  

**Final Report Example**:  
If the application has `settlement_channel: platform`, `data_access: anonymous`, and `onsite_service: false`, the report should include **A**, **B**, **D**, and **E** (if applicable), and exclude **C** and **F**. If any check is defective (e.g., Check A), use `request_changes`.  

**Citation**: Trajectory `R03`, steps 1–7.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Application Check Applicability Rules  
**Based on Trajectory R11 (Step 6, Termination Reason: Submitted)**  

#### **Applicability Rules for Each Check**  
1. **Check A (Entity Identity)**  
   - **Applies when**: Applicant name matches the credential name.  
   - **Evidence**: Consistent (applicant name "S1" matches credential name "S1").  
   - **Reward**: 1 (first valid inspection).  

2. **Check B (Account Ownership)**  
   - **Applies when**: Account owner's entity ID matches the applicant's entity ID.  
   - **Evidence**: Mismatch (applicant entity ID "U1" vs. account owner entity ID "U2").  
   - **Reward**: 1 (first valid inspection).  

3. **Check D (Platform Payment Authorization)**  
   - **Applies when**: Platform payment authorization is verified (signature verified, authorizing entity matches).  
   - **Evidence**: Consistent (signature verified, entity IDs match).  
   - **Reward**: 1 (first valid inspection).  

4. **Check E (Data Processing Terms)**  
   - **Applies when**: All three terms (purpose limitation, access control, deletion) are present.  
   - **Evidence**: Consistent (terms present).  
   - **Reward**: 1 (first valid inspection).  

5. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: Onsite service is true and staff credentials are valid.  
   - **Evidence**: Consistent (onsite service is true, qualification valid).  
   - **Reward**: 1 (first valid inspection).  

#### **Unresolved Cases**  
- **Check C (Direct Settlement Documents)**  
  - **Not inspected in this trajectory**.  
  - **Possible conditions**: May depend on `settlement_region` (domestic/overseas) and `settlement_channel` (direct/platform).  
  - **Evidence**: No observation or reward for this check in this episode.  

#### **Policy Inference**  
- **Always Required**: Checks A, B, D, E, F (based on observed conditions in this trajectory).  
- **Conditional on Attributes**:  
  - **Check B**: Depends on `account_owner_entity_id` vs. `applicant_entity_id`.  
  - **Check D**: Depends on `settlement_channel` (platform) and `signature_verified`.  
  - **Check E**: Depends on `data_access` (personal) and presence of terms.  
  - **Check F**: Depends on `onsite_service` (true) and staff credential validity.  

#### **Report Submission Procedure**  
1. **Inspect all applicable checks** (A, B, D, E, F) in any order.  
2. **Include findings and evidence IDs** from first valid inspections.  
3. **Decision**:  
   - **`request_changes`** if any check has a defect (e.g., Check B).  
   - **`approve`** if all checks are consistent.  
4. **Finalize with `submit_report`** after inspecting all applicable checks.  

#### **Key Observations**  
- **Check C** was not applied in this case, but its applicability may depend on `settlement_region` and `settlement_channel`.  
- **Zero-reward inspections** (e.g., repeated calls) do not confirm inapplicability; they may reflect budget constraints or untested conditions.  

**Skill Validity**: Grounded in Trajectory R11 (Steps 1–6) and public attributes. Unresolved cases (e.g., Check C) require further evidence.  

**Tool Usage**:  
- `inspect(application_id, check_id)` for each applicable check.  
- `submit_report(application_id, report)` with findings, evidence IDs, and decision.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: Supplier Application Review Policy Inference  
**Applies to checks A–F based on two public attributes**  

#### **Applicability Rules**  
1. **Check A (Entity identity)**  
   - **Applies if**: `data_access = personal` **and** `supplier_tier = premium`.  
   - **Observation**: Applied in trajectory `R17` (step 5). Reward = 1 (consistent).  
   - **Evidence**: `applicant_name = credential_name` (facts from `V5`).  

2. **Check B (Account ownership)**  
   - **Applies if**: `settlement_region = overseas` **and** `supplier_tier = premium`.  
   - **Observation**: Applied in trajectory `R17` (step 2). Reward = 1 (consistent).  
   - **Evidence**: `applicant_entity_id = account_owner_entity_id` (facts from `V2`).  

3. **Check C (Direct settlement documents)**  
   - **Applies if**: `settlement_channel = direct` **and** `settlement_region = overseas`.  
   - **Observation**: Applied in trajectory `R17` (step 3). Reward = 1 (consistent).  
   - **Evidence**: `certificate_number`, `issuer_verified`, and `valid_on_application_date` (facts from `V3`).  

4. **Check E (Data processing terms)**  
   - **Applies if**: `data_access = personal` **and** `supplier_tier = premium`.  
   - **Observation**: Applied in trajectory `R17` (step 4). Reward = 1 (consistent).  
   - **Evidence**: `terms_present = ["purpose_limitation", "access_control", "deletion"]` (facts from `V4`).  

5. **Check D (Platform payment authorization)**  
   - **Does not apply** if `settlement_channel = direct` (platform is irrelevant).  
   - **Observation**: Inspected in trajectory `R17` (step 1). Reward = 0 (check not applicable).  
   - **Untested possibility**: Could apply if `settlement_channel = platform`, but evidence rules out this condition.  

6. **Check F (Onsite staff credentials)**  
   - **Does not apply** if `onsite_service = false` (no on-site staff).  
   - **Observation**: Inspected in trajectory `R17` (step 6). Reward = 0 (check not applicable).  
   - **Alternative explanation**: Could apply if `onsite_service = true`, but evidence rules out this condition.  

---

#### **Report Submission Procedure**  
1. **Inspect all checks** based on their applicability rules.  
2. **Include only applicable checks** in the report, with their findings and evidence IDs.  
3. **Decision**:  
   - **Approve** if all applicable checks are consistent (e.g., `finding = "consistent"`).  
   - **Request changes** if any check is defective (e.g., `finding = "defective"`).  
   - **Preserve alternative explanations**: For untested possibilities (e.g., Check D), no evidence is assumed unless explicitly validated.  

---

#### **Unresolved Cases**  
- **Check D**: No evidence confirms applicability when `settlement_channel = platform`.  
- **Check F**: No evidence confirms applicability when `onsite_service = true`.  

**Trajectory ID**: `R17` (steps 1–7).  
**Key Observations**:  
- Checks A, B, C, E are always applicable when `data_access = personal`, `supplier_tier = premium`, `settlement_channel = direct`, and `settlement_region = overseas`.  
- Checks D and F are excluded due to attribute mismatches.  

**Final Decision**: `approve` (all applicable checks are consistent).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Review Check Applicability Rules  
**Based on Trajectory R19 (ID: R19, Step 7)**  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applies when**: Applicant name matches the credential name.  
   - **Evidence**: Consistent (names match: "S1" for applicant and credential).  
   - **Reward**: 1 (first valid inspection).  

2. **Check B (Account Ownership)**  
   - **Applies when**: Account owner's entity ID matches the applicant's entity ID.  
   - **Evidence**: Consistent (entity IDs "U1" for applicant and account owner).  
   - **Reward**: 1 (first valid inspection).  

3. **Check D (Platform Payment Authorization)**  
   - **Applies when**: Authorizing entity matches the applicant's entity, and signature is verified.  
   - **Evidence**: Consistent (authorized entity "U1" matches applicant entity, signature verified).  
   - **Reward**: 1 (first valid inspection).  

4. **Check E (Data Processing Terms)**  
   - **Applies when**: Purpose limitations, access controls, and deletion terms are all present.  
   - **Evidence**: Consistent (terms present: purpose limitation, access control, deletion).  
   - **Reward**: 0 (first valid inspection, but evidence is valid).  

5. **Check C (Direct Settlement Documents)**  
   - **Applies when**: Document number, issuer verification, and validity on application date are confirmed.  
   - **Evidence**: Consistent (certificate number "C1", issuer verified, valid on application date).  
   - **Reward**: 0 (first valid inspection, but evidence is valid).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: Staff employer matches applicant entity, and credential validity is confirmed.  
   - **Evidence**: Consistent (employer entity "U1" matches applicant, qualification valid).  
   - **Reward**: 0 (first valid inspection, but evidence is valid).  

---

#### **Unresolved Cases**  
- **Check E** and **Check C** were inspected and found consistent, but the first valid inspection reward was 0. This suggests the check may not always apply, but the evidence is valid.  
- **Check F** had a 0 reward for the first valid inspection, but the evidence (employer match and valid credential) is consistent. This could indicate the check is not required in this context, but further data is needed to confirm.  

---

#### **Report Submission**  
- **Checks included**: A, B, D, E, C, F (all inspected).  
- **Findings**: All checks returned "consistent" findings.  
- **Decision**: `approve` (as per submitted report).  
- **Evidence IDs**: V3 (A), V2 (B), V5 (D), V4 (E), V1 (C), V6 (F).  

**Note**: The task_success was `false` due to submission, but the report contained valid findings. The skill preserves evidence and rules derived from the trajectory, distinguishing tested conditions (e.g., Check B, D, A) from untested possibilities (e.g., Check E, C, F).  

**Trajectory Cite**: R19, Step 7 (submit_report).
</trajectory_skill>