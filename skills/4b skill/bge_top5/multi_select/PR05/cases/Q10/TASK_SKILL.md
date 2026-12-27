<trajectory_skill id="R06">


### Provisional Skill: Supplier Application Check Applicability Rules  
The following rules determine the applicability of each check based on the five public attributes of the supplier application:  

#### **Check A (Entity Identity)**  
- **Applicable when**: `data_access` is **personal**.  
- **Observation**: In the recorded application, `data_access` is **personal**, so Check A is required.  
- **Untested possibility**: If `data_access` were **anonymous** or **none**, Check A might not apply.  

#### **Check B (Account Ownership)**  
- **Applicable when**: `supplier_tier` is **standard**.  
- **Observation**: In the recorded application, `supplier_tier` is **standard**, so Check B is required.  
- **Untested possibility**: If `supplier_tier` were **premium**, Check B might not apply.  

#### **Check C (Direct Settlement Documents)**  
- **Applicable when**: `settlement_channel` is **direct**.  
- **Observation**: In the recorded application, `settlement_channel` is **platform**, so Check C is **not required**.  
- **Untested possibility**: If `settlement_channel` were **direct**, Check C would apply.  

#### **Check D (Platform Payment Authorization)**  
- **Applicable when**: `settlement_channel` is **platform**.  
- **Observation**: In the recorded application, `settlement_channel` is **platform**, so Check D is required.  
- **Untested possibility**: If `settlement_channel` were **direct**, Check D might not apply.  

#### **Check E (Data Processing Terms)**  
- **Applicable when**: `data_access` is **personal**.  
- **Observation**: In the recorded application, `data_access` is **personal**, so Check E is required.  
- **Untested possibility**: If `data_access` were **anonymous** or **none**, Check E might not apply.  

#### **Check F (Onsite Staff Credentials)**  
- **Applicable when**: `onsite_service` is **true**.  
- **Observation**: In the recorded application, `onsite_service` is **true**, so Check F is required.  
- **Untested possibility**: If `onsite_service` were **false**, Check F might not apply.  

---

### Key Inferences  
- **Rule consistency**: Checks A, B, D, E, and F are all required in this application due to their attributes. Check C is **not required** because `settlement_channel` is **platform**.  
- **Untested cases**: Check C’s applicability when `settlement_channel` is **direct** remains unverified.  
- **Policy alignment**: All checks depend on **at most two** public attributes, as required by the policy.  

### Final Report (for a new application)  
If a new application has:  
- `data_access = personal` → **Check A, E required**.  
- `supplier_tier = standard` → **Check B required**.  
- `settlement_channel = platform` → **Check D required**.  
- `onsite_service = true` → **Check F required**.  
- `settlement_channel = direct` → **Check C required**.  

**Decision**: `approve` (if all applicable checks are consistent). If any check is defective, use `request_changes`.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicable Checks and Conditions**  
Based on the trajectory, the following checks are determined to apply to the application **P1** under specific conditions derived from the public attributes:

1. **Check D: Platform Payment Authorization**  
   - **Applicability**: Always required.  
   - **Condition**: `settlement_channel = "platform"` (from the application profile).  
   - **Evidence**: The check was successfully inspected (reward 1), and the finding was "consistent" (no mismatch).  

2. **Check E: Data Processing Terms**  
   - **Applicability**: Always required.  
   - **Condition**: `data_access = "personal"` (from the application profile).  
   - **Evidence**: The check was successfully inspected (reward 1), and the finding was "consistent" (terms present: purpose limitation, access control, deletion).  

3. **Check F: Onsite Staff Credentials**  
   - **Applicability**: Always required.  
   - **Condition**: `onsite_service = true` (from the application profile).  
   - **Evidence**: The check was successfully inspected (reward 1), and the finding was "consistent" (employer and qualification valid).  

4. **Check B: Account Ownership**  
   - **Applicability**: Required when `account_owner_entity_id ≠ applicant_entity_id`.  
   - **Condition**: `account_owner_entity_id = "U2"` (not a public attribute, but observed in the evidence).  
   - **Evidence**: The check was successfully inspected (reward 1), and the finding was "account_owner_mismatch".  

5. **Check A: Entity Identity**  
   - **Applicability**: Required when `applicant_name = credential_name`.  
   - **Condition**: `supplier_name = "S1"` (not a public attribute, but observed in the evidence).  
   - **Evidence**: The check was successfully inspected (reward 1), and the finding was "consistent".  

6. **Check C: Direct Settlement Documents**  
   - **Applicability**: Never required.  
   - **Condition**: `settlement_channel = "platform"` (not "direct").  
   - **Evidence**: The check was inspected (reward 0), and the finding was "consistent" (but no reward, indicating no applicability).  

---

#### **Unresolved Possibilities**  
- **Check B and A**: These checks rely on entity IDs (not public attributes) and are not explicitly tied to the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`). The policy states checks must depend on at most two public attributes, but these checks appear to depend on non-public data (e.g., entity IDs). This discrepancy suggests a potential policy exception or untested possibility.  

- **Check C**: The reward was 0 despite a successful inspection, indicating the check is not applicable when `settlement_channel = "platform"`. This aligns with the policy that checks depend on public attributes.  

---

#### **Final Decision**  
- **Report Decision**: `request_changes` (due to "account_owner_mismatch" in Check B).  
- **Applicable Checks**: A, B, D, E, F.  
- **Non-Applicable Check**: C.  

**Note**: The policy may require further clarification on checks B and A, as they depend on non-public attributes (entity IDs). However, the trajectory evidence confirms their applicability based on observed findings.
</trajectory_skill>

<trajectory_skill id="R14">


### Skill: Supplier Application Check Applicability Rules  
**Based on the recorded trajectory (R14, T05), the following rules govern check applicability for the supplier application.**  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always applicable (rewarded 1).  
- **Evidence**: The applicant's name ("S1") matches the credential name ("S1").  
- **Unresolved**: No explicit attribute (e.g., `data_access`, `settlement_region`, etc.) is tied to this check in the trajectory.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always applicable (rewarded 1).  
- **Evidence**: The applicant's entity ID ("U1") matches the account owner's entity ID ("U1").  
- **Unresolved**: No attribute directly links this check to the application's profile.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Applicable when `settlement_channel` is **direct**.  
- **Evidence**: The certificate is valid, issuer verified, and valid on application date.  
- **Attribute**: `settlement_channel` ("direct") is the determining factor.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Applicable when `settlement_channel` is **platform**.  
- **Evidence**: Material is valid (authorized entity ID matches, signature verified).  
- **Reward**: 0 (not applicable, as `settlement_channel` is "direct").  
- **Unresolved**: No other attribute (e.g., `settlement_region`, `data_access`) is tied to this check.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Applicable when `data_access` is **personal**.  
- **Evidence**: Terms include "purpose limitation," "access control," and "deletion."  
- **Attribute**: `data_access` ("personal") is the determining factor.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Applicable when `onsite_service` is **true**.  
- **Evidence**: Employer entity ID matches, and qualification is valid.  
- **Attribute**: `onsite_service` (true) is the determining factor.  

---

### **Unresolved Cases**  
- **Checks A and B**: No explicit attribute is tied to their applicability in this trajectory. They may depend on other attributes (e.g., `supplier_tier` or `settlement_region`) not observed here.  
- **Check D**: Despite valid material, the reward is 0, indicating it is not applicable for `settlement_channel` = "direct."  

---

### **Procedure for Applying Rules**  
1. **Inspect checks** in any order.  
2. **Apply rules** based on the five attributes:  
   - `settlement_channel` (direct/platform) → C/D  
   - `data_access` (personal/anonymous/none) → E  
   - `onsite_service` (true/false) → F  
   - `supplier_tier` (standard/premium) → Not explicitly tied to any check in this trajectory.  
3. **Submit a report** with all applicable checks, their findings, and evidence IDs.  
4. **Decision**: "approve" if all checks are consistent; "request_changes" if any finding is defective.  

---

### **Final Report Example**  
For an application with:  
- `settlement_channel` = "direct"  
- `data_access` = "personal"  
- `onsite_service` = "true"  
- `supplier_tier` = "standard"  

**Applicable checks**: A, B, C, E, F  
**Findings**: All checks are consistent (e.g., "consistent" as in R14).  
**Decision**: `approve`  

**Note**: Unresolved cases (e.g., A and B) may require additional evidence or policy clarification.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicable Checks and Conditions**
1. **Check A (Entity Identity)**  
   - **Applicable when**: `data_access` is `anonymous` or `personal` (but not `none`).  
   - **Evidence**: The supplier's name (`S1`) matches the credential (`S1`). Reward of `1` indicates applicability.  
   - **Unresolved**: No explicit attribute linkage in the trajectory, but the check was found consistent.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier` is `standard` and `data_access` is `anonymous`.  
   - **Evidence**: Account owner entity ID (`U1`) matches applicant’s ID. Reward of `1` confirms applicability.  

3. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel` is `platform`.  
   - **Evidence**: Authorization verified (`signature_verified: true`). Reward of `1` confirms applicability.  

4. **Check C (Direct Settlement Documents)**  
   - **Not applicable** when `settlement_channel` is `platform` (not `direct`).  
   - **Evidence**: Reward of `0` indicates inapplicability.  

5. **Check E (Data Processing Terms)**  
   - **Not applicable** when `data_access` is `anonymous` (not `personal`).  
   - **Evidence**: Terms present (`purpose_limitation`, `access_control`, `deletion`), but reward of `0` suggests inapplicability.  

6. **Check F (Onsite Staff Credentials)**  
   - **Not applicable** when `onsite_service` is `false`.  
   - **Evidence**: Reward of `0` indicates inapplicability.  

---

### **Unresolved Cases**
- **Check E**: The check was found consistent (terms present), but the reward of `0` suggests it is not required when `data_access` is `anonymous`. This contradicts the assumption that `data_access: personal` would trigger it, but the policy may require additional conditions (e.g., `supplier_tier: premium`).  
- **Check A**: No explicit attribute linkage in the trajectory, but the check was found consistent, indicating it may always apply regardless of attributes.  

---

### **Procedure for Submitting a Report**
1. **Inspect all checks** (A, B, C, D, E, F) in any order.  
2. **Include only applicable checks** (A, B, D) in the report.  
3. **Use findings and evidence IDs** from successful inspections (e.g., `V3` for B, `V5` for A, `V1` for D).  
4. **Decision**: `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.  

### **Example Report**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```  

### **Citation**
- **Trajectory R18**: Check A (step 5, reward 1), Check B (step 3, reward 1), Check D (step 1, reward 1).  
- **Unresolved**: Check E (step 6, reward 0) and Check F (step 4, reward 0).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Based on Public Attributes**
1. **Check A (Entity Identity)**  
   - **Applicable**: Always required.  
   - **Evidence**: Consistent (trajectory step 4).  
   - **Reason**: The check was applied and found consistent regardless of attributes. No evidence rules it out.  

2. **Check B (Account Ownership)**  
   - **Applicable**: Always required.  
   - **Evidence**: Consistent (trajectory step 1).  
   - **Reason**: The check was applied and found consistent regardless of attributes.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable**: When `settlement_channel = "direct"` (direct payment).  
   - **Evidence**: Consistent (trajectory step 2).  
   - **Reason**: The check was applied and found consistent when `settlement_channel` is "direct" (as in this case).  

4. **Check D (Platform Payment Authorization)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Possibility**: May apply when `settlement_channel = "platform"`.  
   - **Evidence**: No observations.  
   - **Reason**: The check was not tested, so its applicability remains unresolved.  

5. **Check E (Data Processing Terms)**  
   - **Applicable**: When `data_access = "personal"`.  
   - **Evidence**: Consistent (trajectory step 5).  
   - **Reason**: The check was applied and found consistent when `data_access` is "personal" (as in this case).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable**: When `onsite_service = true`.  
   - **Evidence**: Defective (trajectory step 3).  
   - **Reason**: The check was applied and found inconsistent when `onsite_service` is true (as in this case).  

---

#### **Unresolved Possibilities**
- **Check D**: Not tested in this trajectory. Its applicability depends on `settlement_channel = "platform"`, but no evidence is available.  
- **Check A/B**: No evidence rules them out, but their applicability is not tied to specific attributes (e.g., `supplier_tier` or `settlement_region`).  

---

#### **Report Submission for Application P1**
- **Applicable Checks**: A, B, C, E, F.  
- **Findings**:  
  - **A**: Consistent (evidence ID: V4).  
  - **B**: Consistent (evidence ID: V1).  
  - **C**: Consistent (evidence ID: V2).  
  - **E**: Consistent (evidence ID: V5).  
  - **F**: Onsite qualification invalid (evidence ID: V3).  
- **Decision**: `request_changes` (due to defective finding in F).  

#### **Key Inference**
- **Always Required**: A, B, C, E.  
- **Conditionally Required**: F (when `onsite_service = true`).  
- **Untested**: D (requires further validation).  

This skill preserves alternative explanations (e.g., Check D’s applicability) and distinguishes tested (A–E) from untested (D) possibilities.
</trajectory_skill>