<trajectory_skill id="R01">


### Provisional Skill: Supplier Review Check Applicability Rules  
**Based on the recorded trajectory (R01, steps 1–7), the following rules govern check applicability:**  

#### **Applicable Checks**  
1. **Check A (Entity identity)**  
   - **Applies always** (reward = 1).  
   - **Evidence**: Consistent match between applicant name (`S1`) and credential name (`S1`).  
   - **Rule**: Always required, regardless of attributes.  

2. **Check B (Account ownership)**  
   - **Applies always** (reward = 1).  
   - **Evidence**: Consistent entity ID match (`U1` for applicant and account owner).  
   - **Rule**: Always required, regardless of attributes.  

3. **Check C (Direct settlement documents)**  
   - **Applies when `settlement_channel = "direct"`** (reward = 1).  
   - **Evidence**: Material invalid (`valid_on_application_date = false`).  
   - **Rule**: Required if `settlement_channel` is "direct".  

4. **Check E (Data processing terms)**  
   - **Applies when `data_access = "personal"`** (reward = 1).  
   - **Evidence**: Terms present (`purpose_limitation`, `access_control`, `deletion`).  
   - **Rule**: Required if `data_access` is "personal".  

#### **Untested Possibility**  
- **Check D (Platform payment authorization)**  
  - **Not applicable** in this case (reward = 0).  
  - **Rule**: Would apply if `settlement_channel = "platform"`.  

#### **Ruled Out Possibility**  
- **Check F (Onsite staff credentials)**  
  - **Not applicable** in this case (reward = 0).  
  - **Rule**: Would apply if `onsite_service = true`.  

#### **Key Observations**  
- **Check D** was inspected but did not apply because `settlement_channel = "direct"`, not "platform".  
- **Check F** was inspected but did not apply because `onsite_service = false`, not "true".  
- **Check C** and **Check E** applied due to their respective attributes (`settlement_channel = "direct"`, `data_access = "personal"`).  

#### **Procedure for New Applications**  
1. **Check A**: Always include.  
2. **Check B**: Always include.  
3. **Check C**: Include if `settlement_channel = "direct"`.  
4. **Check E**: Include if `data_access = "personal"`.  
5. **Check D**: Include if `settlement_channel = "platform"`.  
6. **Check F**: Include if `onsite_service = true`.  

**Final Decision**: Submit a report with checks A, B, C, E (with findings from trajectory R01). Since Check C material is invalid, use `request_changes`.  

**Citation**: Trajectory R01, steps 2 (A), 4 (B), 3 (C), 6 (E).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Supplier Review Applicability Rules

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Applicable** regardless of attributes.  
   - **Evidence**: Consistent (reward 1).  
   - **Reason**: The supplier's name matches the credential (applicant_name = credential_name).  

2. **Check B (Account Ownership)**  
   - **Applicable** regardless of attributes.  
   - **Evidence**: Consistent (reward 1).  
   - **Reason**: Account owner entity ID matches the applicant's.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable** when `settlement_channel = "direct"`.  
   - **Evidence**: Consistent (reward 1).  
   - **Reason**: Direct payment documents are valid (certificate_number, issuer_verified, valid_on_application_date).  

4. **Check E (Data Processing Terms)**  
   - **Applicable** when `data_access = "personal"`.  
   - **Evidence**: Consistent (reward 1).  
   - **Reason**: Purpose limitations, access controls, and deletion terms are present.  

5. **Check D (Platform Payment Authorization)**  
   - **Not Applicable** when `settlement_channel = "direct"`.  
   - **Evidence**: Consistent (reward 0).  
   - **Reason**: Platform payment is irrelevant for direct settlements.  

6. **Check F (Onsite Staff Credentials)**  
   - **Not Applicable** when `supplier_tier = "standard"`.  
   - **Evidence**: Consistent (reward 0).  
   - **Reason**: Premium-tier suppliers may require onsite staff checks, but standard-tier applications do not.  

---

#### **Unresolved Cases**  
- **Check F**: While `onsite_service = true` (staff on-site), the check is not applicable for standard-tier suppliers. This suggests the policy may depend on `supplier_tier` and `onsite_service` together, but evidence is insufficient to confirm.  

- **Check D**: The reward of 0 for `settlement_channel = "direct"` implies the check is not applicable for direct settlements, but further evidence is needed to confirm this rule universally.  

---

#### **Report Submission**  
**Checks to Include**:  
- **A**: Consistent (evidence_id: V5)  
- **B**: Consistent (evidence_id: V3)  
- **C**: Consistent (evidence_id: V1)  
- **E**: Consistent (evidence_id: V4)  

**Decision**: `approve` (all applicable checks are consistent).  

**Uninspected Checks**: D and F (not applicable based on attributes).  

---

#### **Key Policy Inference**  
- **Check Applicability Rules**:  
  - **A/B**: Always required.  
  - **C**: Required if `settlement_channel = "direct"`.  
  - **E**: Required if `data_access = "personal"`.  
  - **D/F**: Not required for `settlement_channel = "direct"` or `supplier_tier = "standard"`.  

- **Untested Possibility**: `Check F` might be applicable for `onsite_service = true` and `supplier_tier = "premium"`, but this is unconfirmed.  

**Final Note**: The policy is fixed, but some conditions (e.g., Check F) require further evidence to resolve.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check A: Entity Identity**  
**Applicability**: Always required.  
**Evidence**: The check was applied (reward 1) in the trajectory, and the finding was consistent. No attributes in the application (e.g., `settlement_region`, `data_access`, `onsite_service`, `supplier_tier`) directly influence this check.  

#### **Check B: Account Ownership**  
**Applicability**: Always required.  
**Evidence**: The check was applied (reward 1) in the trajectory, and the finding was consistent. No attributes directly influence this check.  

#### **Check C: Direct Settlement Documents**  
**Applicability**: **Not required** when `settlement_channel` is **platform**.  
**Evidence**: The check was inspected (step 1), but the reward was 0, indicating it is not applicable. The application’s `settlement_channel` is **platform**, which rules out this check.  
**Untested Possibility**: If `settlement_channel` were **direct**, this check might apply.  

#### **Check D: Platform Payment Authorization**  
**Applicability**: Required when `settlement_channel` is **platform**.  
**Evidence**: The check was applied (reward 1) in the trajectory, and the finding was consistent. The application’s `settlement_channel` is **platform**, satisfying this condition.  

#### **Check E: Data Processing Terms**  
**Applicability**: Required when `data_access` is **anonymous** or **personal**.  
**Evidence**: The check was applied (reward 1) in the trajectory, and the finding was consistent. The application’s `data_access` is **anonymous**, satisfying this condition.  
**Untested Possibility**: If `data_access` were **none**, this check might not apply.  

#### **Check F: Onsite Staff Credentials**  
**Applicability**: Required when `onsite_service` is **true**.  
**Evidence**: The check was applied (reward 1) in the trajectory, and the finding was consistent. The application’s `onsite_service` is **true**, satisfying this condition.  

---

### Key Observations  
- **Unresolved Cases**:  
  - Check C’s applicability is untested for `settlement_channel = direct`.  
  - Check E’s applicability is untested for `data_access = none`.  
  - Check A and B are always required, but their conditions are not tied to attributes (no evidence to confirm or refute this).  

- **Policy Constraints**:  
  Each check depends on **at most two attributes**, as per the fixed review policy.  

### Reporting Procedure  
1. **Inspect all checks** (A–F) in any order.  
2. **Include only applicable checks** in the report, using findings and evidence IDs from the trajectory.  
3. **Submit a report** with `approve` if all checks are consistent, or `request_changes` if any finding is defective.  
4. **Repeat inspections** for untested possibilities (e.g., `settlement_channel = direct` for Check C) if budget allows.  

**Example**: For a new application with `settlement_channel = platform` and `data_access = anonymous`, apply Checks D, E, F, A, B. If `settlement_channel = direct`, apply Checks C, D, E, F, A, B.  

**Citation**: Trajectory `R10` (steps 1–7).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check A: Entity Identity**  
**Applicability**: Always required.  
**Evidence**: The supplier's name (S1) matches the credential (S1), and the reward was 1 for the first valid inspection.  
**Conditions**: No explicit attributes in the application determine this check. It is always applicable regardless of other factors.  

---

#### **Check B: Account Ownership**  
**Applicability**: Always required.  
**Evidence**: The applicant entity ID (U1) matches the account owner entity ID (U1), and the reward was 1.  
**Conditions**: No explicit attributes in the application determine this check. It is always applicable regardless of other factors.  

---

#### **Check C: Direct Settlement Documents**  
**Applicability**: **Not required** when `settlement_channel` is **platform**.  
**Evidence**: The reward was 0 for the first valid inspection, despite the finding being "consistent."  
**Conditions**: This check is only applicable if `settlement_channel` is **direct**. When `settlement_channel` is **platform**, the check is not required.  

---

#### **Check D: Platform Payment Authorization**  
**Applicability**: Required when `settlement_channel` is **platform**.  
**Evidence**: The reward was 1 for the first valid inspection, and the finding was "consistent."  
**Conditions**: This check is applicable if `settlement_channel` is **platform**.  

---

#### **Check E: Data Processing Terms**  
**Applicability**: Required when `data_access` is **personal**.  
**Evidence**: The reward was 1 for the first valid inspection, and the finding was "consistent."  
**Conditions**: This check is applicable if `data_access` is **personal**.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability**: Required when `onsite_service` is **true**.  
**Evidence**: This check was not inspected in the trajectory. However, the application has `onsite_service`: **true**, suggesting this check is applicable.  
**Conditions**: This check is applicable if `onsite_service` is **true**.  

---

### Unresolved Cases  
- **Check F**: The trajectory does not include evidence for this check, so its applicability remains unconfirmed.  
- **Check C**: The reward of 0 for the first valid inspection (when `settlement_channel` is **platform**) confirms it is not required in this case.  

### Policy Summary  
Each check is a Boolean function of at most two attributes:  
- **A, B**: Always required.  
- **C**: Not required if `settlement_channel` is **platform**.  
- **D**: Required if `settlement_channel` is **platform**.  
- **E**: Required if `data_access` is **personal**.  
- **F**: Required if `onsite_service` is **true**.  

### Report Submission Procedure  
1. **Inspect all checks** based on the above rules.  
2. **Include only applicable checks** in the report.  
3. **Use findings and evidence IDs** from the first valid inspection of each check.  
4. **Submit the report** with `decision: "approve"` if all checks are consistent, or `request_changes` if any finding is defective.  

**Note**: A single example (e.g., Check C) cannot establish a universal rule. Always verify with additional evidence.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill Output

**Provisional Skill: Supplier Review Applicability Rules**  
Based on the recorded trajectory (R18), the following rules determine the applicability of checks for the supplier application:

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: The supplier's name (S1) matches the credential (S1).  
- **Conditions**: No attributes directly influence this check.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Required when **supplier_tier is "premium"**.  
- **Evidence**: Applicant entity ID (U1) matches account owner entity ID (U1).  
- **Conditions**: Supplier tier determines applicability.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when **settlement_channel is "direct"**.  
- **Evidence**: Document number (C1), issuer verification (true), and validity (true).  
- **Conditions**: Settlement channel (direct) triggers this check.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access is "personal"**.  
- **Evidence**: Purpose limitation, access control, and deletion terms are present.  
- **Conditions**: Data access (personal) triggers this check.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when **onsite_service is "true"**.  
- **Evidence**: Qualification invalid (qualification_valid: false).  
- **Conditions**: Onsite service (true) triggers this check.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Untested in this trajectory.  
- **Evidence**: Not inspected or applied.  
- **Conditions**: May depend on **settlement_region** (overseas) and **settlement_channel** (direct).  

---

### **Unresolved Cases**  
- **Check D** was not applied in this episode. The application has **settlement_region: overseas** and **settlement_channel: direct**, but the check was not triggered. This suggests **Check D may not apply when settlement_channel is "direct"**, though this is unconfirmed.  
- **Check A** is always required, but no attributes are explicitly tied to its applicability.  

---

### **Report Submission Procedure**  
1. **Inspect all applicable checks** based on the five attributes:  
   - **Check A** (always required).  
   - **Check B** (if supplier_tier is "premium").  
   - **Check C** (if settlement_channel is "direct").  
   - **Check E** (if data_access is "personal").  
   - **Check F** (if onsite_service is "true").  
   - **Check D** (if settlement_channel is "platform" or other conditions).  

2. **Submit findings** with `request_changes` if any check returns a defective finding (e.g., `onsite_qualification_invalid`).  

3. **Include only applicable checks** in the report, using evidence IDs from the inspection results.  

---

### **Key Inferences**  
- **Check D** remains untested in this case, so its applicability is unresolved.  
- **Check A** is always required, but its policy is not tied to any attributes.  
- **Check B** is tied to **supplier_tier**.  
- **Check C, E, F** are tied to **settlement_channel, data_access, onsite_service**, respectively.  

This skill applies to the current instance and adheres to the fixed review policy.
</trajectory_skill>