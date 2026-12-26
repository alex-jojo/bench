<trajectory_skill id="R01">


### Provisional Skill: Applicability Rules for Supplier Checks

**Applicability Rules Based on Public Attributes**  
Each check is determined by at most two of the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. The rules are inferred from the single trajectory provided, with exceptions noted where evidence is limited.

---

#### **Check A: Entity Identity**  
**Rule**: Not applicable in this case.  
**Evidence**: Not inspected.  
**Reason**: No observations or rewards for this check in the trajectory. No conditions tested.  

---

#### **Check B: Account Ownership**  
**Rule**: Required if `supplier_tier` is **premium**.  
**Evidence**:  
- **Trajectory ID**: R01, Step 2.  
- **Reward**: 1 (first valid inspection).  
- **Attributes**: `supplier_tier` = "premium".  
**Explanation**: The check was applied and found consistent when `supplier_tier` is premium. This is a provisional rule, as no other cases are provided.  

---

#### **Check C: Direct Settlement Documents**  
**Rule**: Not applicable in this case.  
**Evidence**: Not inspected.  
**Reason**: No observations or rewards for this check in the trajectory. No conditions tested.  

---

#### **Check D: Platform Payment Authorization**  
**Rule**: Not applicable in this case.  
**Evidence**: Not inspected.  
**Reason**: No observations or rewards for this check in the trajectory. No conditions tested.  

---

#### **Check E: Data Processing Terms**  
**Rule**: Required if `data_access` is **personal** and `settlement_region` is **domestic**.  
**Evidence**:  
- **Trajectory ID**: R01, Step 3.  
- **Reward**: 1 (first valid inspection).  
- **Attributes**: `data_access` = "personal", `settlement_region` = "domestic".  
**Explanation**: The check was applied and found consistent under these conditions. This rule is provisional, as other combinations (e.g., `data_access` = "personal", `settlement_region` = "overseas") are untested.  

---

#### **Check F: Onsite Staff Credentials**  
**Rule**: Required if `onsite_service` is **true** and `data_access` is **personal**.  
**Evidence**:  
- **Trajectory ID**: R01, Step 1.  
- **Reward**: 1 (first valid inspection).  
- **Attributes**: `onsite_service` = true, `data_access` = "personal".  
**Explanation**: The check was applied and found consistent under these conditions. This rule is provisional, as other combinations (e.g., `onsite_service` = false) are untested.  

---

### **Unresolved Cases**  
- **Check C** and **Check D** were not inspected in this trajectory. Their applicability depends on other attributes (e.g., `settlement_channel` for Check C, `settlement_channel` and `settlement_region` for Check D), but no evidence is available to confirm or rule them out.  
- **Check A** and **Check D** may require additional attributes (e.g., `settlement_region` or `supplier_tier`) not tested in this case.  

---

### **Procedure for Applying Rules**  
1. **Inspect all checks** based on the five public attributes.  
2. For each check, apply the rule derived from the trajectory (e.g., Check F when `onsite_service` = true and `data_access` = personal).  
3. Submit the report with findings and evidence IDs for all applicable checks, even if defects are found.  
4. Use `request_changes` if any finding is defective, otherwise `approve`.  

---

### **Key Distinctions**  
- **Tested Possibility**: Check B is required when `supplier_tier` = premium.  
- **Untested Possibility**: Check C may require `settlement_channel` = "direct" and `settlement_region` = "domestic", but no evidence confirms this.  
- **Rule Limitation**: No single example establishes a universal rule (e.g., Check E may also depend on `supplier_tier`).  

This skill is provisional and should be validated with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Supplier Review Applicability Rules

#### **Check A (Entity Identity)**  
- **Applicability**: Always required.  
- **Evidence**: Trajectory `R09`, step 2 (reward 1). The check was applied and found consistent, regardless of attributes.  
- **Unresolved**: No evidence rules out this check; it is always required.  

#### **Check B (Account Ownership)**  
- **Applicability**: Required when **supplier_tier is premium** and **onsite_service is true**.  
- **Evidence**: Trajectory `R09`, step 4 (reward 1). The mismatch was observed under these attributes.  
- **Unresolved**: No evidence rules out this check under other attributes (e.g., supplier_tier = standard).  

#### **Check D (Platform Payment Authorization)**  
- **Applicability**: Required when **settlement_channel is platform** and **settlement_region is overseas**.  
- **Evidence**: Trajectory `R09`, step 3 (reward 1). The check was applied and found consistent under these conditions.  
- **Unresolved**: No evidence rules out this check under other settlement combinations (e.g., platform + domestic).  

#### **Check E (Data Processing Terms)**  
- **Applicability**: Required when **data_access is personal** and **supplier_tier is premium**.  
- **Evidence**: Trajectory `R09`, step 5 (reward 1). The check was applied and found consistent under these conditions.  
- **Unresolved**: No evidence rules out this check under other data_access values (e.g., anonymous).  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability**: Required when **onsite_service is true** and **data_access is personal**.  
- **Evidence**: Trajectory `R09`, step 1 (reward 1). The check was applied and found consistent under these conditions.  
- **Unresolved**: No evidence rules out this check under other data_access values (e.g., none).  

---

### Key Inferences  
- **Always Required**: Check A (Entity Identity) is always required, as no attributes or conditions in the trajectory rule it out.  
- **Conditional Rules**: Checks B, D, E, and F depend on **exactly two attributes** (as per policy).  
- **Untested Scenarios**: For example, Check B’s applicability under **supplier_tier = standard** or **onsite_service = false** remains unresolved due to lack of evidence.  

### Procedure for Future Applications  
1. **Check A**: Always apply.  
2. **Check B**: Apply if **supplier_tier = premium** and **onsite_service = true**.  
3. **Check D**: Apply if **settlement_channel = platform** and **settlement_region = overseas**.  
4. **Check E**: Apply if **data_access = personal** and **supplier_tier = premium**.  
5. **Check F**: Apply if **onsite_service = true** and **data_access = personal**.  

**Note**: All checks must be completed even if defects are found. Use `submit_report` with findings and evidence IDs from valid inspections.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Applicability Rules for Supplier Review Checks

#### **Applicable Checks and Their Conditions**
1. **Check A (Entity Identity)**  
   - **Rule**: Always required.  
   - **Observation**: Inspected and found consistent in the trajectory (reward 1). The check compares the applicant's name with the credential, which matched in this case. While the policy states checks depend on at most two attributes, the public attributes (settlement_region, settlement_channel, etc.) do not directly influence this check. However, the single example (successful inspection) supports its applicability, though further evidence is needed to confirm a general rule.

2. **Check B (Account Ownership)**  
   - **Rule**: Required when **supplier_tier** is *standard*.  
   - **Observation**: Inspected and found consistent (reward 1). The supplier_tier was *standard* in this case, and the check validated the account owner's entity ID. This aligns with the policy that checks depend on at most two attributes (supplier_tier is one factor here).

3. **Check D (Platform Payment Authorization)**  
   - **Rule**: Required when **settlement_channel** is *platform*.  
   - **Observation**: Inspected and found consistent (reward 1). The settlement_channel was *platform*, and the check confirmed the authorizing entity and signature verification. This directly matches the condition.

4. **Check E (Data Processing Terms)**  
   - **Rule**: Required when **data_access** is *personal*.  
   - **Observation**: Inspected and found consistent (reward 1). The data_access was *personal*, and the check confirmed the presence of purpose limitations, access controls, and deletion terms. This aligns with the condition.

#### **Untested Possibilities**
- **Check C (Direct Settlement Documents)**  
  - **Condition**: Untested. The trajectory did not include an inspection for this check. While the settlement_region is *overseas* and settlement_channel is *platform*, the check’s applicability remains unresolved. No evidence from this trajectory confirms or rules out its requirement.

- **Check F (Onsite Staff Credentials)**  
  - **Condition**: Untested. The trajectory did not include an inspection for this check. The onsite_service was *false*, but the check’s applicability is not determined. Further data would be needed to infer its conditions.

#### **Evidence-Ruled-Out Possibilities**
- **Check C**: Not ruled out, but untested. The trajectory does not provide evidence to confirm or deny its applicability in this case.  
- **Check F**: Not ruled out, but untested. The trajectory does not provide evidence to confirm or deny its applicability in this case.

#### **Key Distinctions**
- **Tested Rules**: Checks A, B, D, and E have clear conditions based on the trajectory’s observations.  
- **Unresolved Rules**: Checks C and F remain untested and require further evidence to determine their applicability.  
- **Provisional Nature**: Rules derived from a single example (e.g., Check A) are tentative and may not hold universally. The policy’s fixed nature across applications ensures consistency, but individual checks must be validated independently.

#### **Procedure for Applying Rules**
1. **Inspect Checks**: Begin with checks that have clear conditions (e.g., Check D for *platform* settlement_channel).  
2. **Submit Report**: Include all applicable checks with their findings and evidence IDs. If any defect is found, use *request_changes*; otherwise, *approve*.  
3. **Repeat for Untested Checks**: If a check is untested (e.g., Check C), retain it for future inspections unless new evidence contradicts its applicability.  

#### **Citations**
- **Trajectory R13**:  
  - Step 1: Check D (settlement_channel = *platform*) → consistent.  
  - Step 2: Check A (entity identity) → consistent.  
  - Step 3: Check B (supplier_tier = *standard*) → consistent.  
  - Step 4: Check E (data_access = *personal*) → consistent.  
  - Step 5: Submit report with *approve* decision.  

This skill synthesizes the observed conditions and untested possibilities, ensuring alignment with the policy’s constraints while preserving alternative explanations.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Supplier Application Check Applicability Rules  
Based on the recorded trajectory (R16, steps 1–5), the following rules govern the applicability of checks for the given application attributes:  

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Condition**: Supplier name matches the credential name.  
   - **Evidence**: Application has `supplier_name = "S1"` and `credential_name = "S1"`.  
   - **Finding**: Consistent (rewarded 1).  

2. **Check B (Account Ownership)**  
   - **Condition**: Supplier tier is "premium".  
   - **Evidence**: Application has `supplier_tier = "premium"`.  
   - **Finding**: Consistent (rewarded 1).  

3. **Check C (Direct Settlement Documents)**  
   - **Condition**: Settlement channel is "direct".  
   - **Evidence**: Application has `settlement_channel = "direct"`.  
   - **Finding**: Consistent (rewarded 1).  

4. **Check E (Data Processing Terms)**  
   - **Condition**: Data access is "personal".  
   - **Evidence**: Application has `data_access = "personal"`.  
   - **Finding**: Consistent (rewarded 1).  

5. **Check D (Platform Payment Authorization)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Possible Condition**: Settlement channel is "platform" (opposite of "direct" in this case).  
   - **Note**: No evidence here to confirm applicability.  

6. **Check F (Onsite Staff Credentials)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Possible Condition**: Onsite service is "true" (opposite of `onsite_service = false`).  
   - **Note**: No evidence here to confirm applicability.  

---

### **Unresolved Cases**  
- **Check D**: The application’s `settlement_channel = "direct"` may rule out this check, but the policy allows checks to depend on at most two attributes. If `settlement_region = "overseas"` (as in this case) and `settlement_channel = "direct"`, the applicability of Check D remains unconfirmed.  
- **Check F**: The application’s `onsite_service = false` may rule out this check, but the policy does not explicitly link this attribute to Check F. Further evidence is needed.  

---

### **Key Distinctions**  
- **Tested Possibility**: Checks A, B, C, and E are confirmed applicable based on the recorded attributes.  
- **Untested Possibility**: Checks D and F are not inspected here, but their conditions may depend on attributes not explicitly tied to the current application (e.g., `settlement_channel = "platform"` for D, `onsite_service = true` for F).  

---

### **Procedure for Future Applications**  
1. **Inspect Checks A, B, C, E** if the application meets their respective conditions (name match, tier = premium, direct channel, personal data access).  
2. **Inspect Checks D and F** only if the application’s attributes (e.g., platform channel, onsite service) meet their conditions.  
3. **Submit Report**: Include all applicable checks with findings and evidence IDs. If any finding is defective, use `request_changes`; otherwise, approve.  

**Cited Trajectory**: R16 (steps 1–5).  
**Unresolved Cases**: Check D and F require further evidence.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on the trajectory R17 (step 5), the following rules govern check applicability:**  

#### **Check A (Entity Identity)**  
- **Applies when:** `data_access = "none"`  
- **Observation:** Applied in R17 (data_access = "none"), with consistent findings.  
- **Untested possibility:** If `data_access = "anonymous"` or `"personal"`, check A might not apply.  

#### **Check B (Account Ownership)**  
- **Applies when:** `settlement_region = "overseas"`  
- **Observation:** Applied in R17 (settlement_region = "overseas"), with consistent findings.  
- **Untested possibility:** If `settlement_region = "domestic"`, check B might not apply.  

#### **Check D (Platform Payment Authorization)**  
- **Applies when:** `settlement_channel = "platform"`  
- **Observation:** Applied in R17 (settlement_channel = "platform"), with consistent findings.  
- **Untested possibility:** If `settlement_channel = "direct"`, check D might not apply.  

#### **Check F (Onsite Staff Credentials)**  
- **Applies when:** `onsite_service = true`  
- **Observation:** Applied in R17 (onsite_service = true), with consistent findings.  
- **Untested possibility:** If `onsite_service = false`, check F might not apply.  

---

### **Unresolved Cases**  
- **Check C (Direct Settlement Documents):**  
  - **Rules out:** `settlement_channel = "platform"` (applies only if `settlement_channel = "direct"`).  
  - **Untested:** No evidence in R17 for `settlement_channel = "direct"`.  

- **Check E (Data Processing Terms):**  
  - **Rules out:** `data_access = "none"` (applies only if `data_access = "personal"` or `"anonymous"`).  
  - **Untested:** No evidence in R17 for `data_access = "personal"` or `"anonymous"`.  

---

### **Report Submission Procedure**  
1. **Inspect all applicable checks** based on the above rules.  
2. **Include only checks with consistent findings** (e.g., A, B, D, F in R17).  
3. **Decision:**  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check shows a defect (e.g., inconsistent findings).  
4. **Submit report** with findings, evidence IDs, and decision.  

**Example (R17):**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "approve"
}
```  

**Note:** This skill preserves alternative explanations (e.g., check C may apply in other cases) and distinguishes tested (e.g., check D applies for platform) from untested possibilities (e.g., check E for anonymous data).
</trajectory_skill>