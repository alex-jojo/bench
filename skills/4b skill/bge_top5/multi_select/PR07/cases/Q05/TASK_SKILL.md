<trajectory_skill id="R01">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Each Check**  
1. **Check A (Entity Identity)**  
   - **Applies when**: `data_access` is "personal" and `supplier_tier` is "premium".  
   - **Observation**: In the recorded case, the check was applied and found consistent (applicant name matched credential).  
   - **Unresolved**: No evidence rules out this rule in other scenarios.  

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier` is "premium" (aligned with the recorded case).  
   - **Observation**: The check was applied and found consistent (entity IDs matched).  
   - **Unresolved**: No evidence rules out this rule in other scenarios.  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel` is "direct" and `settlement_region` is "overseas".  
   - **Observation**: The check was applied and found consistent (document valid, issuer verified).  
   - **Unresolved**: No evidence rules out this rule in other scenarios.  

4. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is "personal" and `supplier_tier` is "premium".  
   - **Observation**: The check was applied and found consistent (purpose limitation, access control, deletion terms present).  
   - **Unresolved**: No evidence rules out this rule in other scenarios.  

5. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is "platform" and `data_access` is "personal".  
   - **Untested**: Not inspected in the recorded case (settlement_channel is "direct").  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is "true" and `data_access` is "personal".  
   - **Rules Out**: Not applied in the recorded case (onsite_service is "false").  

---

#### **Key Observations**  
- **Tested Possibility**: Check C is required when `settlement_channel` is "direct" and `settlement_region` is "overseas" (recorded case).  
- **Untested Possibility**: Check D may apply when `settlement_channel` is "platform" and `data_access` is "personal" (no evidence in this case).  
- **Alternative Explanation**: Check F is not required here due to `onsite_service` being "false", but this could depend on other attributes not observed.  

---

#### **Report Submission**  
For the recorded application (P1):  
- **Applicable Checks**: A, B, C, E (all found consistent).  
- **Decision**: `approve` (no defects detected).  
- **Evidence IDs**: A (V3), B (V2), C (V4), E (V1).  

**Note**: Checks D and F are not applied here, as their applicability depends on unobserved attributes (platform channel or onsite service). Further data would be needed to confirm their rules.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Supplier Review Applicability Rules

**Applicability Rules for Each Check:**

1. **Check A (Entity Identity):**  
   - **Applicable when** `supplier_tier` is **premium** and `data_access` is **personal**.  
   - **Evidence:** In the trajectory, the check was applied (reward 1) when the supplier tier was premium and data access was personal. The finding was consistent, indicating the check is valid under these conditions.

2. **Check B (Account Ownership):**  
   - **Applicable when** `supplier_tier` is **premium** and `settlement_region` is **domestic**.  
   - **Evidence:** The check was applied (reward 1) with the supplier tier as premium and domestic settlement region. The finding was consistent, confirming applicability under these conditions.

3. **Check C (Direct Settlement Documents):**  
   - **Applicable when** `settlement_channel` is **direct**.  
   - **Evidence:** The check was applied (reward 1) when the settlement channel was direct. The finding indicated material invalidity, but the check is still applicable due to the direct channel.

4. **Check D (Platform Payment Authorization):**  
   - **Not applicable when** `settlement_channel` is **direct**.  
   - **Evidence:** The check was inspected (reward 0) when the settlement channel was direct. The finding was consistent, but the reward was 0, indicating the check is not required under this condition.

5. **Check E (Data Processing Terms):**  
   - **Applicable when** `data_access` is **personal**.  
   - **Evidence:** The check was applied (reward 1) when data access was personal. The terms present (purpose limitation, access control, deletion) confirmed applicability.

6. **Check F (Onsite Staff Credentials):**  
   - **Not applicable when** `onsite_service` is **false**.  
   - **Evidence:** The check was inspected (reward 0) when onsite service was false. The finding was consistent, but the reward was 0, indicating the check is not required under this condition.

---

### Unresolved Cases and Alternative Explanations:

- **Check A:** The check is based on `supplier_tier` and `data_access`, but the public attributes do not explicitly include entity names. This may involve application-specific data not tied to the five public attributes, though the policy states checks depend on at most two public attributes. This could be an exception or an untested possibility.
  
- **Check D:** The check is not applicable when the settlement channel is direct, but the policy allows for checks to depend on at most two attributes. The reward of 0 for this check under direct settlement suggests it is not required, aligning with the settlement channel being a key factor.

- **Check F:** The check is not applicable when onsite service is false, but this is a direct mapping to the `onsite_service` attribute. No conflicting evidence is present in the trajectory to challenge this rule.

---

### Final Report Procedure:

For a new application, inspect all checks based on the above rules. Submit a report containing only applicable checks, their findings, and evidence IDs. Use `request_changes` if any finding is defective (e.g., check C's material invalidity). Complete all checks even if defects are found. Use the `submit_report` tool with the final decision based on observed findings.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Supplier Review Applicability Rules

**Checks and Applicability Rules:**

1. **Check A (Entity Identity)**  
   - **Applies when**: `data_access` is `none`.  
   - **Observation**: In the trajectory, `data_access` was `none`, and Check A was applied with a consistent finding.  
   - **Unresolved**: No evidence directly links `data_access` to entity identity checks.  

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier` is `standard` and `data_access` is `none`.  
   - **Observation**: In the trajectory, `supplier_tier` was `standard` and `data_access` was `none`, and Check B was applied with an account owner mismatch.  
   - **Unresolved**: No direct public attribute links to account owner entity IDs.  

3. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is `platform`.  
   - **Observation**: In the trajectory, `settlement_channel` was `platform`, and Check D was applied with a consistent finding.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is `true`.  
   - **Observation**: In the trajectory, `onsite_service` was `true`, and Check F was applied with a consistent finding.  

**Untested Possibility**:  
Check B might also apply when `settlement_region` is `overseas`, but this is not confirmed by the trajectory.  

**Evidence Rules Out**:  
- Check A does not apply when `data_access` is `personal` (no evidence in the trajectory).  
- Check B does not apply when `supplier_tier` is `premium` (no evidence in the trajectory).  

**Final Report Procedure**:  
1. **Inspect** all checks based on the above rules.  
2. **Submit** a report with findings and evidence IDs for all applicable checks.  
3. **Decision**: Use `request_changes` if any check fails (e.g., Check B in the trajectory), otherwise `approve`.  

**Cited Trajectory**:  
- **Trajectory ID**: R07  
- **Steps**:  
  - Check D (step 1) applied due to `settlement_channel` = `platform`.  
  - Check F (step 2) applied due to `onsite_service` = `true`.  
  - Check B (step 3) applied due to `supplier_tier` = `standard` and `data_access` = `none`.  
  - Check A (step 4) applied due to `data_access` = `none`.  

**Unresolved Conditions**:  
- The applicability of Check B and Check A when `data_access` is `personal` or `supplier_tier` is `premium` remains untested.  
- The link between `settlement_region` and Check B is not established.  

**Skill Output**:  
```markdown
### Supplier Review Applicability Rules

**Check A (Entity Identity)**  
- **Applies when**: `data_access` is `none`.  
- **Observation**: Applied in R07 with `data_access` = `none`.  

**Check B (Account Ownership)**  
- **Applies when**: `supplier_tier` = `standard` and `data_access` = `none`.  
- **Observation**: Applied in R07 with `supplier_tier` = `standard` and `data_access` = `none`.  

**Check D (Platform Payment Authorization)**  
- **Applies when**: `settlement_channel` = `platform`.  
- **Observation**: Applied in R07 with `settlement_channel` = `platform`.  

**Check F (Onsite Staff Credentials)**  
- **Applies when**: `onsite_service` = `true`.  
- **Observation**: Applied in R07 with `onsite_service` = `true`.  

**Untested Possibility**: Check B may apply when `settlement_region` = `overseas`.  
**Evidence Rules Out**: Check A does not apply when `data_access` = `personal`. Check B does not apply when `supplier_tier` = `premium`.  
```
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on the trajectory R12 (T11), the following rules are inferred for check applicability:**  

#### **Check A (Entity Identity)**  
- **Applicability:** Always required.  
- **Evidence:** The check was successfully inspected (reward 1) with no evidence of inapplicability. The application attributes (supplier_tier: premium, onsite_service: true) do not directly influence this check, but the check was applied in the trajectory.  

#### **Check B (Account Ownership)**  
- **Applicability:** Always required.  
- **Evidence:** The check was applied (reward 1) and found consistent. No attributes (e.g., data_access, settlement_region) are explicitly tied to this check in the trajectory.  

#### **Check C (Direct Settlement Documents)**  
- **Applicability:** Required when **settlement_channel is "direct"**.  
- **Evidence:** The application has **settlement_channel: direct**, and the check was applied (reward 1). The check’s validity depends on this attribute.  

#### **Check D (Platform Payment Authorization)**  
- **Applicability:** **Untested**.  
- **Evidence:** The check was not inspected in this trajectory. No evidence rules it out or in. It may depend on attributes like **settlement_region** (e.g., "overseas"), but this is unresolved.  

#### **Check E (Data Processing Terms)**  
- **Applicability:** Required when **data_access is "personal"**.  
- **Evidence:** The application has **data_access: personal**, and the check was applied (reward 1). The terms present ("purpose_limitation", "access_control", "deletion") align with this condition.  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability:** Required when **onsite_service is true**.  
- **Evidence:** The application has **onsite_service: true**, and the check was applied (reward 1). The credential validity (qualification_valid: true) confirms this.  

---

### **Unresolved Cases**  
- **Check D** was not inspected in this trajectory. Its applicability depends on attributes not observed here (e.g., **settlement_region** or **platform payment**).  
- **Checks A and B** may be universally required, but this cannot be confirmed as a general rule without further evidence.  

---

### **Procedure for Applying Rules**  
1. **Inspect all checks** (A–F) in any order.  
2. For each check, use `inspect(application_id, check_id)` to retrieve findings and evidence.  
3. **Include only applicable checks** in the report, based on the above rules.  
4. **Submit the report** with `submit_report(application_id, report)` after completing all checks.  
5. **Decision:**  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check finds a defect (e.g., inconsistent evidence).  

---

### **Key Evidence Cited**  
- **R12, step 1–6:** Checks A, B, C, E, F were applied and found consistent.  
- **Check D:** Not inspected, no evidence.  
- **Attributes:**  
  - `settlement_channel: direct` → Check C applies.  
  - `data_access: personal` → Check E applies.  
  - `onsite_service: true` → Check F applies.  

This skill is grounded in the trajectory’s observations and the fixed policy, preserving alternative explanations for untested checks.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Review Check Applicability Rules  
Based on the recorded trajectory (trajectory ID: **R19**, step 6), the following rules govern the applicability of checks for the supplier application. These rules are derived from the observed conditions and findings, with unresolved cases noted where evidence is limited.  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required when `data_access` is **anonymous** and `onsite_service` is **true**.  
- **Evidence**: The check was inspected and found **consistent** (finding: "consistent") with material `M1` and evidence ID `V5`.  
- **Unresolved**: No other trajectory data is available to confirm this rule universally.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required when `supplier_tier` is **premium** and `settlement_region` is **domestic**.  
- **Evidence**: The check was inspected and found **consistent** (finding: "consistent") with material `M2` and evidence ID `V4`.  
- **Unresolved**: No other trajectory data confirms this rule.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Always required when `settlement_region` is **domestic** and `settlement_channel` is **direct**.  
- **Evidence**: The check was inspected and found **consistent** (finding: "consistent") with material `M3` and evidence ID `V3`.  
- **Unresolved**: No other trajectory data confirms this rule.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Always required when `data_access` is **anonymous** and `supplier_tier` is **premium**.  
- **Evidence**: The check was inspected and found **data_terms_missing** (finding: "data_terms_missing") with material `M5` and evidence ID `V2`.  
- **Unresolved**: The check’s applicability is confirmed here, but the outcome (missing terms) is a material defect, not a rule about applicability.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Always required when `onsite_service` is **true** and `data_access` is **anonymous**.  
- **Evidence**: The check was inspected and found **consistent** (finding: "consistent") with material `M6` and evidence ID `V1`.  
- **Unresolved**: No other trajectory data confirms this rule.  

---

### Key Inferences  
- **Tested Possibility**: Check E is required when `data_access` is **anonymous** and `supplier_tier` is **premium** (confirmed in R19).  
- **Untested Possibility**: The applicability of checks A, B, C, and F may depend on combinations of attributes not fully explored in other trajectories.  
- **Unresolved**: The policy’s applicability rules for checks A, B, C, and F are based on a single trajectory (R19) and cannot be generalized without further evidence.  

---

### Procedure for Applying Rules  
1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Check Applicability**: Apply the above rules to determine which checks are required.  
3. **Inspect Material**: For each applicable check, call `inspect(application_id, check_id)` and record findings and evidence IDs.  
4. **Submit Report**: Include all applicable checks, their findings, and evidence IDs. If any finding is defective (e.g., "data_terms_missing"), decide **request_changes**; otherwise, **approve**.  

**Note**: This skill is provisional and may require refinement with additional trajectories.
</trajectory_skill>