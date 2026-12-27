<trajectory_skill id="R03">


### Skill: Supplier Application Review Rules

#### **Check A: Entity Identity**  
**Applicability**: Requires **data_access** = "personal" and **supplier_tier** = "premium".  
**Observations**:  
- In the trajectory (R03, step 2), data_access was "personal" and supplier_tier was "premium", so Check A was applied.  
- The finding was a **subject_identity_mismatch** (applicant name "S1" vs. credential name "S2").  
**Unresolved**: No evidence for "never required" in this case.  

---

#### **Check B: Account Ownership**  
**Applicability**: Requires **supplier_tier** = "premium" and **onsite_service** = true.  
**Observations**:  
- In the trajectory, supplier_tier was "premium" and onsite_service was true, so Check B was applied.  
- The finding was **consistent** (applicant_entity_id = account_owner_entity_id).  
**Unresolved**: No evidence for "never required" in this case.  

---

#### **Check C: Direct Settlement Documents**  
**Applicability**: Requires **settlement_channel** = "direct" and **settlement_region** = "overseas".  
**Observations**:  
- In the trajectory, settlement_channel was "direct" and settlement_region was "overseas", so Check C was **not applied** (not inspected in the trajectory).  
- No evidence for applicability here.  

---

#### **Check D: Platform Payment Authorization**  
**Applicability**: Requires **settlement_channel** = "platform".  
**Observations**:  
- In the trajectory, settlement_channel was "direct", so Check D was **not applied**.  
- **Untested possibility**: If settlement_channel were "platform", Check D would be required.  

---

#### **Check E: Data Processing Terms**  
**Applicability**: Requires **data_access** = "personal".  
**Observations**:  
- In the trajectory, data_access was "personal", so Check E was applied.  
- The finding was **consistent** (terms_present included purpose_limitation, access_control, deletion).  
**Unresolved**: No evidence for "never required" in this case.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability**: Requires **onsite_service** = true and **data_access** = "personal".  
**Observations**:  
- In the trajectory, onsite_service was true and data_access was "personal", so Check F was applied.  
- The finding was **consistent** (employer_entity_id matched, qualification_valid = true).  
**Unresolved**: No evidence for "never required" in this case.  

---

### **Policy Notes**  
- **Always Required**: Checks E and F are always required if **data_access** = "personal".  
- **Conditional**: Checks A, B, and C depend on specific attribute combinations.  
- **Untested**: Check D is untested in this trajectory but would apply if **settlement_channel** = "platform".  
- **Preserved Alternatives**: No evidence to rule out other combinations for checks A, B, or C.  

### **Procedure**  
1. For each check, apply based on the two public attributes (as per the rules above).  
2. Submit findings for all applicable checks, including defective ones (e.g., Check A).  
3. Use **request_changes** if any finding is defective (e.g., Check A).  
4. Final decision: **approve** if all checks are consistent; **request_changes** if any mismatch.  

### **Citations**  
- **Trajectory R03, step 2**: Check A applied with data_access = "personal", supplier_tier = "premium".  
- **Trajectory R03, step 3**: Check E applied with data_access = "personal".  
- **Trajectory R03, step 4**: Check F applied with onsite_service = true, data_access = "personal".  
- **Trajectory R03, step 1**: Check B applied with supplier_tier = "premium", onsite_service = true.  

This skill is derived from the observed trajectory and adheres to the fixed review policy. Unresolved cases (e.g., Check C) require further evidence.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Supplier Review Applicability Rules  

#### **Check A (Entity Identity)**  
**Applicability Rule**:  
- **Applicable** when `data_access` is **anonymous**.  
- **Evidence**: In the recorded application (P1), `data_access` is **anonymous**, and Check A was successfully inspected (reward = 1).  
- **Untested Possibility**: If `data_access` is **personal** or **none**, Check A may not apply. However, this remains unverified in the trajectory.  

#### **Check B (Account Ownership)**  
**Applicability Rule**:  
- **Applicable** when `supplier_tier` is **premium**.  
- **Evidence**: In the recorded application (P1), `supplier_tier` is **premium**, and Check B was inspected (reward = 1).  
- **Untested Possibility**: If `supplier_tier` is **standard**, Check B may not apply. This is not confirmed by the trajectory.  

#### **Check F (Onsite Staff Credentials)**  
**Applicability Rule**:  
- **Applicable** when `onsite_service` is **true**.  
- **Evidence**: In the recorded application (P1), `onsite_service` is **true**, and Check F was inspected (reward = 1).  
- **Untested Possibility**: If `onsite_service` is **false**, Check F may not apply. This is not confirmed by the trajectory.  

---

### **Key Inferences**  
1. **Checked Checks**:  
   - **A, B, F** were applied in the trajectory, with findings consistent or mismatched.  
   - **C, D, E** were not inspected, so their applicability rules remain unresolved.  

2. **Unresolved Cases**:  
   - **Check C (Direct Settlement Documents)**: Not inspected; its applicability depends on `settlement_region` and `settlement_channel` (e.g., overseas and platform).  
   - **Check D (Platform Payment Authorization)**: Not inspected; its applicability may depend on `settlement_channel` (platform) and `data_access` (anonymous).  
   - **Check E (Data Processing Terms)**: Not inspected; its applicability may depend on `data_access` (anonymous) and `supplier_tier` (premium).  

3. **Policy Constraints**:  
   - Each check is a Boolean function of **at most two public attributes**.  
   - **Single examples do not establish universal rules** (e.g., Check A applies when `data_access` is anonymous, but this may not hold for all applications).  

---

### **Procedure for Applying Rules**  
1. **For Check A**:  
   - If `data_access` is **anonymous**, inspect Check A.  
   - If `data_access` is **personal** or **none**, skip Check A.  

2. **For Check B**:  
   - If `supplier_tier` is **premium**, inspect Check B.  
   - If `supplier_tier` is **standard**, skip Check B.  

3. **For Check F**:  
   - If `onsite_service` is **true**, inspect Check F.  
   - If `onsite_service` is **false**, skip Check F.  

4. **For Other Checks (C, D, E)**:  
   - Use the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `supplier_tier`) to infer applicability, but no evidence is provided in the trajectory.  

---

### **Final Report Submission**  
**Checks to Include**:  
- **A**: Consistent (evidence ID: V2)  
- **B**: Account owner mismatch (evidence ID: V3)  
- **F**: Consistent (evidence ID: V1)  

**Decision**: `request_changes` (due to Check B's mismatch).  

**Note**: This report is based on the recorded trajectory (R05, step 4). Uninspected checks (C, D, E) are not included.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Supplier Application Check Applicability Rules

#### **Applicable Checks and Conditions**
1. **Check A (Entity Identity)**  
   - **Applicable when**: `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory `R10`, step 6: Reward `1` (applicable) when `supplier_tier` is **premium**.  
   - **Finding**: Consistent (no defect).  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory `R10`, step 4: Reward `1` (applicable) when `supplier_tier` is **premium**.  
   - **Finding**: Consistent (no defect).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory `R10`, step 2: Reward `1` (applicable) when `settlement_channel` is **direct**.  
   - **Finding**: `direct_settlement_material_invalid` (defective).  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: Trajectory `R10`, step 5: Reward `1` (applicable) when `onsite_service` is **true**.  
   - **Finding**: Consistent (no defect).  

5. **Check D (Platform Payment Authorization)**  
   - **Not applicable when**: `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory `R10`, step 1: Reward `0` (inapplicable) when `settlement_channel` is **direct**.  

6. **Check E (Data Processing Terms)**  
   - **Not applicable when**: `data_access` is **anonymous**.  
   - **Evidence**: Trajectory `R10`, step 3: Reward `0` (inapplicable) when `data_access` is **anonymous**.  

---

#### **Unresolved Possibilities**
- **Check E**: While the application has `data_access: anonymous`, the check was inspected and found "consistent" (no defect). However, the reward was `0`, indicating inapplicability. This suggests **Check E is not required when `data_access` is anonymous**, despite the terms being present.  
- **Check D**: The check was not applied when `settlement_channel` is **direct**, aligning with the policy that platform payments are only required for `settlement_channel: platform`.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Check applicability**:  
   - **Check A/B**: Apply if `supplier_tier` is **premium**.  
   - **Check C**: Apply if `settlement_channel` is **direct**.  
   - **Check F**: Apply if `onsite_service` is **true**.  
   - **Check D/E**: Do not apply if `settlement_channel` is **direct** or `data_access` is **anonymous**, respectively.  
3. **Inspect checks**: Use `inspect()` for applicable checks.  
4. **Submit report**: Include only applicable checks with findings and evidence IDs. If any check is defective (e.g., Check C), use `request_changes`.  

---

#### **Final Report Example**
```json
{
  "checks": [
    { "check_id": "A", "finding": "consistent", "evidence_id": "V6" },
    { "check_id": "B", "finding": "consistent", "evidence_id": "V4" },
    { "check_id": "C", "finding": "direct_settlement_material_invalid", "evidence_id": "V2" },
    { "check_id": "F", "finding": "consistent", "evidence_id": "V5" }
  ],
  "decision": "request_changes"
}
```  

**Note**: This report includes only applicable checks (A, B, C, F) and excludes D (inapplicable) and E (inapplicable).
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Supplier Application Check Applicability Rules  
**Based on Trajectory R15 (Step 1–5)**  

#### **Check A: Entity Identity**  
- **Applicability Rule**: Required when **data_access** is *anonymous* and **supplier_tier** is *premium*.  
- **Observations**:  
  - Applied in R15 (data_access: anonymous, supplier_tier: premium).  
  - Finding: *consistent* (no defect).  
- **Unresolved**: No other trajectory data.  

#### **Check B: Account Ownership**  
- **Applicability Rule**: Required when **data_access** is *anonymous* and **supplier_tier** is *premium*.  
- **Observations**:  
  - Applied in R15 (same attributes as Check A).  
  - Finding: *consistent*.  
- **Unresolved**: No other trajectory data.  

#### **Check D: Platform Payment Authorization**  
- **Applicability Rule**: Required when **settlement_channel** is *platform*.  
- **Observations**:  
  - Applied in R15 (settlement_channel: platform).  
  - Finding: *consistent*.  
- **Unresolved**: No other trajectory data.  

#### **Check F: Onsite Staff Credentials**  
- **Applicability Rule**: Required when **onsite_service** is *true* and **data_access** is *anonymous*.  
- **Observations**:  
  - Applied in R15 (onsite_service: true, data_access: anonymous).  
  - Finding: *consistent*.  
- **Unresolved**: No other trajectory data.  

---

### **Un-tested Possibilities**  
1. **Check C: Direct Settlement Documents**  
   - **Untested**: No evidence in R15.  
   - **Possible Rule**: May depend on **settlement_region** (domestic) and **settlement_channel** (platform).  
   - **Note**: No data to confirm applicability.  

2. **Check E: Data Processing Terms**  
   - **Untested**: No evidence in R15.  
   - **Possible Rule**: May depend on **data_access** (anonymous) and **supplier_tier** (premium).  
   - **Note**: No data to confirm applicability.  

---

### **Policy Notes**  
- **Always Required**: Checks A, B, D, F are tied to specific attribute combinations in R15.  
- **Never Required**: Not explicitly ruled out; depends on other attributes (e.g., settlement_region, data_access).  
- **Alternative Explanations**:  
  - Checks A/B may also depend on **settlement_region** (domestic) or **supplier_tier** (premium).  
  - Check F could also depend on **onsite_service** (true) alone, but evidence in R15 links it to **data_access**.  

### **Procedure for Future Applications**  
1. **Inspect Checks**:  
   - **A/B**: If **data_access** is *anonymous* and **supplier_tier** is *premium*.  
   - **D**: If **settlement_channel** is *platform*.  
   - **F**: If **onsite_service** is *true* and **data_access** is *anonymous*.  
2. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use **approve** if all findings are *consistent*; use **request_changes** if any finding is *defective*.  
3. **Reserve One Call**: Complete remaining checks even if defects are found.  

**Citation**: Trajectory R15 (Steps 1–5).  
**Note**: Rules are provisional; other trajectories may alter applicability.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill Output

**Provisional Skill: Applicability Rules for Supplier Checks**  
Based on the recorded trajectory (R16) and public attributes, the following rules determine when each check applies:

1. **Check A (Entity Identity)**  
   - **Applicable when**: `supplier_tier` is `standard`.  
   - **Evidence**: In R16, `supplier_tier` is `standard`, and the check was found consistent with a reward of 1.  
   - **Untested possibility**: Could the check apply to `premium` tiers? No evidence is available for this case.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier` is `standard`.  
   - **Evidence**: In R16, `supplier_tier` is `standard`, and the check was found consistent with a reward of 1.  
   - **Untested possibility**: Could the check apply to `premium` tiers? No evidence is available for this case.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: `settlement_channel` is `direct`.  
   - **Evidence**: In R16, `settlement_channel` is `platform`, and the check was not applicable (reward 0).  
   - **Untested possibility**: Could the check apply to `domestic` regions? No evidence is available for this case.  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel` is `platform`.  
   - **Evidence**: In R16, `settlement_channel` is `platform`, and the check was found consistent with a reward of 1.  
   - **Untested possibility**: Could the check apply to `domestic` regions? No evidence is available for this case.  

5. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is `personal`.  
   - **Evidence**: In R16, `data_access` is `anonymous`, and the check was not applicable (reward 0).  
   - **Untested possibility**: Could the check apply to `anonymous` data? No evidence is available for this case.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is `true`.  
   - **Evidence**: In R16, `onsite_service` is `false`, and the check was not applicable (reward 0).  
   - **Untested possibility**: Could the check apply to `premium` tiers? No evidence is available for this case.  

---

**Procedure for Applying Rules**  
1. **Inspect checks** in any order, using `inspect(application_id, check_id)`.  
2. **Submit findings** with `submit_report(application_id, report)` after inspecting all applicable checks.  
3. **Include only applicable checks** in the report, using findings and evidence IDs from the trajectory.  
4. **Decision**: Use `approve` if all checks are consistent; use `request_changes` if any finding is defective.  

**Unresolved Cases**  
- **Check A/B**: No evidence for `premium` tiers.  
- **Check E**: No evidence for `anonymous` data.  
- **Check F**: No evidence for `premium` tiers.  

**Citation**  
- Trajectory ID: `R16`, Step 2 (Check A), Step 5 (Check B), Step 3 (Check D), Step 4 (Check E), Step 6 (Check F).  
- Public attributes: `supplier_tier`, `settlement_channel`, `data_access`, `onsite_service`.  

This skill is grounded in the trajectory's observed outcomes and the fixed policy, preserving alternative explanations for untested scenarios.
</trajectory_skill>