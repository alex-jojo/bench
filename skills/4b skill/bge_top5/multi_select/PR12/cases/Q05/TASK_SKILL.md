<trajectory_skill id="R04">


### Provisional Skill: Supplier Application Check Applicability Rules

**Applicability Rules for Each Check:**

1. **Check A (Entity Identity):**  
   - **Always required.**  
   - **Reason:** The check was successfully inspected (reward 1) regardless of attributes. The supplier's name and credential name matched (consistent finding), indicating it is always required.  
   - **Unresolved:** No attribute directly links to this check, but the policy requires checks to depend on at most two attributes. This may be an exception or require further evidence.

2. **Check B (Account Ownership):**  
   - **Always required.**  
   - **Reason:** The check was applied (reward 1) and found to have a mismatch (account owner mismatch). The supplier tier is "premium," but no attribute directly influences this check.  
   - **Unresolved:** The policy mandates dependency on two attributes, but no clear link exists in this case.

3. **Check C (Direct Settlement Documents):**  
   - **Applies when `settlement_channel` is "direct".**  
   - **Evidence:** The check was applied (reward 1) with `settlement_channel` set to "direct" and found consistent.  
   - **Untested Possibility:** If `settlement_channel` is "platform," this check may not apply.  

4. **Check D (Platform Payment Authorization):**  
   - **Applies when `settlement_channel` is "platform".**  
   - **Evidence:** The check was not applied (reward 0) because `settlement_channel` is "direct."  
   - **Untested Possibility:** If `settlement_channel` is "platform," this check may apply.  

5. **Check E (Data Processing Terms):**  
   - **Applies when `data_access` is "personal".**  
   - **Evidence:** The check was applied (reward 1) with `data_access` set to "personal" and found consistent.  
   - **Untested Possibility:** If `data_access` is "anonymous," this check may not apply.  

6. **Check F (Onsite Staff Credentials):**  
   - **Applies when `onsite_service` is "true".**  
   - **Evidence:** The check was not applied (reward 0) because `onsite_service` is "false."  
   - **Untested Possibility:** If `onsite_service` is "true," this check may apply.  

---

**Key Observations:**  
- **Check B** and **Check A** are always required, but their applicability is not tied to any attributes. This may violate the policy's requirement for checks to depend on two attributes.  
- **Check C** and **Check D** are mutually exclusive based on `settlement_channel`.  
- **Check E** is tied to `data_access`, while **Check F** depends on `onsite_service`.  

**Unresolved Cases:**  
- The applicability of **Check B** and **Check A** is not grounded in the five public attributes. Further evidence is needed to align these checks with the policy.  
- The policy may allow checks to be always required if no attributes influence them, but this requires clarification.  

**Procedure for Application:**  
1. For **Check A** and **Check B**, always include them in the report.  
2. For **Check C**, inspect if `settlement_channel` is "direct".  
3. For **Check D**, inspect if `settlement_channel` is "platform".  
4. For **Check E**, inspect if `data_access` is "personal".  
5. For **Check F**, inspect if `onsite_service` is "true".  

**Final Decision:**  
- Submit a report with all applicable checks, their findings, and evidence IDs. If any check is defective (e.g., mismatched account owner), use `request_changes`. Otherwise, approve.  

**Citation:**  
- Trajectory `R04`, steps 1–7, where checks B, C, E, and A were applied, and checks D and F were not.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Observations**: Inspected and found consistent (reward 1). The check compares the applicant’s name with the credential, which matched in this case. No public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) directly influence this check.  
- **Unresolved**: The policy states checks depend on at most two attributes, but this check’s outcome does not align with any public attributes.  

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Observations**: Inspected and found consistent (reward 1). The check compares entity IDs, which matched in this case. No public attributes influence this check.  
- **Unresolved**: The policy allows checks based on at most two attributes, but this check’s outcome does not correlate with any public attributes.  

#### **Check C: Direct Settlement Documents**  
- **Applicability**: **Untested**.  
- **Observations**: Not inspected in this trajectory. No evidence to determine its conditions.  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: **Untested**.  
- **Observations**: Not inspected in this trajectory. No evidence to determine its conditions.  

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when `data_access` is **personal**.  
- **Observations**: Inspected and found consistent (reward 1). The application has `data_access: "personal"`, and the terms (purpose limitation, access control, deletion) were present.  
- **Ruled Out**: Not required when `data_access` is **anonymous** or **none** (untested).  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when `onsite_service` is **true**.  
- **Observations**: Inspected and found invalid (reward 1). The application has `onsite_service: true`, but the credential was invalid.  
- **Ruled Out**: Not required when `onsite_service` is **false** (untested).  

---

### Key Inferences  
- **Always Required**: Checks A and B (entity identity and account ownership) are consistently applied regardless of public attributes.  
- **Conditional**: Checks E and F depend on `data_access` and `onsite_service`, respectively.  
- **Unresolved**: Checks C and D lack evidence in this trajectory.  

### Reporting Procedure  
1. **Inspect all checks** (A–F) in any order.  
2. **Submit findings** only for checks with valid evidence (e.g., Check E when `data_access` is personal, Check F when `onsite_service` is true).  
3. **Decision**: Use `request_changes` if any check fails (e.g., Check F’s invalid credential), otherwise `approve`.  
4. **Preserve alternative explanations**: For untested checks (C, D), defer to future evidence.  

**Cited Trajectory**: R11 (Steps 1–5, Observations V1–V4).  
**Unresolved Cases**: Checks C and D require further testing.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Determined by Observations**
1. **Check C (Direct settlement documents)**  
   - **Rule**: Not applicable when `settlement_channel` is **platform**.  
   - **Evidence**: In the trajectory (R12, step 1), Check C was inspected but found **inapplicable** (reward 0). The application has `settlement_channel: platform`, which rules out this check.  
   - **Untested Possibility**: Could Check C apply if `settlement_channel` is **direct**? No evidence is provided for this scenario.  

2. **Check E (Data processing terms)**  
   - **Rule**: Applicable when `data_access` is **personal**.  
   - **Evidence**: In the trajectory (R12, step 2), Check E was inspected and found **applicable** (reward 1). The application has `data_access: personal`, confirming this rule.  
   - **Untested Possibility**: Could Check E apply if `data_access` is **anonymous**? No evidence is provided for this scenario.  

3. **Check B (Account ownership)**  
   - **Rule**: Applicable regardless of attributes (unresolved).  
   - **Evidence**: In the trajectory (R12, step 3), Check B was inspected and found **applicable** (reward 1). The application has `settlement_region: overseas`, `settlement_channel: platform`, `data_access: personal`, `onsite_service: true`, and `supplier_tier: standard`. However, no public attribute directly correlates to the check’s outcome (e.g., `account_owner_mismatch`).  
   - **Untested Possibility**: Could Check B depend on `supplier_tier` or `onsite_service`? No evidence is provided to confirm this.  

#### **Unresolved Cases**
- **Check D (Platform payment authorization)**: Not inspected in the trajectory. Its applicability depends on `settlement_channel: platform`, but no evidence is provided to confirm or deny this.  
- **Check F (Onsite staff credentials)**: Not inspected in the trajectory. Its applicability may depend on `onsite_service: true`, but no evidence is provided.  

#### **Policy Implications**
- **Check C**: Exclusively ruled out by `settlement_channel: platform`.  
- **Check E**: Confirmed by `data_access: personal`.  
- **Check B**: Applicable but attributes are unresolved.  

#### **Report Submission Rules**
- **Submit all applicable checks** (B, E) with findings and evidence IDs.  
- **Decision**: `request_changes` if any check is defective (e.g., Check B’s `account_owner_mismatch`).  
- **Uninspected checks (D, F)**: Do not include in the report unless explicitly applicable.  

**Cited Trajectory**: R12, steps 1–4.  
**Unresolved Conditions**: Check B’s attributes, Check D/F applicability.
</trajectory_skill>

<trajectory_skill id="R14">


### Skill: Supplier Application Review Applicability Rules

#### **Applicable Checks and Conditions**
1. **Check A (Entity Identity)**  
   - **Always Required**  
   - **Reason**: The check was applied (reward = 1) and found a mismatch, indicating it is always required regardless of attributes.  
   - **Evidence**: Trajectory `R14`, Step 6.  

2. **Check B (Account Ownership)**  
   - **Required if `supplier_tier == "premium"`**  
   - **Reason**: The check was applied (reward = 1) when `supplier_tier` was "premium".  
   - **Evidence**: Trajectory `R14`, Step 4.  

3. **Check C (Direct Settlement Documents)**  
   - **Not Required if `settlement_channel == "direct"`**  
   - **Reason**: The check was applied (reward = 0), indicating it does not apply when `settlement_channel` is "direct".  
   - **Evidence**: Trajectory `R14`, Step 5.  

4. **Check D (Platform Payment Authorization)**  
   - **Not Required if `settlement_channel == "direct"`**  
   - **Reason**: The check was applied (reward = 0), indicating it does not apply when `settlement_channel` is "direct".  
   - **Evidence**: Trajectory `R14`, Step 3.  

5. **Check E (Data Processing Terms)**  
   - **Required if `data_access == "personal"`**  
   - **Reason**: The check was applied (reward = 1) when `data_access` was "personal".  
   - **Evidence**: Trajectory `R14`, Step 1.  

6. **Check F (Onsite Staff Credentials)**  
   - **Required if `onsite_service == true`**  
   - **Reason**: The check was applied (reward = 1) when `onsite_service` was true.  
   - **Evidence**: Trajectory `R14`, Step 2.  

---

#### **Unresolved Cases**
- **Check A**: While applied in this case, the policy may require further validation for other scenarios (e.g., non-"premium" tiers or non-"personal" data access).  
- **Check C/D**: The evidence rules out their applicability when `settlement_channel == "direct"`, but no explicit rule is provided for other `settlement_channel` values (e.g., "platform").  

---

#### **Procedure for Application**
1. **Inspect Checks**:  
   - **A**: Always required.  
   - **B**: If `supplier_tier == "premium"`.  
   - **E**: If `data_access == "personal"`.  
   - **F**: If `onsite_service == true`.  
   - **C/D**: Skip if `settlement_channel == "direct"`.  

2. **Submit Report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any check returns a defective finding (e.g., Check A's mismatch).  
   - Complete all applicable checks even if defects are found.  

3. **Final Decision**:  
   - **Approve** if all checks are consistent.  
   - **Request Changes** if any check is defective (e.g., Check A's mismatch).  

---

#### **Key Observations**
- **Check A** is always required, but its finding (mismatch) is a material defect.  
- **Check B** is tied to `supplier_tier == "premium"`.  
- **Check E** depends on `data_access == "personal"`.  
- **Check F** depends on `onsite_service == true`.  
- **Checks C/D** are not required when `settlement_channel == "direct"`.  

This skill is derived from the provided trajectory and adheres to the policy of using at most two public attributes per check. Unresolved cases (e.g., `settlement_channel == "platform"`) require further evidence.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill Output

**Provisional Skill: Supplier Review Applicability Rules**  
Based on the trajectory, the following rules govern the applicability of checks for the supplier application:

1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Reason**: The check compares the applicant's name with the credential. The reward of 1 confirms it is always applicable, regardless of attributes.  
   - **Evidence**: Trajectory `R16`, step 3: `check_id="A"`, `finding="consistent"`, `reward=1`.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Always required.  
   - **Reason**: The check verifies the account owner's entity ID matches the applicant's. The reward of 1 confirms it is always applicable.  
   - **Evidence**: Trajectory `R16`, step 2: `check_id="B"`, `finding="consistent"`, `reward=1`.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required only if `data_access = "personal"` and `onsite_service = true`.  
   - **Reason**: The check was inspected (reward=0) but not included in the report. The reward of 0 suggests it is not applicable when `data_access = "none"`.  
   - **Evidence**: Trajectory `R16`, step 1: `check_id="F"`, `finding="consistent"`, `reward=0`.  

4. **Other Checks (C, D, E)**  
   - **Applicability**: Not required in this case.  
   - **Reason**: No evidence in the trajectory indicates these checks are applicable. The policy allows for checks to be skipped if not required by attributes.  

**Procedure for Submitting the Report**  
- **Always inspect**: Checks A and B.  
- **Conditional inspection**: Check F only if `data_access = "personal"` and `onsite_service = true`.  
- **Final Decision**: If all required checks are consistent, approve. If any check is defective, request changes.  

**Unresolved Cases**  
- Check C (Direct Settlement Documents): Not inspected. Applicability depends on `settlement_region` and `settlement_channel`, but no evidence in the trajectory.  
- Check D (Platform Payment Authorization): Not inspected. Applicability depends on `settlement_channel`, but no evidence in the trajectory.  
- Check E (Data Processing Terms): Not inspected. Applicability depends on `data_access`, but no evidence in the trajectory.  

**Final Report Example**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"}
  ],
  "decision": "approve"
}
```  
**Note**: This report includes only checks A and B, as they are always required. Checks C, D, E, and F were not applicable based on the attributes in this case.
</trajectory_skill>