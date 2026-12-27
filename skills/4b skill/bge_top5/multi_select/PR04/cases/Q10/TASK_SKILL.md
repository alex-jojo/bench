<trajectory_skill id="R05">


### Provisional Skill: Supplier Review Applicability Rules

#### **Check A (Entity Identity)**  
**Applicability**: Always required.  
**Condition**: The applicant's name matches the credential name.  
**Evidence**: The first successful inspection (step 1) confirmed consistency, with a reward of 1.  
**Untested Possibility**: Could the check be conditional on other attributes (e.g., supplier tier)?  
**Ruled Out**: No evidence suggests dependency on other attributes (settlement_region, data_access, etc.).  

---

#### **Check B (Account Ownership)**  
**Applicability**: Required when the applicant's entity ID does not match the account owner's.  
**Condition**: Entity ID mismatch (applicant_entity_id ≠ account_owner_entity_id).  
**Evidence**: The first successful inspection (step 3) found a mismatch, with a reward of 1.  
**Untested Possibility**: Could the check depend on settlement_region or supplier tier?  
**Ruled Out**: No evidence links this check to settlement_region or supplier_tier.  

---

#### **Check C (Direct Settlement Documents)**  
**Applicability**: Not required.  
**Condition**: Not applicable when the settlement_channel is **platform** (as in this case).  
**Evidence**: First successful inspection (step 6) had a reward of 0, indicating inapplicability.  
**Untested Possibility**: Could the check apply if data_access is "personal"?  
**Ruled Out**: The application has data_access = "anonymous", and the check was not triggered.  

---

#### **Check D (Platform Payment Authorization)**  
**Applicability**: Required when the settlement_channel is **platform**.  
**Condition**: Settlement_channel = "platform" (as in this case).  
**Evidence**: First successful inspection (step 4) confirmed consistency, with a reward of 1.  
**Untested Possibility**: Could the check depend on supplier_tier?  
**Ruled Out**: No evidence links this check to supplier_tier.  

---

#### **Check E (Data Processing Terms)**  
**Applicability**: Required when data_access is **anonymous** and all terms (purpose limitation, access control, deletion) are present.  
**Condition**: data_access = "anonymous" and terms_present = ["purpose_limitation", "access_control", "deletion"].  
**Evidence**: First successful inspection (step 5) confirmed consistency, with a reward of 1.  
**Untested Possibility**: Could the check apply if data_access is "personal"?  
**Ruled Out**: The application has data_access = "anonymous", and the check was triggered.  

---

#### **Check F (Onsite Staff Credentials)**  
**Applicability**: Not required.  
**Condition**: Not applicable when onsite_service is **false** (as in this case).  
**Evidence**: First successful inspection (step 2) had a reward of 0, indicating inapplicability.  
**Untested Possibility**: Could the check apply if data_access is "personal"?  
**Ruled Out**: The application has data_access = "anonymous", and the check was not triggered.  

---

### **Final Report Procedure**  
1. **Inspect all checks**: A, B, D, E (applicable based on conditions).  
2. **Submit report**:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `request_changes` if any finding is defective (e.g., Check B found a mismatch).  
   - Exclude non-applicable checks (C, F).  
3. **Decision**:  
   - `request_changes` if any check fails (e.g., Check B).  
   - `approve` if all checks are consistent.  

### **Unresolved Cases**  
- **Check C**: No evidence confirms applicability in cases where settlement_channel is "platform".  
- **Check F**: No evidence confirms applicability when onsite_service is "false".  

This skill is grounded in the trajectory's observations and adheres to the policy of using at most two attributes per check.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Supplier Review Applicability Rules  
**Checks A, B, and E are always required. Checks C, D, and F are never required.**  

#### **Applicability Rules**  
1. **Check A (Entity Identity):**  
   - **Applies** regardless of attributes.  
   - **Evidence:** Reward of 1 for first valid inspection (step 2), indicating applicability.  
   - **Reason:** The check is always required, as its reward was 1, and no attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) directly influence its applicability.  

2. **Check B (Account Ownership):**  
   - **Applies** regardless of attributes.  
   - **Evidence:** Reward of 1 for first valid inspection (step 6), indicating applicability.  
   - **Reason:** The check is always required, as its reward was 1, and no attributes influence its applicability.  

3. **Check E (Data Processing Terms):**  
   - **Applies** when `data_access` is **anonymous** and `supplier_tier` is **standard**.  
   - **Evidence:** Reward of 1 for first valid inspection (step 4), indicating applicability.  
   - **Reason:** The check depends on `data_access` (anonymous) and `supplier_tier` (standard), both of which are present in the application.  

4. **Checks C, D, F:**  
   - **Do not apply** in this case.  
   - **Evidence:** Rewards of 0 for first valid inspections (steps 1, 3, 5), indicating inapplicability.  
   - **Reason:**  
     - **Check C (Direct Settlement Documents):** `settlement_channel` is **platform**, not **direct**, so the check is irrelevant.  
     - **Check D (Platform Payment Authorization):** `data_access` is **anonymous**, not **personal**, so the check is not required.  
     - **Check F (Onsite Staff Credentials):** `onsite_service` is **false**, so the check is irrelevant.  

#### **Unresolved Cases**  
- **Check C:** Could apply if `settlement_channel` is **direct** and `data_access` is **personal**. However, in this case, the check was not required.  
- **Check D:** Could apply if `settlement_channel` is **platform** and `data_access` is **personal**. However, in this case, `data_access` is **anonymous**, so the check is not required.  
- **Check F:** Could apply if `onsite_service` is **true**. However, in this case, `onsite_service` is **false**, so the check is not required.  

#### **Procedure for Applying Rules**  
1. **Check A:** Always required. Inspect first.  
2. **Check B:** Always required. Inspect second.  
3. **Check E:** Required if `data_access` is **anonymous** and `supplier_tier` is **standard**. Inspect third.  
4. **Checks C, D, F:** Skip unless attributes explicitly match (e.g., `settlement_channel` is **direct**, `data_access` is **personal**, or `onsite_service` is **true**).  

#### **Submit Report**  
Include **checks A, B, and E** in the report if their findings are consistent. If any finding is defective (e.g., inconsistent), use `request_changes`.  

**Example Report:**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"}
  ],
  "decision": "approve"
}
```  

**Citations:**  
- Trajectory `R10`, step 2 (Check A), reward 1.  
- Trajectory `R10`, step 6 (Check B), reward 1.  
- Trajectory `R10`, step 4 (Check E), reward 1.  
- Trajectory `R10`, step 1 (Check C), reward 0.  
- Trajectory `R10`, step 3 (Check D), reward 0.  
- Trajectory `R10`, step 5 (Check F), reward 0.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Determining Applicability of Supplier Checks Based on Attributes  

#### **Applicability Rules**  
1. **Check E (Data Processing Terms)**  
   - **Applicable if**: `data_access` is **personal** and `supplier_tier` is **premium**.  
   - **Evidence**: In the trajectory, `data_access` is "personal" and `supplier_tier` is "premium", and the check was successfully inspected (reward 1). The findings confirmed presence of purpose limitation, access control, and deletion terms.  

2. **Check F (Onsite Staff Credentials)**  
   - **Applicable if**: `onsite_service` is **true**.  
   - **Evidence**: The application has `onsite_service` set to **true**, and the check was inspected (reward 1). The finding revealed an invalid credential, but applicability depends solely on `onsite_service`.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable if**: `settlement_channel` is **direct**.  
   - **Evidence**: The application has `settlement_channel` as **direct**, and the check was inspected (reward 1). The findings confirmed validity of the document.  

4. **Check A (Entity Identity)**  
   - **Applicable if**: `supplier_tier` is **premium** (or name matches credential).  
   - **Evidence**: The application has `supplier_tier` as **premium**, and the check was inspected (reward 1). The findings confirmed the applicant's name matched the credential.  

5. **Check B (Account Ownership)**  
   - **Applicable if**: `supplier_tier` is **premium** (or entity IDs match).  
   - **Evidence**: The application has `supplier_tier` as **premium**, and the check was inspected (reward 1). The findings confirmed matching entity IDs.  

#### **Unresolved Possibilities**  
- **Check D (Platform Payment Authorization)**  
  - **Untested**: Not inspected in this trajectory.  
  - **Ruled Out**: Not applicable based on `settlement_channel` being **direct** (not platform), but this is not definitive. A single example cannot establish a general rule.  

#### **Alternative Explanations**  
- **Check E**: While `data_access` is "personal", the applicability could also depend on `settlement_region` (e.g., overseas), but this is not explicitly confirmed in the trajectory.  
- **Check F**: The invalid credential finding does not negate applicability; the check is still required if `onsite_service` is true.  

#### **Procedure for New Applications**  
1. For each check, evaluate the two relevant attributes (e.g., `data_access` and `supplier_tier` for Check E).  
2. Inspect checks in any order, ensuring all applicable checks are included in the report.  
3. Submit the report with findings and evidence IDs, using `request_changes` if any defect is found.  

#### **Citations**  
- Trajectory **R12**, Step 1: Check E applied with `data_access` = "personal" and `supplier_tier` = "premium".  
- Trajectory **R12**, Step 2: Check F applied with `onsite_service` = true.  
- Trajectory **R12**, Step 3: Check C applied with `settlement_channel` = "direct".  
- Trajectory **R12**, Step 4: Check A applied with `supplier_tier` = "premium".  
- Trajectory **R12**, Step 5: Check B applied with `supplier_tier` = "premium".  

This skill preserves the observed rules while acknowledging unresolved cases (e.g., Check D) and alternative explanations.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicability Rules**
1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is `anonymous`.  
   - **Evidence**: In the trajectory, `data_access` was `anonymous` (application ID `P1`), and check `E` was successfully inspected (reward 1). The facts confirmed presence of `purpose_limitation`, `access_control`, and `deletion` terms.  
   - **Unresolved**: No evidence for `data_access` being `personal` or `none` in other cases.  

2. **Check A (Entity identity)**  
   - **Applies when**: `supplier_tier` is `premium`.  
   - **Evidence**: In the trajectory, `supplier_tier` was `premium`, and check `A` was applied (reward 1). The facts showed `applicant_name` and `credential_name` matched (`S1`).  
   - **Unresolved**: No evidence for `supplier_tier` being `standard` or other attributes affecting this check.  

3. **Check B (Account ownership)**  
   - **Applies when**: `settlement_region` is `domestic`.  
   - **Evidence**: In the trajectory, `settlement_region` was `domestic`, and check `B` was applied (reward 1). The facts showed `applicant_entity_id` and `account_owner_entity_id` matched (`U1`).  
   - **Unresolved**: No evidence for `settlement_region` being `overseas` or other attributes affecting this check.  

#### **Untested Possibilities**
- **Check C (Direct settlement documents)**: Not inspected in this trajectory. The application has `settlement_region` as `domestic` and `settlement_channel` as `platform`. No evidence rules out or confirms its applicability.  
- **Check D (Platform payment authorization)**: Not inspected. No attributes in this trajectory (e.g., `settlement_channel` is `platform`) directly tie to this check.  

#### **Rules Ruled Out**
- **Check F (Onsite staff credentials)**: Not inspected. The application has `onsite_service` as `false`, but no evidence links this to the check’s applicability.  

#### **Final Report Procedure**
For a new application:  
1. Inspect **E** if `data_access` is `anonymous`.  
2. Inspect **A** if `supplier_tier` is `premium`.  
3. Inspect **B** if `settlement_region` is `domestic`.  
4. Submit a report with findings and decision (`approve` if all checks pass; `request_changes` if any defect is found).  

**Citation**: Trajectory `R16`, steps 1–4 (checks `E`, `A`, and `B` applied).  
**Unresolved**: Applicability of checks `C`, `D`, and `F` requires further evidence.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: Supplier Application Check Applicability Rules  
**Supported Rules**  
1. **Check A (Entity identity)**: Always applicable.  
   - **Condition**: No attribute dependency.  
   - **Evidence**: Trajectory R17, step 1 (reward 1).  
   - **Finding**: Consistent (applicant name matches credential).  

2. **Check B (Account ownership)**: Always applicable.  
   - **Condition**: No attribute dependency.  
   - **Evidence**: Trajectory R17, step 5 (reward 1).  
   - **Finding**: Account owner mismatch (entity IDs differ).  

3. **Check C (Direct settlement documents)**:  
   - **Applicable if** `settlement_region` is **overseas** and `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory R17, step 2 (reward 1).  
   - **Finding**: Consistent (certificate valid, issuer verified).  

4. **Check E (Data processing terms)**:  
   - **Applicable if** `data_access` is **anonymous** or **personal**.  
   - **Evidence**: Trajectory R17, step 3 (reward 1).  
   - **Finding**: Consistent (terms include purpose limitation, access control, deletion).  

5. **Check F (Onsite staff credentials)**:  
   - **Applicable if** `onsite_service` is **true** and `data_access` is **anonymous** or **personal**.  
   - **Evidence**: Trajectory R17, step 4 (reward 1).  
   - **Finding**: Consistent (employer matches, credential valid).  

---

### Unresolved Cases  
- **Check D (Platform payment authorization)**: No evidence in trajectory R17.  
  - **Possibility**: May depend on `settlement_channel` (platform vs. direct) or `supplier_tier` (premium vs. standard).  
  - **Untested**: Trajectory lacks data for this check.  

- **Check B (Account ownership)**: No attribute-based dependency (e.g., `supplier_tier` or `settlement_region`).  
  - **Untested**: Policy may vary, but trajectory R17 confirms it is always applicable.  

---

### Report Submission Procedure  
1. **Inspect all applicable checks** (A, B, C, E, F) in any order.  
2. **Include findings and evidence IDs** from successful inspections.  
3. **Decision**:  
   - **Approve** if all checks are consistent.  
   - **Request changes** if any check finds a defect (e.g., check B's account owner mismatch).  
4. **Example**:  
   ```json
   {
     "checks": [
       {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
       {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V5"},
       {"check_id": "C", "finding": "consistent", "evidence_id": "V2"},
       {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
       {"check_id": "F", "finding": "consistent", "evidence_id": "V4"}
     ],
     "decision": "request_changes"
   }
   ```  
   - **Note**: Only include checks with confirmed applicability (reward 1) and findings.  

---

### Key Policy Notes  
- **Always apply checks** A, B, C, E, F based on fixed rules.  
- **Check D** remains untested; its applicability depends on unresolved attributes (e.g., `settlement_channel` or `supplier_tier`).  
- **Uninspected checks** (e.g., D) are not included in the report.
</trajectory_skill>