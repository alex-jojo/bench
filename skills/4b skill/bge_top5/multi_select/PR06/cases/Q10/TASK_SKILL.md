<trajectory_skill id="R01">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on Trajectory R01 (Step 1–5)**  

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Applies** when the applicant’s name matches the credential (always required, as no attributes are tied to this check).  
   - **Evidence**: Consistent (trajectories: step 2, reward 1).  

2. **Check B (Account Ownership)**  
   - **Applies** when the account owner’s entity ID matches the applicant’s (always required, as no attributes are tied to this check).  
   - **Evidence**: Consistent (trajectories: step 4, reward 1).  

3. **Check C (Direct Settlement Documents)**  
   - **Applies** when `settlement_channel` is **direct** (trait: `settlement_channel = "direct"`).  
   - **Evidence**: Consistent (trajectories: step 1, reward 1).  

4. **Check F (Onsite Staff Credentials)**  
   - **Applies** when `onsite_service` is **true** (trait: `onsite_service = true`).  
   - **Evidence**: Invalid (trajectories: step 3, reward 1).  

#### **Untested Possibilities**  
- **Check D (Platform Payment Authorization)**  
  - **May apply** if `settlement_channel` is **platform**.  
  - **Ruled out** in this case (trait: `settlement_channel = "direct"`).  

- **Check E (Data Processing Terms)**  
  - **May apply** if `data_access` is **personal** (trait: `data_access = "anonymous"`).  
  - **Ruled out** in this case (trait: `data_access = "anonymous"`).  

#### **Key Policy Inferences**  
- **Always Required**: Checks A and B are always required, independent of attributes (no evidence of dependency on `settlement_region`, `supplier_tier`, or others).  
- **Attribute-Dependent**: Checks C and F depend on specific attributes (`settlement_channel` and `onsite_service`, respectively).  
- **Unresolved Cases**: Checks D and E may depend on other attributes (e.g., `settlement_channel` for D, `data_access` for E), but their applicability is not confirmed in this trajectory.  

#### **Procedure for Submission**  
1. **Inspect all checks** (A–F) in any order.  
2. **Include only applicable checks** in the report (A, B, C, F in this case).  
3. **Use findings and evidence IDs** from successful inspections (e.g., `V1`, `V2`, `V3`, `V4`).  
4. **Decide "request_changes"** if any finding is defective (e.g., F’s invalid result).  
5. **Submit the report** with the `submit_report` tool, ensuring no duplicates or extra checks.  

#### **Unresolved Conditions**  
- The applicability of checks D and E depends on attributes not observed in this case (e.g., `settlement_channel` for D, `data_access` for E).  
- No evidence confirms whether checks D and E are always or never required.  

**Skill Cited**: Trajectory R01 (steps 1–5), observations of checks A, B, C, F, and their rewards.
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

<trajectory_skill id="R20">


### Provisional Skill: Supplier Review Check Applicability Rules  
**Based on the recorded trajectory (R20, steps 1–5), the following rules govern check applicability for the current application attributes.**  

#### **Check A (Entity Identity)**  
- **Applicability**: Required when **data_access is anonymous**.  
  - **Evidence**: In the trajectory, `data_access` was set to `"anonymous"`, and Check A was successfully inspected (reward 1).  
  - **Untested possibility**: Could Check A also apply when `data_access` is `"personal"`? The trajectory does not test this, so it remains unresolved.  

#### **Check B (Account Ownership)**  
- **Applicability**: Required when **supplier_tier is premium**.  
  - **Evidence**: The supplier tier was `"premium"`, and Check B was applied (reward 1).  
  - **Untested possibility**: Could Check B apply for `"standard"` tiers? The trajectory does not test this, so it remains unresolved.  

#### **Check C (Direct Settlement Documents)**  
- **Applicability**: Required when **settlement_region is overseas** **and** **settlement_channel is direct**.  
  - **Evidence**: `settlement_region` was `"overseas"` and `settlement_channel` was `"direct"`, and Check C was applied (reward 1).  
  - **Untested possibility**: Could Check C apply for `settlement_region` as `"domestic"`? The trajectory does not test this, so it remains unresolved.  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability**: Required when **onsite_service is true**.  
  - **Evidence**: `onsite_service` was `true`, and Check F was applied (reward 1).  
  - **Untested possibility**: Could Check F apply when `onsite_service` is `false`? The trajectory does not test this, so it remains unresolved.  

#### **Check E (Data Processing Terms)**  
- **Applicability**: Not applied in this trajectory.  
  - **Evidence**: `data_access` was `"anonymous"`, and Check E was not inspected.  
  - **Rule inferred**: Check E may apply when `data_access` is `"personal"` (as per policy, but untested in this case).  

---

### **Key Observations**  
- **Always required checks**: None; applicability depends on specific attribute combinations.  
- **Rejected possibilities**:  
  - Check E was not applied, but this does not rule out its applicability for `data_access = "personal"`.  
  - Checks A, B, C, F were applied based on their respective attributes, but other combinations (e.g., `data_access = "personal"`, `supplier_tier = "standard"`) remain untested.  

### **Procedure for New Applications**  
1. **Inspect all checks** (A–F) in any order.  
2. **Apply checks** based on the five attributes:  
   - **Check C**: If `settlement_region = "overseas"` and `settlement_channel = "direct"`.  
   - **Check F**: If `onsite_service = true`.  
   - **Check A**: If `data_access = "anonymous"`.  
   - **Check B**: If `supplier_tier = "premium"`.  
3. **Submit a report** with findings and evidence IDs from successful inspections. Use `request_changes` if any check returns a defective finding.  

### **Unresolved Cases**  
- The applicability of Check E and other checks for non-trajectory attributes (e.g., `data_access = "personal"`, `supplier_tier = "standard"`) remains unverified.  
- The policy’s fixed rules are not fully confirmed by this single trajectory.  

**Skill Note**: This skill is provisional and should be validated against additional trajectories.
</trajectory_skill>