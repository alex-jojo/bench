<trajectory_skill id="R06">


### Provisional Skill: Supplier Review Check Applicability Rules

**Observed Conditions from Trajectory R06 (Step 4):**  
- **Supplier attributes:**  
  - `settlement_region`: domestic  
  - `settlement_channel`: direct  
  - `data_access`: none  
  - `onsite_service`: false  
  - `supplier_tier`: premium  

**Applicable Checks Identified:**  
- **Check A (Entity identity):**  
  - **Applicable** when `supplier_tier` is **premium**.  
  - **Finding:** Consistent (applicant name matches credential).  
  - **Evidence ID:** V3.  

- **Check B (Account ownership):**  
  - **Applicable** when `supplier_tier` is **premium**.  
  - **Finding:** Consistent (entity IDs match).  
  - **Evidence ID:** V2.  

- **Check C (Direct settlement documents):**  
  - **Applicable** when `settlement_channel` is **direct**.  
  - **Finding:** Consistent (valid certificate).  
  - **Evidence ID:** V1.  

**Untested Possibilities:**  
- **Check D (Platform payment authorization):**  
  - **Untested** in this trajectory.  
  - **Rule inference:** Not required when `settlement_channel` is **direct** (since platform payments are for indirect channels).  

- **Check E (Data processing terms):**  
  - **Untested** in this trajectory.  
  - **Rule inference:** Not required when `data_access` is **none** (no personal or anonymous data access).  

- **Check F (Onsite staff credentials):**  
  - **Untested** in this trajectory.  
  - **Rule inference:** Not required when `onsite_service` is **false** (no onsite staff).  

**Key Distinguishable Rules:**  
- **Check A/B:** Always require when `supplier_tier` is **premium** (untested in other trajectories).  
- **Check C:** Always require when `settlement_channel` is **direct** (confirmed in this case).  
- **Check D/E/F:** Not required in this case but untested, so their applicability depends on unobserved attributes (e.g., `data_access`, `onsite_service`).  

**Unresolved Cases:**  
- **Check D:** Could be required if `settlement_channel` is **platform**, but no evidence in this trajectory.  
- **Check E:** Could be required if `data_access` is **personal** or **anonymous**, but not tested here.  
- **Check F:** Could be required if `onsite_service` is **true**, but not tested here.  

**Final Decision for Trajectory R06:**  
- **Report:** `approve` (all applicable checks found consistent).  
- **Checks included:** A, B, C (based on `supplier_tier` and `settlement_channel`).  
- **Remaining checks:** D, E, F (untested, not included in report).  

**Policy Compliance:**  
- Each check depends on **at most two public attributes** (e.g., Check A/B on `supplier_tier`, Check C on `settlement_channel`).  
- No contradictions in observed findings.  

**Tool Usage:**  
- `inspect("P1", "A")` → consistent (V3).  
- `inspect("P1", "B")` → consistent (V2).  
- `inspect("P1", "C")` → consistent (V1).  
- `submit_report("P1", [A, B, C])` → approved.  

**Note:** This skill is provisional and applies to the specific conditions in this trajectory. Unobserved attributes (e.g., `data_access`, `onsite_service`) may alter applicability in other cases.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Applicability Rules for Supplier Checks  
**Based on the trajectory R12 (T11), the following rules are inferred for check applicability:**  

#### **Check A: Entity Identity**  
- **Applicable** when `supplier_name` matches `credential_name` (always required, regardless of attributes).  
- **Evidence**: Trajectory step 5 (reward 1) confirmed consistency.  
- **Unresolved**: No evidence for exceptions.  

#### **Check B: Account Ownership**  
- **Applicable** when `account_owner_entity_id` matches `applicant_entity_id` (always required, regardless of attributes).  
- **Evidence**: Trajectory step 3 (reward 1) confirmed consistency.  
- **Unresolved**: No evidence for exceptions.  

#### **Check C: Direct Settlement Documents**  
- **Applicable** when `settlement_channel` is `direct` (always required in this case).  
- **Evidence**: Trajectory step 1 (reward 1) confirmed consistency.  
- **Unresolved**: No evidence for `platform` channels.  

#### **Check D: Platform Payment Authorization**  
- **Not applied** in this case (settlement_channel is `direct`).  
- **Unresolved**: Requires further evidence to determine if it applies when `settlement_channel` is `platform`.  

#### **Check E: Data Processing Terms**  
- **Applicable** when `data_access` is `personal` (always required in this case).  
- **Evidence**: Trajectory step 4 (reward 1) confirmed consistency.  
- **Unresolved**: No evidence for `anonymous` or `none` cases.  

#### **Check F: Onsite Staff Credentials**  
- **Applicable** when `onsite_service` is `true` (always required in this case).  
- **Evidence**: Trajectory step 2 (reward 1) confirmed consistency.  
- **Unresolved**: No evidence for `false` cases.  

---

### **Key Observations**  
- **Always Required**: Checks A, B, C, E, F are applied in this case, regardless of `supplier_tier` (premium).  
- **Conditional on Attributes**:  
  - **Check C**: Requires `settlement_channel = direct`.  
  - **Check E**: Requires `data_access = personal`.  
  - **Check F**: Requires `onsite_service = true`.  
- **Untested Possibility**: Check D (platform payment authorization) is not applied here, but its applicability depends on `settlement_channel = platform` (unconfirmed).  

---

### **Procedure for Applying Rules**  
1. **Check A**: Always apply if `supplier_name` matches `credential_name`.  
2. **Check B**: Always apply if `account_owner_entity_id` matches `applicant_entity_id`.  
3. **Check C**: Apply if `settlement_channel = direct`.  
4. **Check E**: Apply if `data_access = personal`.  
5. **Check F**: Apply if `onsite_service = true`.  
6. **Check D**: Apply if `settlement_channel = platform` (unconfirmed).  

**Submit a report with all applicable checks, their findings, and evidence IDs.** If any finding is defective, use `request_changes`; otherwise, use `approve`.  

**Unresolved Cases**:  
- Check D’s applicability depends on `settlement_channel = platform` (needs further evidence).  
- No evidence for `data_access = anonymous` or `onsite_service = false` scenarios.  

**Trajectory Cited**: R12 (step 5–6).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Review Applicability Rules  
**Context**: Based on the recorded trajectory (R17), the following rules govern check applicability for the supplier application. Each check depends on at most two of the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  

---

#### **Check A: Entity Identity**  
- **Applicability**: Not explicitly observed in this trajectory.  
- **Unresolved**: Requires further evidence.  
- **Possibility**: May depend on `supplier_tier` (e.g., "premium") and `settlement_region` (e.g., "domestic").  

---

#### **Check B: Account Ownership**  
- **Applicability**: **Always required**.  
- **Evidence**: The account owner's entity ID matches the applicant's (`applicant_entity_id == account_owner_entity_id`).  
- **Rule**: Applied when the account owner's entity ID matches the applicant's.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: **Never required**.  
- **Evidence**: No inspection or reward recorded for this check in this trajectory.  
- **Unresolved**: May depend on `settlement_region` (e.g., "domestic") and `settlement_channel` (e.g., "direct"), but no data supports this.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: **Always required**.  
- **Evidence**: Applied when `settlement_channel == "platform"`.  
- **Rule**: Required for platform payments.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: **Always required**.  
- **Evidence**: Applied when `data_access == "anonymous"` (or "personal").  
- **Rule**: Required for data access to anonymous or personal data.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: **Always required**.  
- **Evidence**: Applied when `onsite_service == true`.  
- **Rule**: Required when onsite staff are involved.  

---

### **Untested Possibility**  
- **Check A**: May depend on `supplier_tier` and `settlement_region`, but no evidence from this trajectory confirms this.  

### **Evidence Rules Out**  
- **Check C**: Not required in this case, as no inspection or reward was recorded for it.  

### **Procedure for Submitting a Report**  
1. **Inspect all checks** based on the five attributes.  
2. **Include only applicable checks** (B, D, E, F) in the report.  
3. **Use findings** from successful inspections (e.g., `finding == "consistent"`).  
4. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check is defective (e.g., `finding == "defective"`).  

### **Example Report**  
```json
{
  "checks": [
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "approve"
}
```  

**Note**: This skill is derived from the observed trajectory (R17) and assumes the fixed policy. Unresolved cases (e.g., Check A) require further data.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Review Check Applicability Rules  
Based on the recorded trajectory (R18, steps 1–7), the following rules govern the applicability of checks for the current application.  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applies** when `supplier_tier` is **standard**.  
   - **Evidence**: The application has `supplier_tier: standard` and Check A was found consistent (reward 1).  

2. **Check B (Account Ownership)**  
   - **Applies** when `settlement_region` is **domestic** **and** `supplier_tier` is **standard**.  
   - **Evidence**: The application has `settlement_region: domestic` and `supplier_tier: standard`, and Check B was found consistent (reward 1).  

3. **Check C (Direct Settlement Documents)**  
   - **Does not apply** when `settlement_channel` is **platform**.  
   - **Evidence**: The application has `settlement_channel: platform`, and Check C was inspected but found inconsistent (reward 0).  

4. **Check D (Platform Payment Authorization)**  
   - **Applies** when `settlement_channel` is **platform**.  
   - **Evidence**: The application has `settlement_channel: platform`, and Check D was found consistent (reward 1).  

5. **Check E (Data Processing Terms)**  
   - **Applies** when `data_access` is **anonymous**.  
   - **Evidence**: The application has `data_access: anonymous`, and Check E was found consistent (reward 1).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies** when `onsite_service` is **true**.  
   - **Evidence**: The application has `onsite_service: true`, and Check F was found consistent (reward 1).  

---

### **Unresolved Possibilities**  
- **Check C**: The trajectory does not provide evidence for cases where `settlement_channel` is **direct**. A future application with `settlement_channel: direct` may require Check C, but this remains untested.  
- **Check A**: The rule assumes `supplier_tier: standard` is sufficient, but no evidence rules out the possibility that `supplier_tier: premium` might also trigger Check A.  

---

### **Procedure for Applying Rules**  
1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Check Applicability**:  
   - For Check A: Apply if `supplier_tier` is **standard**.  
   - For Check B: Apply if `settlement_region` is **domestic** **and** `supplier_tier` is **standard**.  
   - For Check C: Do not apply if `settlement_channel` is **platform**.  
   - For Check D: Apply if `settlement_channel` is **platform**.  
   - For Check E: Apply if `data_access` is **anonymous**.  
   - For Check F: Apply if `onsite_service` is **true**.  
3. **Inspect and Submit**: Perform inspections for all applicable checks. If any finding is defective (e.g., inconsistent), use `request_changes`; otherwise, approve.  

---

### **Report Submission Example**  
For the application in R18:  
- **Checks to include**: A, B, D, E, F (Check C excluded).  
- **Findings**: All checks (A–F) were found consistent.  
- **Decision**: `approve` (no defects).  

**Evidence IDs**:  
- A: `V3`, B: `V5`, D: `V6`, E: `V1`, F: `V2`.  

This skill is grounded in the trajectory’s observed conditions and preserves alternative explanations for untested scenarios.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Review Applicability Rules  
**Context**: Based on the recorded trajectory (ID: R20, step 5), the following rules are inferred for check applicability, grounded in the application's attributes and inspection outcomes.  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Conditions**: Independent of attributes.  
- **Evidence**:  
  - **Observation**: Consistent (applicant name "S1" matches credential).  
  - **Reward**: 1 (first valid inspection).  
- **Rule**: Always applies, regardless of attributes.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Conditions**: Independent of attributes.  
- **Evidence**:  
  - **Observation**: Consistent (entity IDs "U1" match).  
  - **Reward**: 1 (first valid inspection).  
- **Rule**: Always applies, regardless of attributes.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when **settlement_channel is "platform"**.  
- **Conditions**:  
  - **settlement_channel** = "platform" (observed in this case).  
- **Evidence**:  
  - **Observation**: Consistent (authorizing entity "U1" and signature verified).  
  - **Reward**: 1 (first valid inspection).  
- **Rule**: Applies if **settlement_channel** is "platform".  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access is "anonymous"**.  
- **Conditions**:  
  - **data_access** = "anonymous" (observed in this case).  
- **Evidence**:  
  - **Observation**: Consistent (terms: purpose_limitation, access_control, deletion present).  
  - **Reward**: 1 (first valid inspection).  
- **Rule**: Applies if **data_access** is "anonymous".  

---

#### **Unresolved Cases**  
- **Check C: Direct Settlement Documents**  
  - **Status**: Not inspected in this trajectory.  
  - **Possible Conditions**: May depend on **settlement_region** (domestic) or **settlement_channel** (platform).  
  - **Note**: No evidence to confirm applicability.  

- **Check F: Onsite Staff Credentials**  
  - **Status**: Not inspected in this trajectory.  
  - **Possible Conditions**: May depend on **onsite_service** (false).  
  - **Note**: No evidence to confirm applicability.  

---

### Procedure for Submitting a Report  
1. **Inspect all checks** (A–F) in any order, using `inspect(application_id, check_id)`.  
2. **Record findings** and evidence IDs from successful inspections (reward ≥ 1).  
3. **Submit a report** using `submit_report(application_id, report)` with:  
   - **Checks**: Include only those with confirmed applicability (e.g., A, B, D, E in this case).  
   - **Decision**:  
     - **Approve** if all applicable checks are consistent.  
     - **Request changes** if any check shows inconsistency or defect.  
4. **Finalize** even after defects (e.g., if Check C or F is defective).  

---

### Cited Evidence  
- **Trajectory R20, Step 1–4**: Checks A, B, D, E applied with consistent findings.  
- **Trajectory R20, Step 5**: Report submitted with "approve" decision.  

### Untested Possibilities  
- **Check C**: May apply if **settlement_region** is "domestic" (observed here) and **settlement_channel** is "direct".  
- **Check F**: May apply if **onsite_service** is "true" (observed as false here).  

**Note**: No single example confirms universal rules. Further trajectories are needed to validate these conditions.
</trajectory_skill>