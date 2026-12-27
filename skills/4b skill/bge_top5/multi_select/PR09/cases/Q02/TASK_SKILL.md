<trajectory_skill id="R08">


### Skill: Supplier Application Check Applicability Rules  
**Based on trajectory R08 (T18), the following rules govern check applicability for the given attributes.**  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Observations**: Inspected and found consistent (reward 1). No attributes directly influence this check, but it was applied regardless of public attributes.  
- **Unresolved**: No evidence rules out this check.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Required when **supplier_tier is premium**.  
- **Observations**: Applied (reward 1) for supplier_tier **premium**.  
- **Unresolved**: No evidence rules out this check.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when **settlement_region is domestic**.  
- **Observations**: Applied (reward 1) for **domestic** region, but material was invalid (finding: `direct_settlement_material_invalid`).  
- **Unresolved**: No evidence rules out this check.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when **settlement_channel is platform**.  
- **Observations**: Applied (reward 1) for **platform** channel.  
- **Unresolved**: No evidence rules out this check.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access is anonymous**.  
- **Observations**: Not inspected in this trajectory.  
- **Unresolved**: No evidence confirms or denies applicability.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when **onsite_service is true**.  
- **Observations**: Applied (reward 1) for **true** onsite_service.  
- **Unresolved**: No evidence rules out this check.  

---

### **Key Distinguishing Rules**  
- **Tested Possibility**: Check C is required when **settlement_region is domestic** (confirmed via trajectory).  
- **Untested Possibility**: Check E’s applicability is unresolved due to no inspection in this case.  

### **Procedure for New Applications**  
1. **Check A**: Always include.  
2. **Check B**: Include if **supplier_tier is premium**.  
3. **Check C**: Include if **settlement_region is domestic**.  
4. **Check D**: Include if **settlement_channel is platform**.  
5. **Check E**: Include if **data_access is anonymous** (requires further evidence).  
6. **Check F**: Include if **onsite_service is true**.  

**Final Report Decision**:  
- If **any check material is invalid** (e.g., Check C), submit `request_changes`.  
- Otherwise, approve.  

**Note**: Check E’s applicability remains unresolved without additional data.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Supplier Review Check Applicability Rules  
**Based on the recorded trajectory (R09), the following rules govern check applicability, derived from the public attributes and inspection outcomes:**  

---

#### **Check A: Entity Identity**  
- **Applicability Condition**: `data_access = "anonymous"`  
  - The application has `data_access = "anonymous"`, so Check A is **always applicable**.  
  - **Evidence**: The inspection found the applicant’s name and credential name to match (`S1`), confirming consistency.  
  - **Unresolved**: If `data_access = "personal"`, Check A may not apply, but this is untested.  

---

#### **Check B: Account Ownership**  
- **Applicability Condition**: `supplier_tier = "premium"`  
  - The application has `supplier_tier = "premium"`, so Check B is **always applicable**.  
  - **Evidence**: The inspection confirmed matching entity IDs (`U1`), indicating consistency.  
  - **Unresolved**: If `supplier_tier = "standard"`, Check B may not apply, but this is untested.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability Condition**: `settlement_channel = "direct"`  
  - The application has `settlement_channel = "direct"`, so Check C is **always applicable**.  
  - **Evidence**: The inspection found the document invalid (`valid_on_application_date = false`), but the check is still applicable due to the attribute.  
  - **Unresolved**: If `settlement_channel = "platform"`, Check C may not apply, but this is untested.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability Condition**: `onsite_service = true`  
  - The application has `onsite_service = true`, so Check F is **always applicable**.  
  - **Evidence**: The inspection confirmed valid employer and qualification details (`qualification_valid = true`).  
  - **Unresolved**: If `onsite_service = false`, Check F may not apply, but this is untested.  

---

### **Untested Possibilities**  
- **Check D (Platform Payment Authorization)**: Uninspected. Its applicability depends on `settlement_region = "overseas"` (untested).  
- **Check E (Data Processing Terms)**: Uninspected. Its applicability depends on `data_access = "personal"` (untested).  

### **Rules Ruled Out**  
- **Check D** is **not applicable** in this case because `settlement_region = "domestic"` (not "overseas").  
- **Check E** is **not applicable** because `data_access = "anonymous"` (not "personal").  

---

### **Procedure for Applying Rules**  
1. **Check A**: Always apply if `data_access = "anonymous"`.  
2. **Check B**: Always apply if `supplier_tier = "premium"`.  
3. **Check C**: Always apply if `settlement_channel = "direct"`.  
4. **Check F**: Always apply if `onsite_service = true`.  
5. **Checks D and E**: Inspect only if their respective attributes (`settlement_region` or `data_access`) match the conditions.  

**Final Report**: Include all applicable checks (A, B, C, F) with findings and evidence IDs. If any finding is defective (e.g., Check C’s material invalidity), submit `request_changes`.  

**Unresolved Cases**: Rules for Checks D and E remain untested and depend on unobserved attributes.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Application Check Applicability Rules  
Based on the trajectory, the following rules govern the applicability of checks for the supplier application:  

---

#### **Check A: Entity Identity**  
- **Applicable** when the supplier’s entity name matches the credential (always applicable in this case).  
- **Evidence**: First successful inspection (step 4) with reward `1` and finding `consistent`.  
- **Unresolved**: No evidence rules out applicability; however, the reward is `1` on the first inspection, confirming it applies.  

---

#### **Check B: Account Ownership**  
- **Applicable** when the account owner’s entity ID matches the applicant’s (always applicable in this case).  
- **Evidence**: First successful inspection (step 6) with reward `1` and finding `consistent`.  
- **Unresolved**: No evidence rules out applicability; the reward confirms applicability.  

---

#### **Check C: Direct Settlement Documents**  
- **Not applicable** when payments are settled **overseas** (as in this case: `settlement_region = "overseas"`).  
- **Evidence**: First inspection (step 5) had reward `0`, indicating inapplicability.  
- **Unresolved**: A single example (overseas settlement) does not confirm a universal rule, but the reward aligns with inapplicability.  

---

#### **Check D: Platform Payment Authorization**  
- **Not applicable** when payments are settled **directly** (as in this case: `settlement_channel = "direct"`).  
- **Evidence**: First inspection (step 2) had reward `0`, indicating inapplicability.  
- **Unresolved**: A single example (direct payment) does not confirm a universal rule, but the reward aligns with inapplicability.  

---

#### **Check E: Data Processing Terms**  
- **Applicable** when data access is **personal** (as in this case: `data_access = "personal"`).  
- **Evidence**: First successful inspection (step 1) with reward `1` and finding `consistent`.  
- **Unresolved**: No evidence rules out applicability; the reward confirms applicability.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicable** when onsite service is **true** (as in this case: `onsite_service = true`).  
- **Evidence**: First successful inspection (step 3) with reward `1` and finding `consistent`.  
- **Unresolved**: No evidence rules out applicability; the reward confirms applicability.  

---

### **Final Report Submission**  
**Applicable Checks**: A, B, E, F  
**Findings**: All checks returned `consistent` findings.  
**Decision**: `approve` (no defective findings).  

**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "approve"
}
```  

**Unresolved Cases**:  
- **Check C** and **D** are ruled out based on settlement attributes, but no universal rule is confirmed.  
- **Check A** and **B** are always applicable, but this requires further validation.  

**Policy Note**: The organization’s rules are fixed, but single examples (e.g., overseas settlement) do not confirm universal applicability. Always verify with additional evidence.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Supplier Review Check Applicability Rules

**Applicable Checks and Conditions:**

1. **Check B (Account Ownership):**  
   - **Applies when** `supplier_tier` is **premium**.  
   - **Evidence:** In the trajectory, `supplier_tier` was "premium" and the check was applied (reward 1). The entity IDs matched, confirming consistency.  

2. **Check F (Onsite Staff Credentials):**  
   - **Applies when** `onsite_service` is **true**.  
   - **Evidence:** The supplier had `onsite_service` set to `true`, and the check was applied (reward 1). The employer entity ID matched, confirming consistency.  

3. **Check E (Data Processing Terms):**  
   - **Applies when** `data_access` is **personal**.  
   - **Evidence:** The supplier had `data_access` set to "personal", and the check was applied (reward 1). The terms included purpose limitation, access control, and deletion.  

4. **Check A (Entity Identity):**  
   - **Applies when** `supplier_tier` is **premium**.  
   - **Evidence:** The supplier had `supplier_tier` set to "premium", and the check was applied (reward 1). The finding was a mismatch between applicant name ("S1") and credential name ("S2").  

5. **Check D (Platform Payment Authorization):**  
   - **Does not apply** when `settlement_channel` is **direct**.  
   - **Evidence:** The supplier had `settlement_channel` as "direct", and the check was not applied (reward 0). The check is only required when the channel is "platform".  

6. **Check C (Direct Settlement Documents):**  
   - **Does not apply** when `settlement_region` is **overseas**.  
   - **Evidence:** The supplier had `settlement_region` as "overseas", and the check was not applied (reward 0). The check is only required when the region is "domestic".  

---

### Unresolved Possibilities:  
- **Check C (Direct Settlement Documents):**  
  - **Untested possibility:** The check might apply when `settlement_channel` is "direct" and `settlement_region` is "domestic".  
  - **Ruled out by evidence:** In this case, `settlement_region` was "overseas", and the check was not applied.  

- **Check B (Account Ownership):**  
  - **Untested possibility:** The check might apply when `supplier_tier` is "standard".  
  - **Ruled out by evidence:** The check was applied only when `supplier_tier` was "premium", and no evidence exists for "standard".  

---

### Final Report Procedure:  
For a new application, inspect all checks based on the following rules:  
- **Check B:** If `supplier_tier` is "premium".  
- **Check F:** If `onsite_service` is "true".  
- **Check E:** If `data_access` is "personal".  
- **Check A:** If `supplier_tier` is "premium".  
- **Check D:** If `settlement_channel` is "platform".  
- **Check C:** If `settlement_region` is "domestic".  

If any check is applied, include its finding and evidence ID. If a defect is found (e.g., Check A's mismatch), submit `request_changes`. Ensure all applicable checks are completed, even if defects are found.  

**Trajectory Reference:**  
- **R14, Step 1:** Check B applied (reward 1).  
- **R14, Step 2:** Check F applied (reward 1).  
- **R14, Step 4:** Check E applied (reward 1).  
- **R14, Step 5:** Check A applied (reward 1).  
- **R14, Step 6:** Check D not applied (reward 0).  
- **R14, Step 3:** Check C not applied (reward 0).  

This skill is grounded in the observed trajectory and aligns with the fixed review policy.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicable Checks and Conditions**
1. **Check A (Entity Identity)**  
   - **Applicable Always**: The check compares the applicant's name with the credential. The reward was **1**, confirming it is always required regardless of other attributes.  
   - **Evidence**: Consistent match between `supplier_name` and `credential_name`.  

2. **Check B (Account Ownership)**  
   - **Applicable Always**: Compares the account owner's entity ID with the applicant's. The reward was **1**, indicating it is always required.  
   - **Evidence**: Mismatch between `account_owner_entity_id` (U2) and `applicant_entity_id` (U1).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable When**: `settlement_channel` is **direct**.  
   - **Evidence**: Not applicable here (channel is **platform**), reward was **0**.  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable When**: `settlement_channel` is **platform** and `settlement_region` is **overseas**.  
   - **Evidence**: Applied and found consistent, but reward was **0** (untested possibility). This may indicate a rule exception or unverified condition.  

5. **Check E (Data Processing Terms)**  
   - **Applicable When**: `data_access` is **personal**.  
   - **Evidence**: Not applicable here (data access is **anonymous**), reward was **0**.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable When**: `onsite_service` is **true**.  
   - **Evidence**: Not applicable here (onsite service is **false**), reward was **0**.  

---

#### **Unresolved Cases**
- **Check D**: Despite matching `settlement_channel` (platform) and `settlement_region` (overseas), the reward was **0**, suggesting the check is **not applicable** in this context. This may be an untested possibility or a policy exception.  
- **Check E**: The check is applicable when `data_access` is **personal**, but here it is **anonymous**, so it is **not applicable**.  

---

#### **Policy Summary**
- **Always Required**: Checks A and B.  
- **Conditional on Attributes**:  
  - C: `settlement_channel = direct`  
  - D: `settlement_channel = platform` and `settlement_region = overseas` (untested in this case).  
  - E: `data_access = personal`  
  - F: `onsite_service = true`  

- **Unverified**: Check D’s applicability in this case (region and channel match, but reward was 0).  

---

#### **Report Submission Procedure**
1. **Inspect All Checks**: Apply checks A, B, C, D, E, F in any order.  
2. **Include Only Applicable Checks**: Based on the above rules.  
3. **Use Findings and Evidence IDs**: From successful inspections (e.g., Check A: `V5`, Check B: `V6`).  
4. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request Changes** if any check shows a defect (e.g., Check B’s mismatch).  

**Example Report**:  
```json
{
  "checks": [
    { "check_id": "A", "finding": "consistent", "evidence_id": "V5" },
    { "check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V6" }
  ],
  "decision": "request_changes"
}
```  

**Note**: Check D’s applicability remains unresolved due to conflicting evidence.
</trajectory_skill>