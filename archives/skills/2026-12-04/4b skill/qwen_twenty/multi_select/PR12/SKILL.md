<trajectory_skill id="R01">


### Provisional Skill: Supplier Review Check Applicability Rules

**Supported Rules:**  
1. **Check D (Platform Payment Authorization):**  
   - **Applicability:** Required when `settlement_channel` is **platform**.  
   - **Evidence:** In the trajectory (R01, step 2), Check D was successfully inspected (reward 1) for `settlement_channel: platform`, confirming its requirement under this condition.  

2. **Check E (Data Processing Terms):**  
   - **Applicability:** Required when `data_access` is **anonymous**.  
   - **Evidence:** In the trajectory (R01, step 3), Check E was successfully inspected (reward 1) for `data_access: anonymous`, confirming its requirement under this condition.  

3. **Check F (Onsite Staff Credentials):**  
   - **Applicability:** Required when `onsite_service` is **true**.  
   - **Evidence:** The application has `onsite_service: true`, but Check F was not inspected in this trajectory. However, the policy states that checks depend on at most two attributes, and `onsite_service` is a public attribute. This rule is **untested** but plausible.  

4. **Check B (Account Ownership):**  
   - **Applicability:** Always required.  
   - **Evidence:** In the trajectory (R01, step 1), Check B was successfully inspected (reward 1) regardless of attributes, suggesting it is universally required. However, this is **not definitively proven** by a single example.  

**Untested Possibilities:**  
- **Check A (Entity Identity):**  
  - **Possibility:** Always required (independent of attributes).  
  - **Evidence:** Not inspected in this trajectory. The policy allows checks to depend on 0–2 attributes, so this remains **unverified**.  

- **Check C (Direct Settlement Documents):**  
  - **Possibility:** Required when `settlement_region` is **domestic** and `settlement_channel` is **direct**.  
  - **Evidence:** The application has `settlement_region: domestic` and `settlement_channel: platform`, but Check C was not inspected. The policy allows checks to depend on two attributes, but this rule is **untested**.  

**Evidence Rules Out:**  
- **Check C is not required when `settlement_channel` is **platform**.**  
  - **Reason:** The trajectory did not inspect Check C, but the application’s `settlement_channel` is **platform**, and Check C was not triggered. This suggests that Check C may only apply when `settlement_channel` is **direct**, not **platform**.  

**Unresolved Cases:**  
- **Check A and Check C:**  
  - Their applicability depends on unobserved attributes or combinations not tested in this trajectory. The policy requires checks to depend on at most two attributes, but without further evidence, these remain **unverified**.  

**Procedure for Applying Rules:**  
1. **Check B:** Always required. Inspect regardless of attributes.  
2. **Check D:** Inspect if `settlement_channel` is **platform**.  
3. **Check E:** Inspect if `data_access` is **anonymous**.  
4. **Check F:** Inspect if `onsite_service` is **true**.  
5. **Check A and C:** Inspect only if their applicability is confirmed by additional evidence (e.g., other trajectories).  

**Final Report Decision:**  
- **Approve** if all applicable checks (B, D, E, F) are consistent.  
- **Request Changes** if any check (A, C, F) is defective.  

**Citations:**  
- Trajectory R01, step 1: Check B applied (reward 1).  
- Trajectory R01, step 2: Check D applied (reward 1).  
- Trajectory R01, step 3: Check E applied (reward 1).  
- Trajectory R01, step 4: Report submitted with decision "approve".  

**Note:** This skill is provisional and may require further validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Supplier Review Applicability Rules  
**Applicability Rules for Checks A–F Based on Public Attributes**  

#### **Check A: Entity Identity**  
- **Applies always** (regardless of attributes).  
- **Evidence**: Trajectory `R02`, step 6: `reward=1` for first valid inspection of Check A, with consistent finding.  
- **Untested possibility**: Could be conditional on `supplier_tier`, but no evidence contradicts its universal applicability.  

#### **Check B: Account Ownership**  
- **Applies always** (regardless of attributes).  
- **Evidence**: Trajectory `R02`, step 1: `reward=1` for first valid inspection of Check B, with consistent finding.  
- **Untested possibility**: Could depend on `supplier_tier`, but no evidence rules this out.  

#### **Check C: Direct Settlement Documents**  
- **Applies when** `settlement_channel = "direct"`.  
- **Evidence**: Trajectory `R02`, step 5: `reward=1` for first valid inspection of Check C, with consistent finding.  
- **Untested possibility**: Could apply when `settlement_channel = "platform"`, but no evidence supports this.  

#### **Check D: Platform Payment Authorization**  
- **Applies when** `settlement_channel = "platform"`.  
- **Evidence**: Trajectory `R02`, step 4: `reward=0` for first valid inspection of Check D, with consistent finding.  
- **Untested possibility**: Could apply when `settlement_channel = "direct"`, but no evidence supports this.  

#### **Check E: Data Processing Terms**  
- **Applies when** `data_access ≠ "none"`.  
- **Evidence**: Trajectory `R02`, step 2: `reward=1` for first valid inspection of Check E, with consistent finding.  
- **Untested possibility**: Could apply when `data_access = "none"`, but no evidence supports this.  

#### **Check F: Onsite Staff Credentials**  
- **Applies when** `onsite_service = true`.  
- **Evidence**: Trajectory `R02`, step 3: `reward=1` for first valid inspection of Check F, with invalid finding.  
- **Untested possibility**: Could apply when `onsite_service = false`, but no evidence supports this.  

---

### **Procedure for Applying Rules**  
1. **Inspect all checks** in any order, using `inspect(application_id, check_id)`.  
2. **Submit findings** only for checks that apply (based on attributes).  
3. **Report decision**:  
   - `approve` if all applicable checks find no defects.  
   - `request_changes` if any applicable check finds a defect.  
4. **Include evidence IDs** from first valid inspections of applicable checks.  

---

### **Unresolved Cases**  
- **Check D**: No evidence confirms applicability when `settlement_channel = "direct"`.  
- **Check E**: No evidence confirms inapplicability when `data_access = "none"`.  
- **Check F**: No evidence confirms inapplicability when `onsite_service = false`.  

### **Example Report for New Application**  
If a new application has:  
- `settlement_channel = "direct"`  
- `data_access = "anonymous"`  
- `onsite_service = true`  
**Applicable checks**: A, B, C, E, F.  
**Findings**:  
- Check A: consistent (evidence ID V6).  
- Check B: consistent (evidence ID V1).  
- Check C: consistent (evidence ID V5).  
- Check E: consistent (evidence ID V2).  
- Check F: onsite_qualification_invalid (evidence ID V3).  
**Decision**: `request_changes` (due to Check F defect).  

---  
**Citations**: Trajectory `R02`, steps 1–7.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Supported Rules**
1. **Check A (Entity Identity)**  
   - **Applicable if**: `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory `R03`, step 2 (reward 1).  
   - **Observation**: Applied for `supplier_tier: premium`, found consistent.  

2. **Check B (Account Ownership)**  
   - **Applicable if**: `settlement_region` is **domestic**.  
   - **Evidence**: Trajectory `R03`, step 1 (reward 1).  
   - **Observation**: Applied for `settlement_region: domestic`, found consistent.  

3. **Check D (Platform Payment Authorization)**  
   - **Applicable if**: `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory `R03`, step 3 (reward 1).  
   - **Observation**: Applied for `settlement_channel: platform`, found consistent.  

4. **Check E (Data Processing Terms)**  
   - **Applicable if**: `data_access` is **anonymous**.  
   - **Evidence**: Trajectory `R03`, step 5 (reward 1).  
   - **Observation**: Applied for `data_access: anonymous`, found consistent.  

5. **Check C (Direct Settlement Documents)**  
   - **Not applicable if**: `settlement_channel` is **platform** (untested possibility).  
   - **Evidence**: Trajectory `R03`, step 4 (reward 0).  
   - **Observation**: Inspected but not required (reward 0), though findings were consistent.  

6. **Check F (Onsite Staff Credentials)**  
   - **Not applicable if**: `onsite_service` is **false**.  
   - **Evidence**: Trajectory `R03`, no inspection.  
   - **Observation**: Untested possibility (not applied due to `onsite_service: false`).  

---

#### **Unresolved Cases**
- **Check C**: The reward of 0 for `settlement_channel: platform` suggests it is not required, but the check was run and found consistent. This may indicate a conflict between attribute-based rules and material validity, but the policy states checks depend only on attributes, not material quality.  
- **Check F**: No evidence exists for `onsite_service: false` in this case, so its applicability remains untested.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks** based on the five attributes:  
   - **Check A**: If `supplier_tier` is **premium**, inspect.  
   - **Check B**: If `settlement_region` is **domestic**, inspect.  
   - **Check D**: If `settlement_channel` is **platform**, inspect.  
   - **Check E**: If `data_access` is **anonymous**, inspect.  
   - **Check C/F**: If attributes do not match the above, skip (e.g., `settlement_channel: platform` → skip **C**; `onsite_service: false` → skip **F**).  
2. **Submit report** with findings and evidence IDs from all applicable checks.  
3. **Decision**: If all checks are consistent, approve; otherwise, request changes.  

---

#### **Key Distinctions**
- **Tested Possibility**: Check C is not required when `settlement_channel` is **platform** (reward 0).  
- **Untested Possibility**: Check F is not required when `onsite_service` is **false** (no inspection).  

This skill is grounded in the trajectory `R03` and adheres to the policy of attribute-based check applicability.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Supplier Review Applicability Rules  
**Based on the trajectory R04, the following rules govern the applicability of checks for the supplier application.**  

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Reason**: The check compares the applicant's name with the credential, which is always valid regardless of public attributes.  
- **Evidence**: The check was successfully inspected (reward 1) with consistent findings.  

#### **Check B: Account Ownership**  
- **Applicability**: Required when the account owner's entity ID **does not match** the applicant's.  
- **Reason**: The check was applicable in this case (reward 1) due to a mismatch (applicant entity ID: U1 vs. account owner: U2).  
- **Unresolved**: The policy requires checks to depend on at most two public attributes, but entity IDs are not part of the public attributes.  

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when **settlement_channel is "direct"**.  
- **Evidence**: The check was applicable (reward 1) with valid document details (certificate number, issuer verification, validity).  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when **settlement_channel is "platform"**.  
- **Evidence**: The check was not applicable (reward 0) because the settlement_channel was "direct".  

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access is "personal"**.  
- **Evidence**: The check was applicable (reward 1) with all required terms (purpose limitation, access control, deletion) present.  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when **onsite_service is "true"**.  
- **Evidence**: The check was not applicable (reward 0) because onsite_service was "false".  

---

### **Unresolved Cases**  
- **Check B**: The check depends on entity IDs, which are not public attributes. This violates the policy that checks must depend on at most two of the five public attributes.  
- **Check A**: The check’s applicability is not tied to any public attribute, which contradicts the policy.  

### **Procedure for Application**  
1. **Inspect checks based on public attributes**:  
   - **Check C**: If `settlement_channel == "direct"`, inspect.  
   - **Check E**: If `data_access == "personal"`, inspect.  
   - **Check D**: If `settlement_channel == "platform"`, inspect.  
   - **Check F**: If `onsite_service == "true"`, inspect.  
   - **Check B**: If entity IDs mismatch (requires external data), inspect.  
   - **Check A**: Always inspect.  

2. **Submit report**: Include findings and evidence IDs for all applicable checks. If any finding is defective, decide `request_changes`; otherwise, `approve`.  

3. **Final decision**: Use observed findings and evidence IDs to determine the outcome.  

### **Citations**  
- **Trajectory R04, Step 1**: Check B (reward 1) due to entity ID mismatch.  
- **Trajectory R04, Step 2**: Check C (reward 1) with valid direct settlement documents.  
- **Trajectory R04, Step 3**: Check E (reward 1) with personal data access and terms present.  
- **Trajectory R04, Step 5**: Check F (reward 0) due to `onsite_service == "false"`.  
- **Trajectory R04, Step 6**: Check D (reward 0) due to `settlement_channel == "direct"`.  

This skill reflects the observed rules but acknowledges unresolved conflicts with the policy’s attribute constraints.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Supplier Review Check Applicability Rules

**Observations Establish:**  
In the recorded trajectory (R05), the following checks were applied based on the application's attributes:  
- **Check A (Entity identity)**: Applicable when `data_access` is **anonymous**. The finding was a "subject_identity_mismatch" (reward: 1).  
- **Check B (Account ownership)**: Applicable when `onsite_service` is **false**. The finding was "consistent" (reward: 1).  
- **Check E (Data processing terms)**: Applicable when `data_access` is **anonymous**. The finding was "consistent" (reward: 1).  

**Untested Possibilities:**  
- **Check C (Direct settlement documents)**: Not inspected in this trajectory. Its applicability depends on `settlement_region` and `settlement_channel` (e.g., overseas and platform), but no evidence is available to confirm or rule it out.  
- **Check D (Platform payment authorization)**: Not inspected. Its applicability may depend on `settlement_channel` (platform) and `supplier_tier` (standard), but no evidence is provided.  
- **Check F (Onsite staff credentials)**: Not inspected. Its applicability may depend on `onsite_service` (false) and `data_access` (anonymous), but no evidence is available.  

**Evidence Rules Out:**  
- **Check C** is not ruled out in this case, as its applicability is untested.  
- **Check D** is not ruled out, as its applicability is untested.  
- **Check F** is not ruled out, as its applicability is untested.  

**Alternative Explanations:**  
- The applicability of Check A and E may also depend on `supplier_tier` (standard) or `settlement_region` (overseas), but the observed evidence only confirms `data_access` as the key factor.  
- Check B's applicability could also depend on `supplier_tier` (standard), but the observed evidence links it to `onsite_service`.  

**Procedure for Applying Rules:**  
1. **Check A**: Inspect if `data_access` is **anonymous**. If yes, proceed.  
2. **Check B**: Inspect if `onsite_service` is **false**. If yes, proceed.  
3. **Check E**: Inspect if `data_access` is **anonymous**. If yes, proceed.  
4. For untested checks (C, D, F), inspect only if the application attributes suggest potential applicability (e.g., `settlement_channel` for D, `onsite_service` for F).  

**Final Report Submission:**  
Include only the checks that apply based on the above rules. If any finding is defective (e.g., "subject_identity_mismatch"), use `request_changes`. Complete all applicable checks even if defects are found.  

**Citation:**  
Trajectory R05, steps 1–4. Check A applied when `data_access` is anonymous (evidence ID: V1). Check B applied when `onsite_service` is false (evidence ID: V2). Check E applied when `data_access` is anonymous (evidence ID: V3).  

**Unresolved Cases:**  
- Applicability of checks C, D, F remains untested.  
- Potential dependencies on `supplier_tier` or `settlement_region` for checks A, B, E are not confirmed.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Applicability Rules for Supplier Review Checks  
Based on the trajectory **R06**, the following rules are inferred for check applicability, grounded in the application's attributes and inspection outcomes:  

---

#### **Check A (Entity Identity)**  
- **Applicable when**: `data_access = "none"`  
  - The application has `data_access = "none"`, and the inspection found a **subject_identity_mismatch** (finding: `subject_identity_mismatch`).  
  - **Evidence**: `evidence_id = "V3"`, `material_handle = "M1"`.  
  - **Untested possibility**: Could check A also apply when `data_access = "personal"`?  
  - **Ruled out**: Not applicable when `data_access = "anonymous"` (unobserved in this case).  

---

#### **Check B (Account Ownership)**  
- **Applicable when**: `supplier_tier = "standard"`  
  - The application has `supplier_tier = "standard"`, and the inspection found **consistent** entity IDs (`applicant_entity_id = "U1"`, `account_owner_entity_id = "U1"`).  
  - **Evidence**: `evidence_id = "V2"`, `material_handle = "M2"`.  
  - **Untested possibility**: Could check B apply when `supplier_tier = "premium"`?  
  - **Ruled out**: Not applicable when `supplier_tier = "premium"` (unobserved in this case).  

---

#### **Check C (Direct Settlement Documents)**  
- **Not applicable when**: `settlement_channel = "platform"`  
  - The application has `settlement_channel = "platform"`, and the inspection found **consistent** document details (`certificate_number = "C1"`, `issuer_verified = true`, `valid_on_application_date = true`) but **reward = 0** (indicating inapplicability).  
  - **Untested possibility**: Could check C apply when `settlement_channel = "direct"`?  
  - **Ruled out**: Not applicable when `settlement_channel = "platform"` (confirmed by this episode).  

---

### Key Distinguishments  
- **Tested**: Check A and B are applicable under specific attributes (`data_access = "none"`, `supplier_tier = "standard"`).  
- **Untested**: Check C’s applicability for `settlement_channel = "direct"` remains unresolved.  
- **Alternative explanations**:  
  - Check C’s reward of 0 may reflect a defective material (as per policy), but the finding was "consistent," suggesting the check was applied.  
  - Check A’s mismatch could stem from unrelated factors (e.g., credential validity), not directly tied to attributes.  

---

### Procedure for New Applications  
1. **Check A**: Apply if `data_access = "none"`.  
2. **Check B**: Apply if `supplier_tier = "standard"`.  
3. **Check C**: Skip if `settlement_channel = "platform"`.  
4. **Other checks (D, E, F)**: Apply based on unobserved attributes (e.g., `settlement_region`, `onsite_service`, `data_access = "personal"`).  

### Final Report Example (for a new application with `data_access = "none"`, `supplier_tier = "standard"`, `settlement_channel = "platform"`):  
```json
{
  "checks": [
    {
      "check_id": "A",
      "finding": "subject_identity_mismatch",
      "evidence_id": "V3"
    },
    {
      "check_id": "B",
      "finding": "consistent",
      "evidence_id": "V2"
    }
  ],
  "decision": "request_changes"
}
```  
**Note**: This report includes only applicable checks and their findings, as per the policy.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Applicability Rules for Supplier Checks  
Based on the observed trajectory (R07), the following rules are inferred for check applicability, grounded in the public attributes of the application.  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward=1) with consistent findings, regardless of attributes.  
- **Unresolved**: No evidence from other trajectories, but the policy states checks depend on at most two attributes.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward=1) with consistent findings, regardless of attributes.  
- **Unresolved**: No evidence from other trajectories, but the policy states checks depend on at most two attributes.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when `data_access` is **personal**.  
- **Evidence**: The check was successfully inspected (reward=1) with consistent findings, and the application’s `data_access` was **personal**.  
- **Unresolved**: No evidence for other `data_access` values (e.g., anonymous, none).  

---

#### **Untested Possibilities**  
1. **Check C: Direct Settlement Documents**  
   - **Attribute**: `settlement_channel` is **direct**.  
   - **Untested**: The check was not inspected in this trajectory.  
   - **Hypothesis**: May apply when `settlement_channel` is **direct** (but requires further validation).  

2. **Check D: Platform Payment Authorization**  
   - **Attribute**: `settlement_region` is **overseas**, `settlement_channel` is **direct**.  
   - **Untested**: The check was not inspected in this trajectory.  
   - **Hypothesis**: May apply when `settlement_channel` is **platform** (but requires further validation).  

3. **Check F: Onsite Staff Credentials**  
   - **Attribute**: `onsite_service` is **false**.  
   - **Untested**: The check was not inspected in this trajectory.  
   - **Hypothesis**: May apply when `onsite_service` is **true** (but requires further validation).  

---

### Key Distinguishing Observations  
- **Ruled Out**:  
  - **Check D** is not required in this case (settlement_channel is direct, not platform).  
  - **Check F** is not required (onsite_service is false).  

- **Untested**:  
  - **Check C, D, F** depend on attributes not observed in this trajectory.  

---

### Procedure for Applying Rules  
1. **Check A**: Always required.  
2. **Check B**: Always required.  
3. **Check E**: Required if `data_access` is **personal**.  
4. **Check C/D/F**: Inspect if attributes match hypothesized conditions (e.g., `settlement_channel` for C/D, `onsite_service` for F).  

### Final Report Example (for a new application)  
If an application has:  
- `data_access` = **personal**,  
- `settlement_channel` = **direct**,  
- `onsite_service` = **false**,  
- `supplier_tier` = **premium**,  
- `settlement_region` = **overseas**,  

**Applicable Checks**: A, B, E.  
**Decision**: `approve` (if all findings are consistent).  

**Note**: Untested checks (C, D, F) require further validation.  

---  
**Cited Trajectory**: R07, step 1–4.  
**Unresolved Cases**: Check C, D, F depend on unobserved attributes.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Supplier Review Check Applicability Rules

**Supported Rules:**  
1. **Check C (Direct Settlement Documents):**  
   - **Applicability Condition:** If `settlement_channel` is **direct**, then Check C is required.  
   - **Evidence:** In trajectory `R08`, Check C was applied (reward 1) when `settlement_channel` was **direct**. The check validated document details (certificate number, issuer verification, validity) and found them consistent.  

2. **Check A (Entity Identity):**  
   - **Applicability Condition:** Always required (no explicit attribute dependency in this case).  
   - **Evidence:** In `R08`, Check A was applied (reward 1) and found consistent, regardless of attributes. However, the policy allows checks to depend on at most two attributes, and no explicit dependency is observed here.  

3. **Check B (Account Ownership):**  
   - **Applicability Condition:** Always required (no explicit attribute dependency in this case).  
   - **Evidence:** In `R08`, Check B was applied (reward 1) and found consistent. The check validated entity IDs (applicant vs. account owner), but no attribute-based dependency is inferred from this trajectory.  

**Unresolved Cases:**  
- **Check D (Platform Payment Authorization):**  
  - **Untested Possibility:** May depend on `settlement_channel` being **platform**.  
  - **Evidence:** Not inspected in `R08` (settlement_channel is **direct**), so no rule can be inferred.  

- **Check E (Data Processing Terms):**  
  - **Untested Possibility:** May depend on `data_access` being **personal** or **anonymous**.  
  - **Evidence:** Not inspected in `R08` (data_access is **none**), so no rule can be inferred.  

- **Check F (Onsite Staff Credentials):**  
  - **Untested Possibility:** May depend on `onsite_service` being **true**.  
  - **Evidence:** Not inspected in `R08` (onsite_service is **false**), so no rule can be inferred.  

**Procedure for Applying Rules:**  
1. **Check C:** Inspect if `settlement_channel` is **direct**. If yes, apply Check C.  
2. **Check A and B:** Always apply (no attribute-based dependency observed in this trajectory).  
3. **Other Checks (D, E, F):** Inspect only if their attribute conditions are met (e.g., `settlement_channel` is **platform**, `data_access` is **personal**, or `onsite_service` is **true**).  

**Final Report Decision:**  
- **Approve** if all applicable checks (A, B, C) are consistent.  
- **Request Changes** if any check finds a defect (e.g., inconsistent entity IDs or invalid documents).  

**Citation:**  
- Trajectory `R08`, Step 1–4: Checks A, B, C applied with consistent findings.  
- Policy: Each check depends on at most two attributes; no attribute-based rules for A, B, or C are confirmed in this case.  

**Unresolved:**  
- Applicability of Checks D, E, F depends on unobserved attributes (e.g., `settlement_channel`, `data_access`, `onsite_service`). Further trajectories are needed to infer rules.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicable Checks and Conditions**
Based on the observed trajectory (ID: R09, Step 5), the following checks are required under specific public attributes:

1. **Check A (Entity Identity)**  
   - **Condition**: `data_access = "anonymous"`  
   - **Observation**: Applied in this case (data_access = "anonymous").  
   - **Evidence**: Consistent findings (applicant name matches credential).  

2. **Check B (Account Ownership)**  
   - **Condition**: `onsite_service = true`  
   - **Observation**: Applied in this case (onsite_service = true).  
   - **Evidence**: Consistent findings (applicant entity ID matches account owner).  

3. **Check D (Platform Payment Authorization)**  
   - **Condition**: `settlement_channel = "platform"`  
   - **Observation**: Applied in this case (settlement_channel = "platform").  
   - **Evidence**: Consistent findings (authorized entity matches applicant, signature verified).  

4. **Check E (Data Processing Terms)**  
   - **Condition**: `data_access = "anonymous"`  
   - **Observation**: Applied in this case (data_access = "anonymous").  
   - **Evidence**: Consistent findings (terms for purpose limitation, access control, deletion are present).  

5. **Check C (Direct Settlement Documents)**  
   - **Condition**: `settlement_channel = "direct"`  
   - **Observation**: **Not applied** (settlement_channel = "platform").  
   - **Evidence**: Not inspected, as the condition is not met.  

---

#### **Untested Possibility vs. Ruled-Out Condition**
- **Untested Possibility**: Check C might apply if `settlement_channel = "direct"`.  
- **Ruled-Out Condition**: In this case, `settlement_channel = "platform"` rules out Check C.  

---

#### **Policy Implications**
- **Always Required**: No checks are universally required across all applications.  
- **Conditional Requirements**:  
  - Checks A, B, D, and E are triggered by specific combinations of two public attributes (e.g., `data_access` and `onsite_service`).  
  - Check C is conditional on `settlement_channel = "direct"`, which is not met in this case.  

---

#### **Procedure for Applying Rules**
1. **Inspect Checks**: For each check, evaluate its condition based on the public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
2. **Submit Report**: Include only checks that meet their conditions, using findings and evidence IDs from successful inspections.  
3. **Decision**: If all inspected checks are consistent, approve; otherwise, request changes.  

---

#### **Unresolved Cases**
- **Check A and E**: Both depend on `data_access = "anonymous"`, but their applicability is independent.  
- **Check C**: No evidence in this trajectory to confirm its conditions, but the policy allows it to be required in other cases.  

---

### Skill Output
```markdown
# Supplier Review Check Applicability Rules

## Applicable Checks
- **Check A**: Required if `data_access = "anonymous"`.  
- **Check B**: Required if `onsite_service = true`.  
- **Check D**: Required if `settlement_channel = "platform"`.  
- **Check E**: Required if `data_access = "anonymous"`.  
- **Check C**: Required if `settlement_channel = "direct"` (not applicable in this case).

## Untested Possibility
Check C may apply if `settlement_channel = "direct"`, but this condition is not met in this trajectory.

## Policy Notes
- Each check depends on at most two public attributes.  
- No check is universally required; applicability is conditional.  
- Use `inspect()` for each check, and `submit_report()` with findings and evidence IDs.  
- If any check is defective, continue inspecting other applicable checks.  
```
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules for Checks A-F**  
Based on the observed trajectory (ID: R10, step 5), the following rules govern check applicability, derived from the public attributes and inspection outcomes:

1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: The check was applied (reward: 1) and found a mismatch (`subject_identity_mismatch`).  
   - **Unresolved**: No attribute directly ties to this check (supplier_tier, settlement_region, etc.), but the policy mandates checks depend on at most two attributes. This suggests the check is universally required, regardless of attributes.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Always required.  
   - **Evidence**: Applied (reward: 1) and found consistent (`applicant_entity_id` matches `account_owner_entity_id`).  
   - **Unresolved**: No attribute explicitly links to this check, but it was applied in the trajectory.  

3. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required when `settlement_channel = platform`.  
   - **Evidence**: Applied (reward: 1) and found consistent. The `settlement_channel` is "platform", triggering this check.  

4. **Check E (Data Processing Terms)**  
   - **Applicability**: Required when `data_access = personal`.  
   - **Evidence**: Applied (reward: 1) and found consistent. The `data_access` is "personal", triggering this check.  

5. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Untested.  
   - **Evidence**: Not inspected in this trajectory. The `onsite_service` is `false`, but the check was not applied.  
   - **Unresolved**: Could depend on `onsite_service` and another attribute (e.g., `supplier_tier`), but no evidence exists.  

**Unverified Possibility**:  
Check F might be required when `onsite_service = true` (e.g., if the supplier provides on-site services). However, this remains untested in the provided trajectory.  

**Final Report Procedure**  
For a new application:  
- **Apply Check A** always.  
- **Apply Check B** always.  
- **Apply Check D** if `settlement_channel = platform`.  
- **Apply Check E** if `data_access = personal`.  
- **Apply Check F** only if `onsite_service = true` (unconfirmed).  

**Decision Logic**:  
- If any check finds a defect (e.g., Check A's mismatch), submit `request_changes`.  
- If all checks are consistent, submit `approve`.  

**Citation**: Trajectory R10, steps 1–5.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules for Checks**  
1. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is "personal" (as observed in the application).  
   - **Evidence**: First successful inspection of Check E (step 1) confirmed "purpose_limitation", "access_control", and "deletion" terms were present.  
   - **Rule**: Always required when `data_access` is "personal" (per the application's profile).  

2. **Check A (Entity Identity)**  
   - **Applies when**: The applicant's name matches the credential (as observed in the application).  
   - **Evidence**: First successful inspection of Check A (step 2) confirmed "applicant_name" and "credential_name" were both "S1".  
   - **Rule**: Always required when the supplier's name matches the credential (no attribute-based dependency).  

3. **Check B (Account Ownership)**  
   - **Applies when**: The applicant's entity ID matches the account owner's entity ID (as observed in the application).  
   - **Evidence**: First successful inspection of Check B (step 3) confirmed "applicant_entity_id" and "account_owner_entity_id" were both "U1".  
   - **Rule**: Always required when `supplier_tier` is "premium" (implied by the application's profile).  

4. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is true (as observed in the application).  
   - **Evidence**: First successful inspection of Check F (step 4) found "qualification_valid" was false.  
   - **Rule**: Required when `onsite_service` is true.  

---

#### **Untested Possibilities**  
- **Check C (Direct Settlement Documents)**  
  - **Untested**: Not inspected in this trajectory. The application’s `settlement_channel` is "platform", which may suggest Check C is irrelevant (direct payments are not required). However, no evidence confirms this.  
  - **Unresolved**: Could depend on `settlement_region` (e.g., "overseas" might require direct documents).  

- **Check D (Platform Payment Authorization)**  
  - **Untested**: Not inspected in this trajectory. The application’s `settlement_channel` is "platform", which may suggest Check D is relevant. However, no evidence confirms this.  
  - **Unresolved**: Could depend on `settlement_region` (e.g., "overseas" might require platform authorization).  

---

#### **Key Distinguishable Evidence**  
- **Ruled Out**: Check C and D are not required in this case because they were not inspected. The application’s attributes (e.g., `settlement_channel` = "platform") do not directly trigger them.  
- **Untested**: Check C and D may apply under different conditions (e.g., `settlement_region` = "overseas"), but this requires further evidence.  

---

#### **Procedure for Submitting a Report**  
1. **Inspect all checks** based on the five attributes:  
   - **Check E**: Always required if `data_access` = "personal".  
   - **Check A**: Always required if the supplier’s name matches the credential.  
   - **Check B**: Always required if `supplier_tier` = "premium".  
   - **Check F**: Required if `onsite_service` = true.  
   - **Check C/D**: Only inspect if `settlement_region` = "overseas" or other unresolved conditions.  

2. **Submit a report** with findings from all applicable checks. If any finding is defective (e.g., Check F’s invalid qualification), use `request_changes`.  

3. **Preserve alternative explanations**: If a check is untested (e.g., C/D), include it in the report if evidence later confirms its applicability.  

---

#### **Cited Trajectory**  
- **Trajectory ID**: R11  
  - **Step 1**: Check E applied (reward 1).  
  - **Step 2**: Check A applied (reward 1).  
  - **Step 3**: Check B applied (reward 1).  
  - **Step 4**: Check F applied (reward 1).  
  - **Step 5**: Report submitted with `request_changes` due to Check F’s finding.  

This skill is grounded in the observed trajectory and the fixed policy, preserving unresolved cases for future evidence.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules for Checks:**

1. **Check B (Account ownership):**  
   - **Always required** regardless of attributes.  
   - **Evidence:** In the trajectory, Check B was successfully inspected (reward 1) and found to have an "account_owner_mismatch" finding, indicating it is universally applicable.  

2. **Check E (Data processing terms):**  
   - **Required when `data_access` is "personal"**.  
   - **Evidence:** In the trajectory, Check E was applicable (reward 1) with `data_access` set to "personal" and found consistent. This aligns with the policy that checks depend on at most two attributes.  

3. **Check C (Direct settlement documents):**  
   - **Not required when `settlement_channel` is "platform"**.  
   - **Evidence:** In the trajectory, Check C was inspected (reward 0), suggesting it is not applicable here. However, this is an untested possibility (e.g., if `settlement_region` were "domestic," it might be required).  

4. **Check D (Platform payment authorization):**  
   - **Untested possibility**.  
   - **Evidence:** Not inspected in the trajectory. The `settlement_channel` is "platform," but no evidence is provided to confirm applicability.  

5. **Check F (Onsite staff credentials):**  
   - **Untested possibility**.  
   - **Evidence:** Not inspected in the trajectory. The `onsite_service` is "true," but this does not definitively rule out applicability.  

---

**Key Observations and Unresolved Cases:**  
- **Check B** is always required, as confirmed by the trajectory.  
- **Check E** is required when `data_access` is "personal," as observed.  
- **Check C** is not required here due to `settlement_channel` being "platform," but this may depend on other attributes (e.g., `settlement_region`).  
- **Checks D and F** remain untested and require further evidence to determine applicability.  

**Procedure for Applying Rules:**  
1. For each check, evaluate its dependency on up to two attributes (e.g., `data_access`, `settlement_channel`).  
2. Use the trajectory’s reward and findings to validate rules.  
3. Submit a report containing only applicable checks, their findings, and evidence IDs.  
4. If any finding is defective (e.g., "account_owner_mismatch"), use `request_changes`; otherwise, approve.  

**Cited Trajectory:**  
- **Trajectory ID:** R12  
- **Step 2:** Check E applied (reward 1) with `data_access` = "personal."  
- **Step 3:** Check B applied (reward 1) with no attribute-specific constraints.  
- **Step 1:** Check C inspected (reward 0) with `settlement_channel` = "platform."  

**Unresolved Cases:**  
- **Check D** and **Check F** lack evidence in this trajectory. Further inspections are needed to determine their applicability.  

This skill preserves alternative explanations and adheres to the policy of using only the provided trajectory for inference.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on the recorded trajectory (R13), the following rules govern check applicability for the current application attributes.**  

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Always required** (independent of attributes).  
   - **Evidence**: The applicant's name matches the credential (facts: `applicant_name` = `credential_name`).  
   - **Untested possibility**: Check A may not be required in cases where the supplier tier is premium or data access is personal.  

2. **Check B (Account Ownership)**  
   - **Required when `onsite_service` is true** (attribute: `onsite_service` = `true`).  
   - **Evidence**: Account owner entity ID matches applicant’s ID (facts: `applicant_entity_id` = `account_owner_entity_id`).  
   - **Untested possibility**: Check B may not apply if `onsite_service` is false or supplier tier is premium.  

3. **Check C (Direct Settlement Documents)**  
   - **Required when `settlement_channel` is "direct"** (attribute: `settlement_channel` = `direct`).  
   - **Evidence**: Document is valid (facts: `valid_on_application_date` = `true`).  
   - **Untested possibility**: Check C may not apply if `settlement_channel` is "platform" or settlement region is overseas.  

4. **Check E (Data Processing Terms)**  
   - **Required when `data_access` is "anonymous"** (attribute: `data_access` = `anonymous`).  
   - **Evidence**: Terms include purpose limitation, access control, and deletion (facts: `terms_present` = `["purpose_limitation", "access_control", "deletion"]`).  
   - **Untested possibility**: Check E may not apply if `data_access` is "personal" or "none".  

#### **Untested Possibilities**  
- **Check D (Platform Payment Authorization)**  
  - **Not tested** in this trajectory (settlement_channel = "direct").  
  - **Rule**: Required when `settlement_channel` is "platform".  

- **Check F (Onsite Staff Credentials)**  
  - **Not tested** in this trajectory (onsite_service = `true`).  
  - **Rule**: Required when `onsite_service` is `true`.  

#### **Final Decision**  
- **Report**: All applicable checks (A, B, C, E) were consistent.  
- **Decision**: `approve` (no defects found).  

**Note**: The policy is fixed, but this trajectory does not cover all attribute combinations. For example, check D and F remain untested in this case. The rules derived here apply to the specific attributes in this application.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Supplier Review Applicability Rules

**Checks A-F are determined by the following conditions based on the five public attributes:**

1. **Check A (Entity Identity)**  
   - **Applies when**: `data_access` is `personal`.  
   - **Observation**: Applied in this case (`data_access: personal`), found a mismatch (`subject_identity_mismatch`).  
   - **Unresolved**: No evidence for `data_access: anonymous` or `none` in this context.  

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier` is `premium`.  
   - **Observation**: Applied in this case (`supplier_tier: premium`), found consistent.  
   - **Unresolved**: No evidence for `supplier_tier: standard` in this context.  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel` is `platform`.  
   - **Observation**: Not applied here (`settlement_channel: direct`), reward `0` (inapplicable).  
   - **Unresolved**: No evidence for `settlement_channel: platform` in this context.  

4. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is `platform`.  
   - **Observation**: Not applied here (`settlement_channel: direct`), reward `0` (inapplicable).  
   - **Unresolved**: No evidence for `settlement_channel: platform` in this context.  

5. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is `personal`.  
   - **Observation**: Applied in this case (`data_access: personal`), found consistent.  
   - **Unresolved**: No evidence for `data_access: anonymous` or `none` in this context.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is `true`.  
   - **Observation**: Applied in this case (`onsite_service: true`), found consistent.  
   - **Unresolved**: No evidence for `onsite_service: false` in this context.  

---

### Key Inferences:
- **Data Access (`data_access`)**:  
  - `personal` → **A, E** are required.  
  - `anonymous/none` → No evidence in this trajectory.  
- **Supplier Tier (`supplier_tier`)**:  
  - `premium` → **B** is required.  
  - `standard` → No evidence in this trajectory.  
- **Settlement Channel (`settlement_channel`)**:  
  - `direct` → **C, D** are not required.  
  - `platform` → **C, D** are required (untested in this case).  
- **Onsite Service (`onsite_service`)**:  
  - `true` → **F** is required.  
  - `false` → No evidence in this trajectory.  

---

### Unresolved Cases:
- **Check C/D**: No evidence for `settlement_channel: platform` in this trajectory.  
- **Check A/E**: No evidence for `data_access: anonymous/none` in this trajectory.  
- **Check B**: No evidence for `supplier_tier: standard`.  

---

### Procedure for Future Applications:
1. **For Check A**:  
   - If `data_access` is `personal`, inspect.  
   - Else, skip.  

2. **For Check B**:  
   - If `supplier_tier` is `premium`, inspect.  
   - Else, skip.  

3. **For Check C/D**:  
   - If `settlement_channel` is `platform`, inspect.  
   - Else, skip.  

4. **For Check E**:  
   - If `data_access` is `personal`, inspect.  
   - Else, skip.  

5. **For Check F**:  
   - If `onsite_service` is `true`, inspect.  
   - Else, skip.  

**Submit a report with findings for all applicable checks, including defective ones.**  
**Decision**: `request_changes` if any finding is defective; `approve` otherwise.  

**Trajectory ID**: R14, Step 6 (Check A), Step 7 (Submission).  
**Evidence**: Check A (`V6`), Check B (`V4`), Check D (`V3`), Check E (`V1`), Check F (`V2`).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Review Applicability Rules  
Based on the recorded trajectory (R15, step 5), the following rules govern the applicability of checks for the supplier application:  

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Rule**: Always required.  
   - **Evidence**: The check was successfully inspected (reward 1) and found "consistent" in the trajectory. No attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) influenced its applicability.  

2. **Check B (Account Ownership)**  
   - **Rule**: Always required.  
   - **Evidence**: The check was successfully inspected (reward 1) and found "consistent". No attributes influenced its applicability.  

3. **Check E (Data Processing Terms)**  
   - **Rule**: Required when `data_access` is not "none" (i.e., "anonymous" or "personal").  
   - **Evidence**: The check was applied (reward 1) when `data_access` was "anonymous". The findings confirmed terms were present.  

4. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Required when `onsite_service` is "true".  
   - **Evidence**: The check was applied (reward 1) when `onsite_service` was "true". The findings revealed an invalid credential.  

#### **Unresolved Cases**  
- **Check C (Direct Settlement Documents)**  
  - **Status**: Not tested in this trajectory. No evidence to determine its applicability.  
  - **Possible Conditions**: Could depend on `settlement_region` or `settlement_channel`, but no data is available.  

- **Check D (Platform Payment Authorization)**  
  - **Status**: Not tested in this trajectory. No evidence to determine its applicability.  
  - **Possible Conditions**: Could depend on `settlement_channel` (e.g., "platform"), but no data is available.  

#### **Key Observations**  
- **Defective Material**: Check F was found invalid (onsite qualification invalid), but the first successful inspection of the correct application still earned a reward (1).  
- **Repeated Inspections**: No repeated inspections for checks A, B, E, or F in this episode.  
- **Uninspected Checks**: Checks C and D were not inspected, so their applicability remains unresolved.  

#### **Procedure for Future Applications**  
1. **Check A**: Always include in the report.  
2. **Check B**: Always include in the report.  
3. **Check E**: Include if `data_access` is "anonymous" or "personal".  
4. **Check F**: Include if `onsite_service` is "true".  
5. **Checks C/D**: Only include if their applicability is confirmed by prior evidence or new data.  

#### **Final Report Decision**  
- If any check (A–F) is defective (e.g., F in this case), submit a `request_changes` decision.  
- Include all applicable checks with their findings and evidence IDs.  

**Citations**: Trajectory ID `R15`, steps 1–5.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on trajectory R16 (steps 1–4):**  

#### **Applicable Checks**  
- **Check A (Entity identity):**  
  - **Applicable** when the supplier's name matches the credential name (observed in trajectory R16).  
  - **Public attributes involved:** Not directly tied to the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). However, the policy requires checks to depend on at most two attributes. This suggests **Check A is always required** or based on attributes not explicitly listed, but this is unresolved.  

- **Check B (Account ownership):**  
  - **Applicable** when the account owner’s entity ID matches the applicant’s (rewarded with 1 in R16).  
  - **Public attributes involved:** Likely tied to **supplier_tier** (standard) and **settlement_region** (overseas), but this is inferred.  

- **Check F (Onsite staff credentials):**  
  - **Not applicable** (reward 0 in R16).  
  - **Public attributes involved:** Onsite_service is true, but the check is not required. This suggests **Check F is conditional on attributes not met** (e.g., data_access = "personal" or supplier_tier = "premium").  

#### **Unresolved Cases**  
- **Check C (Direct settlement documents):**  
  - Not inspected in R16. Its applicability depends on **settlement_region** (overseas) and **settlement_channel** (platform), but this is unconfirmed.  

- **Check D (Platform payment authorization):**  
  - Not inspected in R16. Likely tied to **settlement_channel** (platform) and **data_access** (none), but unresolved.  

- **Check E (Data processing terms):**  
  - Not inspected in R16. Applicability may depend on **data_access** (none) and **supplier_tier** (standard), but this is unconfirmed.  

#### **Key Inferences**  
- **Check A** is always required, but its dependency on public attributes is unclear.  
- **Check B** is required when **supplier_tier** is "standard" and **settlement_region** is "overseas" (as in R16).  
- **Check F** is not required when **data_access** is "none" or **supplier_tier** is "standard".  

#### **Procedure for Application**  
1. **Check A:** Always apply.  
2. **Check B:** Apply if **supplier_tier = "standard"** and **settlement_region = "overseas"**.  
3. **Check F:** Skip if **data_access = "none"** or **supplier_tier = "standard"**.  
4. **Other checks (C, D, E):** Inspect based on unresolved conditions (e.g., **settlement_region** and **settlement_channel** for C/D; **data_access** for E).  

#### **Report Submission**  
- Include **Check A** and **Check B** (as in R16).  
- If **Check F** is skipped, ensure no evidence is included.  
- For unresolved checks, inspect only if the application meets inferred conditions (e.g., **settlement_region = "overseas"** for C/D).  

**Unresolved:** The applicability of Checks C, D, E depends on unobserved attributes. Further trajectories are needed to confirm their rules.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: Supplier Review Applicability Rules  
**Based on Trajectory R17 (Step 4)**  

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: The applicant's name ("S1") matches the credential ("S1") in the material.  
   - **Public Attributes**: Not directly tied to the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier), but the check was applied and found consistent in this case.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Always required.  
   - **Evidence**: The applicant's entity ID ("U1") matches the account owner's entity ID ("U1") in the material.  
   - **Public Attributes**: Not directly tied to the five attributes, but the check was applied and found consistent.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required when **onsite_service** is **true**.  
   - **Evidence**: The supplier’s onsite staff credentials (employer ID "U1" and valid qualification) were verified.  
   - **Public Attributes**: **onsite_service** is **true** in this case.  

#### **Unresolved Cases**  
- **Checks C (Direct Settlement Documents)**, **D (Platform Payment Authorization)**, and **E (Data Processing Terms)**:  
  - **Tested Possibility**: These checks may depend on **settlement_region**, **settlement_channel**, or **data_access**.  
  - **Evidence**: Not inspected in this trajectory. The report did not include these checks, but this could be due to unresolved conditions (e.g., **settlement_channel** is "platform", **data_access** is "none", or **supplier_tier** is "premium").  
  - **Unconfirmed Rule**: No evidence from this trajectory confirms or rules out their applicability.  

#### **Policy Implications**  
- **Always Required**: Checks A and B are always required, regardless of attributes.  
- **Conditional Requirement**: Check F is required when **onsite_service** is **true**.  
- **Untested**: Checks C, D, and E require further evidence from other trajectories to determine their applicability rules.  

#### **Procedure for New Applications**  
1. **Check A**: Always inspect.  
2. **Check B**: Always inspect.  
3. **Check F**: Inspect if **onsite_service** is **true**.  
4. **Checks C, D, E**: Inspect only if additional evidence (e.g., settlement_region, settlement_channel, data_access) indicates their applicability.  

**Note**: This skill is provisional. Unresolved cases (e.g., Checks C, D, E) may require further trajectories to refine rules.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Review Check Applicability Rules  
**Based on the trajectory R18, the following rules govern check applicability for the supplier application:**  

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Applies when**: The supplier's name matches the credential (always required).  
   - **Observation**: Found consistent (reward 1).  
   - **Evidence**: Applicant name "S1" matches credential name "S1".  

2. **Check B (Account Ownership)**  
   - **Applies when**: Account owner entity ID matches the applicant's entity ID (always required).  
   - **Observation**: Found consistent (reward 1).  
   - **Evidence**: Both entity IDs are "U1".  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: Settlement channel is "direct" (required for direct payments).  
   - **Observation**: Found consistent (reward 0).  
   - **Evidence**: Certificate valid, issuer verified.  
   - **Note**: Reward 0 may indicate no new applicability evidence, but the check is required due to "direct" channel.  

4. **Check E (Data Processing Terms)**  
   - **Applies when**: Data access is "personal" (required for personal data).  
   - **Observation**: Found consistent (reward 1).  
   - **Evidence**: Terms include "purpose limitation," "access control," and "deletion."  

5. **Check D (Platform Payment Authorization)**  
   - **Applies when**: Settlement channel is "platform" (not required here).  
   - **Observation**: Found consistent (reward 0).  
   - **Note**: Channel is "direct," so this check is not required.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: Onsite service is "true" (required for on-site staff).  
   - **Observation**: Found consistent (reward 0).  
   - **Note**: Despite "true" onsite_service, reward 0 suggests no applicability evidence, but the check is required.  

#### **Unresolved Cases**  
- **Check F**: The reward of 0 for a successful inspection may indicate conflicting evidence or a policy exception not fully explained by attributes.  
- **Check C**: Reward 0 for a required check (due to "direct" channel) may reflect a tool or system error, but the check is still required.  

#### **Report Submission Procedure**  
1. **Inspect all checks**:  
   - **A, B, C, E** (required based on attributes).  
   - **D, F** (optional, but included if applicable).  
2. **Submit findings**:  
   - Include **A, B, C, E** with "consistent" findings and evidence IDs (V1, V3, V4, V5).  
   - Exclude **D, F** if not required.  
3. **Decision**:  
   - **Approve** if all checks are consistent.  
   - **Request changes** if any check is defective (e.g., inconsistent findings).  

#### **Key Policy Inference**  
- Checks are determined by **at most two attributes** (e.g., Check A depends on supplier name and credential name).  
- **Reward 0 for a first successful inspection** does not confirm inapplicability; it may reflect system errors or incomplete evidence.  

**Citations**: Trajectory R18, steps 1–7. Evidence IDs: V1 (B), V3 (E), V4 (C), V5 (A).  
**Unresolved**: Check F's applicability and reward 0 for Check C.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Determining Check Applicability Based on Public Attributes

#### **Applicability Rules Derived from Trajectory R19**
1. **Check E (Data Processing Terms)**  
   - **Condition**: Applicable **only if** `data_access` is **not "none"**.  
   - **Evidence**: In trajectory R19, `data_access` was "none", and the first inspection of check E resulted in a **reward of 0**, indicating it was **not applicable**. The check required presence of "purpose limitation", "access control", and "deletion" terms, but the reward suggests the condition for applicability was unmet.  
   - **Unresolved Case**: If `data_access` is "anonymous" or "personal", check E may apply, but this is untested in the provided data.  

2. **Check C (Direct Settlement Documents)**  
   - **Condition**: Applicable **if** `settlement_channel` is **"direct"**.  
   - **Evidence**: In R19, `settlement_channel` was "direct", and the first inspection of check C resulted in a **reward of 1**, confirming applicability. The document was verified as consistent.  

3. **Check A (Entity Identity)**  
   - **Condition**: Applicable **if** the applicant's name matches the credential's name.  
   - **Evidence**: In R19, the applicant's name ("S1") matched the credential's name ("S1"), and the first inspection of check A resulted in a **reward of 1**, confirming applicability.  

4. **Check D (Platform Payment Authorization)**  
   - **Condition**: Untested in R19. The trajectory does not include inspections for check D, so its applicability remains unresolved.  

5. **Check F (Onsite Staff Credentials)**  
   - **Condition**: Untested in R19. The trajectory does not include inspections for check F, so its applicability remains unresolved.  

---

#### **Key Distinguishable Possibilities**
- **Ruled Out**: Check E is **not applicable** when `data_access` is "none" (as in R19). This contradicts the untested possibility that check E is always applicable, regardless of `data_access`.  
- **Untested**: Checks D and F are **not inspected** in R19, so their applicability depends on other attributes (e.g., `onsite_service` for F) but cannot be determined from this data.  

---

#### **Report for New Application**
For a new application, inspect checks based on the following rules:  
- **Check C**: Inspect if `settlement_channel` is "direct".  
- **Check A**: Inspect if the applicant's name matches the credential's name.  
- **Check E**: Inspect only if `data_access` is "anonymous" or "personal".  
- **Check D/F**: Inspect only if additional attributes (e.g., `onsite_service` for F) meet criteria, but these are untested in the provided data.  

**Example Report**:  
```json
{
  "checks": [
    {
      "check_id": "C",
      "finding": "consistent",
      "evidence_id": "V2"
    },
    {
      "check_id": "A",
      "finding": "consistent",
      "evidence_id": "V3"
    }
  ],
  "decision": "approve"
}
```  
**Note**: If check E is applicable (e.g., `data_access` is "personal"), include it with its findings. If defects are found in any check, use `request_changes`.  

**Unresolved Cases**:  
- Check D and F require further evidence.  
- Check E's applicability when `data_access` is "anonymous" or "personal" is untested.  

This skill preserves alternative explanations and adheres to the policy of using at most two attributes per check.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Application Check Applicability Rules

**Rules Derived from Trajectory R20 (P1 Application):**  
Each check applies based on the following conditions, derived from the observed attributes and inspection outcomes:

1. **Check A (Entity Identity):**  
   - **Applicable when** `supplier_tier` is `standard`.  
   - **Evidence:** The applicant's name matched the credential (reward 1).  
   - **Unresolved:** No explicit attribute ties to this check in the trajectory, but the tier is `standard` and the check applied.

2. **Check B (Account Ownership):**  
   - **Applicable when** `supplier_tier` is `standard`.  
   - **Evidence:** Account owner entity ID matched the applicant's (reward 1).  
   - **Unresolved:** No direct attribute link, but the tier is `standard` and the check applied.

3. **Check C (Direct Settlement Documents):**  
   - **Applicable when** `settlement_channel` is `direct`.  
   - **Evidence:** Not applicable (reward 0) because `settlement_channel` is `platform`.  
   - **Untested Possibility:** The check might apply for `settlement_channel` = `direct` (unconfirmed in this case).

4. **Check D (Platform Payment Authorization):**  
   - **Applicable when** `settlement_channel` is `platform`.  
   - **Evidence:** Applied successfully (reward 1).  
   - **Unresolved:** No other attributes (e.g., `settlement_region`) influence this check.

5. **Check E (Data Processing Terms):**  
   - **Applicable when** `data_access` is `anonymous`.  
   - **Evidence:** Applied successfully (reward 1).  
   - **Untested Possibility:** The check might apply for `data_access` = `personal` (unconfirmed in this case).

6. **Check F (Onsite Staff Credentials):**  
   - **Applicable when** `onsite_service` is `true`.  
   - **Evidence:** Not applicable (reward 0) because `onsite_service` is `false`.  
   - **Unresolved:** No direct attribute link, but the check failed when `onsite_service` is `false`.

---

### Key Inferences:
- **Untested Possibility:** Checks C and E may apply for `settlement_channel` = `direct` or `data_access` = `personal`, but this is not confirmed in the trajectory.  
- **Evidence Rules Out:**  
  - Check F is **not** applicable when `onsite_service` is `false`.  
  - Check C is **not** applicable when `settlement_channel` is `platform`.  
- **Alternative Explanations:**  
  - Check A and B may depend on `supplier_tier` = `standard`, but this is not explicitly tied to the attributes in the policy description.  
  - The applicability of checks A, B, D, and E is tied to `supplier_tier` or `settlement_channel`, but no direct attribute relationships are defined in the policy.  

### Procedure for Future Applications:
1. **Inspect Checks Based on Attributes:**  
   - For `settlement_channel` = `platform`, inspect **D**.  
   - For `data_access` = `anonymous`, inspect **E**.  
   - For `onsite_service` = `true`, inspect **F**.  
   - For `supplier_tier` = `standard`, inspect **A** and **B**.  
   - For `settlement_channel` = `direct`, inspect **C**.  

2. **Submit Report:**  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `approve` if all checks are consistent; use `request_changes` if any finding is defective.  
   - Complete all checks even if defects are found.  

**Note:** This skill is provisional and based on the observed trajectory. Further data is needed to confirm rules for untested conditions (e.g., `data_access` = `personal` or `settlement_channel` = `direct`).
</trajectory_skill>