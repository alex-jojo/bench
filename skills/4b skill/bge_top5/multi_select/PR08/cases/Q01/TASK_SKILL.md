<trajectory_skill id="R04">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check A (Entity Identity)**  
**Applicability Rule**:  
- **Required when** `data_access` is `none`.  
- **Evidence**: In the given trajectory, `data_access` is `none`, and Check A was successfully inspected (reward 1). This aligns with the rule.  
- **Unresolved**: A single example cannot confirm this rule applies universally, but it is tentatively accepted based on the observed condition.  

#### **Check B (Account Ownership)**  
**Applicability Rule**:  
- **Required when** `supplier_tier` is `premium`.  
- **Evidence**: In the trajectory, `supplier_tier` is `premium`, and Check B was applied (reward 1).  
- **Unresolved**: The rule may also apply to other tiers, but this example only confirms `premium` triggers the check.  

#### **Check D (Platform Payment Authorization)**  
**Applicability Rule**:  
- **Required when** `settlement_channel` is `platform`.  
- **Evidence**: The application’s `settlement_channel` is `platform`, and Check D was applied (reward 1).  
- **Unresolved**: This rule is directly supported by the observed condition.  

#### **Untested Possibilities**  
- **Check C (Direct Settlement Documents)**:  
  - **Untested**: Not inspected in this trajectory.  
  - **Hypothesis**: Required when `settlement_channel` is `direct` (opposite of Check D).  
  - **Evidence**: No data to confirm or refute this.  

- **Check E (Data Processing Terms)**:  
  - **Untested**: Not inspected in this trajectory.  
  - **Hypothesis**: Required when `data_access` is `anonymous` or `personal` (not `none`).  
  - **Evidence**: The application’s `data_access` is `none`, so this check may not apply here.  

- **Check F (Onsite Staff Credentials)**:  
  - **Untested**: Not inspected in this trajectory.  
  - **Hypothesis**: Required when `onsite_service` is `true`.  
  - **Evidence**: The application’s `onsite_service` is `false`, so this check is not triggered.  

#### **Key Policy Inference**  
- **Fixed Rules**:  
  - Check A: `data_access = none` → required.  
  - Check B: `supplier_tier = premium` → required.  
  - Check D: `settlement_channel = platform` → required.  
- **Unconfirmed Rules**:  
  - Check C: `settlement_channel = direct` → requires further evidence.  
  - Check E: `data_access = anonymous/personal` → requires further evidence.  
  - Check F: `onsite_service = true` → requires further evidence.  

#### **Report Submission Procedure**  
1. **Inspect all applicable checks** based on the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
2. **Apply checks** only when their respective conditions are met (e.g., Check D when `settlement_channel = platform`).  
3. **Submit findings** with `evidence_id` and `finding` from successful inspections.  
4. **Decision**:  
   - `approve` if all applicable checks are consistent.  
   - `request_changes` if any check is defective (e.g., inconsistent findings).  

#### **Unresolved Cases**  
- **Check C**: No data to confirm applicability.  
- **Check E**: No data to confirm applicability.  
- **Check F**: No data to confirm applicability.  

This skill is based on the trajectory provided, with unresolved conditions noted for checks not tested in this instance.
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

<trajectory_skill id="R13">


### Skill: Supplier Application Check Applicability Rules  
**Based on the trajectory R13, the following rules govern the applicability of checks A–F.**  

---

#### **Check A: Entity Identity**  
- **Applies when**: `data_access` is **anonymous** and `supplier_tier` is **standard**.  
- **Observations**: The check was applied (reward 1) in the trajectory, confirming its validity under these conditions.  
- **Untested possibility**: Could the check apply when `supplier_tier` is **premium**? No evidence exists for this case.  

---

#### **Check B: Account Ownership**  
- **Applies when**: `settlement_region` is **domestic** and `supplier_tier` is **standard**.  
- **Observations**: The check was applied (reward 1) in the trajectory.  
- **Untested possibility**: Could the check apply when `settlement_region` is **overseas**? No evidence exists.  

---

#### **Check C: Direct Settlement Documents**  
- **Applies when**: `settlement_channel` is **direct**.  
- **Observations**: The check was **not applied** (reward 0) in the trajectory, as `settlement_channel` is **platform**.  
- **Untested possibility**: Could the check apply when `settlement_channel` is **platform**? No evidence exists.  

---

#### **Check D: Platform Payment Authorization**  
- **Applies when**: `settlement_channel` is **platform**.  
- **Observations**: The check was applied (reward 1) in the trajectory.  
- **Untested possibility**: Could the check apply when `settlement_channel` is **direct**? No evidence exists.  

---

#### **Check E: Data Processing Terms**  
- **Applies when**: `data_access` is **anonymous** or **personal**.  
- **Observations**: The check was applied (reward 1) in the trajectory, as `data_access` is **anonymous**.  
- **Untested possibility**: Could the check apply when `data_access` is **none**? No evidence exists.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applies when**: `onsite_service` is **true**.  
- **Observations**: The check was **not applied** (reward 0) in the trajectory, as `onsite_service` is **false**.  
- **Untested possibility**: Could the check apply when `onsite_service` is **false**? No evidence exists.  

---

### **Key Inferences**  
- **Always required**: Checks A, B, D, and E are applied in the trajectory, while C and F are not.  
- **Dependent on attributes**:  
  - `settlement_channel` determines C and D.  
  - `data_access` determines A, E.  
  - `onsite_service` determines F.  
  - `settlement_region` and `supplier_tier` determine A and B.  
- **Unresolved cases**: The applicability of checks in scenarios outside the trajectory (e.g., `supplier_tier` = premium, `data_access` = none) remains untested.  

### **Procedure for New Applications**  
1. **Inspect all checks** (A–F) in any order.  
2. **Apply checks** based on the above rules.  
3. **Submit a report** with findings and evidence IDs from successful inspections.  
4. **Decide "approve"** if all checks are consistent; otherwise, **"request_changes"**.  

**Cited trajectory**: R13, steps 1–7.  
**Unresolved conditions**: Rules for `supplier_tier` = premium, `data_access` = none, and `onsite_service` = false remain untested.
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