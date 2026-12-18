<trajectory_skill id="R02">


### Provisional Skill: Supplier Application Check Applicability Rules  
**Based on Trajectory R02 (Steps 1–7)**  

#### **Applicability Rules**  
1. **Check A (Entity identity)**  
   - **Applicable Always**  
     - **Evidence**: Step 1 (reward 1) confirmed "consistent" findings for check A.  
     - **Attributes**: No explicit dependency observed, but entity name matching (applicant_name vs. credential_name) is always required.  
     - **Unresolved**: No counterexamples in this trajectory.  

2. **Check B (Account ownership)**  
   - **Applicable When**: Account owner entity ID matches applicant entity ID.  
     - **Evidence**: Step 6 (reward 1) confirmed "consistent" findings.  
     - **Attributes**: `applicant_entity_id` and `account_owner_entity_id` must be equal.  
     - **Unresolved**: No cases where IDs differ in this trajectory.  

3. **Check C (Direct settlement documents)**  
   - **Applicable When**: `settlement_channel` is "direct".  
     - **Evidence**: Step 3 (reward 0) indicated inapplicability for `settlement_channel: platform`.  
     - **Attributes**: Requires `settlement_channel == "direct"`.  
     - **Unresolved**: No cases where `settlement_channel` is "direct" in this trajectory.  

4. **Check D (Platform payment authorization)**  
   - **Applicable When**: `settlement_channel` is "platform".  
     - **Evidence**: Step 4 (reward 1) confirmed "consistent" findings.  
     - **Attributes**: Requires `settlement_channel == "platform"`.  
     - **Unresolved**: No counterexamples in this trajectory.  

5. **Check E (Data processing terms)**  
   - **Applicable When**: `data_access` is "anonymous" or "personal".  
     - **Evidence**: Step 2 (reward 0) indicated inapplicability for `data_access: none`.  
     - **Attributes**: Requires `data_access != "none"`.  
     - **Unresolved**: No cases where `data_access` is "anonymous" or "personal" in this trajectory.  

6. **Check F (Onsite staff credentials)**  
   - **Applicable When**: `onsite_service` is `true`.  
     - **Evidence**: Step 5 (reward 1) confirmed "consistent" findings.  
     - **Attributes**: Requires `onsite_service == true`.  
     - **Unresolved**: No counterexamples in this trajectory.  

---

#### **Key Observations**  
- **Ruled Out**:  
  - Check C and E are explicitly inapplicable for `settlement_channel: platform` and `data_access: none`, respectively (Steps 3 and 2).  
- **Untested Possibilities**:  
  - Check E might apply if `data_access` is "anonymous" or "personal" (untested in this trajectory).  
  - Check C might apply if `settlement_channel` is "direct" (untested in this trajectory).  

#### **Procedure for New Applications**  
1. Inspect checks based on attributes:  
   - Always inspect **A**, **B**, **D**, **F** (based on observed rules).  
   - Inspect **C** only if `settlement_channel == "direct"`.  
   - Inspect **E** only if `data_access != "none"`.  
2. Submit a report with all applicable checks, using findings and evidence IDs from inspections.  
3. Decide "approve" if all applicable checks are "consistent"; otherwise, "request_changes".  

#### **Citations**  
- **Check A**: Step 1 (reward 1).  
- **Check B**: Step 6 (reward 1).  
- **Check C**: Step 3 (reward 0).  
- **Check D**: Step 4 (reward 1).  
- **Check E**: Step 2 (reward 0).  
- **Check F**: Step 5 (reward 1).  

**Note**: This skill is provisional and applies only to the observed conditions in Trajectory R02. Unresolved cases (e.g., Check E with `data_access: anonymous`) require further testing.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel` is `platform`.  
   - **Evidence**: Trajectory R11 (Step 1): Inspected on application with `settlement_channel: platform`, reward 1.  
   - **Finding**: Consistent if `authorized_entity_id` matches `applicant_entity_id` and `signature_verified` is true.  

2. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is `personal`.  
   - **Evidence**: Trajectory R11 (Step 2): Inspected on application with `data_access: personal`, reward 1.  
   - **Finding**: Consistent if `terms_present` includes `purpose_limitation`, `access_control`, and `deletion`.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is `true`.  
   - **Evidence**: Trajectory R11 (Step 3): Inspected on application with `onsite_service: true`, reward 1.  
   - **Finding**: Consistent if `employer_entity_id` matches `applicant_entity_id` and `qualification_valid` is true.  

4. **Check A (Entity Identity)**  
   - **Applicable always** (no attribute dependency identified).  
   - **Evidence**: Trajectory R11 (Step 5): Inspected with reward 1, finding consistent when `applicant_name` matches `credential_name`.  
   - **Unresolved**: No explicit attribute rule inferred; may depend on unobserved conditions.  

5. **Check B (Account Ownership)**  
   - **Applicable always** (no attribute dependency identified).  
   - **Evidence**: Trajectory R11 (Step 4): Inspected with reward 1, finding `account_owner_mismatch` when `account_owner_entity_id` ≠ `applicant_entity_id`.  
   - **Unresolved**: No explicit attribute rule inferred; may depend on unobserved conditions.  

6. **Check C (Direct Settlement Documents)**  
   - **Untested**: Not inspected in trajectory R11.  
   - **Possibility**: May depend on `settlement_region` or `settlement_channel` (e.g., required for `settlement_region: domestic`).  
   - **Evidence**: No observations to confirm or rule out applicability.  

---

#### **Key Distinguishing Observations**
- **Ruled Out**:  
  - Check C is not required for `settlement_channel: platform` (observed in R11).  
  - Check D is **not** required for `settlement_region: overseas` (observed in R11).  

- **Unresolved**:  
  - Check A and B may always apply, but their dependency on attributes is not explicitly defined.  
  - Check C’s applicability depends on unobserved conditions (e.g., `settlement_region` or `supplier_tier`).  

---

#### **Procedure for Applying Rules**  
1. **Inspect required checks** based on attributes:  
   - If `settlement_channel` is `platform` → inspect **D**.  
   - If `data_access` is `personal` → inspect **E**.  
   - If `onsite_service` is `true` → inspect **F**.  
   - Always inspect **A** and **B** (no attribute dependency).  
2. **Submit report**:  
   - Use findings and evidence IDs from inspections.  
   - Decide `request_changes` if any finding is defective (e.g., Check B’s mismatch).  
   - Include only applicable checks (e.g., omit Check C if not required).  

#### **Citations**  
- Trajectory R11 (Steps 1–6) provides evidence for checks A, B, D, E, F.  
- Check C’s applicability remains unresolved due to lack of inspection.  

This skill preserves alternative explanations (e.g., Check A/B may depend on unobserved attributes) and distinguishes tested rules (D, E, F) from untested possibilities (C).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applicable if**: `supplier_tier == "premium"`  
   - **Evidence**: In trajectory R16 (step 1), check A was applied for a premium-tier supplier.  
   - **Unresolved**: No counterexamples in provided data.  

2. **Check B (Account Ownership)**  
   - **Applicable if**: `supplier_tier == "premium"`  
   - **Evidence**: Trajectory R16 (step 3) applied check B for a premium-tier supplier.  
   - **Unresolved**: No explicit attribute link in data; may depend on other factors.  

3. **Check D (Platform Payment Authorization)**  
   - **Applicable if**: `settlement_channel == "platform"`  
   - **Evidence**: Trajectory R16 (step 2) applied check D for a platform settlement.  
   - **Unresolved**: No counterexamples in provided data.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicable if**: `onsite_service == true`  
   - **Evidence**: Trajectory R16 (step 4) applied check F for onsite service.  
   - **Unresolved**: No counterexamples in provided data.  

#### **Inapplicable Checks**
- **Check C (Direct Settlement Documents)**  
  - **Not applicable** in this case. No evidence of conditions triggering it (e.g., `settlement_channel == "direct"`).  
  - **Unresolved**: May depend on unobserved attributes.  

- **Check E (Data Processing Terms)**  
  - **Not applicable** in this case. No evidence of conditions triggering it (e.g., `data_access != "none"`).  
  - **Unresolved**: May depend on unobserved attributes.  

#### **Procedure for New Applications**
1. **Inspect applicable checks** based on the above rules.  
2. **Submit a report** with findings and evidence IDs for all applicable checks.  
3. **Decision**:  
   - Use `approve` if all findings are consistent.  
   - Use `request_changes` if any finding is defective (e.g., inconsistent or missing evidence).  

#### **Key Constraints**
- **Rule Scope**: Each check depends on **at most two attributes**.  
- **Unresolved Cases**: Rules for checks C and E are not fully validated due to limited data.  
- **Budget**: Use 12 tool calls, prioritizing applicable checks first.  

#### **Citations**
- **Trajectory R16**: Steps 1–5 confirm applicability of checks A, B, D, and F for the given attributes.  
- **Observations**: Rewards of 1 for first valid inspections of checks A, B, D, and F validate their conditions.  

This skill is provisional and requires further testing to resolve ambiguities in checks C and E.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Application Check Applicability Rules

**Supported Rules:**
1. **Check A (Entity identity)**  
   - **Applicability:** Always required.  
   - **Condition:** Applicant's name matches the credential name.  
   - **Evidence:** Trajectory R17, Step 5: `applicant_name` ("S1") matched `credential_name` ("S1"), reward 1.  
   - **Unresolved:** No counterexamples in provided data.

2. **Check B (Account ownership)**  
   - **Applicability:** Required if applicant_entity_id equals account_owner_entity_id.  
   - **Condition:** `applicant_entity_id == account_owner_entity_id`.  
   - **Evidence:** Trajectory R17, Step 2: `applicant_entity_id` ("U1") matched `account_owner_entity_id` ("U1"), reward 1.  
   - **Unresolved:** No evidence of alternative conditions.

3. **Check C (Direct settlement documents)**  
   - **Applicability:** Required if `settlement_channel` is "direct".  
   - **Condition:** `settlement_channel == "direct"`.  
   - **Evidence:** Trajectory R17, Step 3: `settlement_channel` was "direct", reward 1.  
   - **Unresolved:** No counterexamples in provided data.

4. **Check D (Platform payment authorization)**  
   - **Applicability:** Required if `settlement_channel` is "platform".  
   - **Condition:** `settlement_channel == "platform"`.  
   - **Evidence:** Trajectory R17, Step 1: `settlement_channel` was "direct", reward 0 (inapplicable).  
   - **Unresolved:** No evidence of alternative conditions.

5. **Check E (Data processing terms)**  
   - **Applicability:** Required if `data_access` is "personal" **or** `supplier_tier` is "premium".  
   - **Condition:** `data_access == "personal"` **or** `supplier_tier == "premium"`.  
   - **Evidence:** Trajectory R17, Step 4: `data_access` was "personal", reward 1.  
   - **Unresolved:** No evidence of exclusivity between conditions.

6. **Check F (Onsite staff credentials)**  
   - **Applicability:** Required if `onsite_service` is true.  
   - **Condition:** `onsite_service == true`.  
   - **Evidence:** Trajectory R17, Step 6: `onsite_service` was false, reward 0 (inapplicable).  
   - **Unresolved:** No evidence of alternative conditions.

---

### Observations and Untested Possibilities  
- **Confirmed Rules:**  
  - Checks A, B, C, and E are applicable based on their respective conditions.  
  - Checks D and F are explicitly inapplicable for the given attributes.  

- **Unresolved Cases:**  
  - Check E’s applicability could depend on either `data_access` or `supplier_tier`. No evidence rules out combining both conditions.  
  - Check F’s inapplicability is confirmed for `onsite_service == false`, but no data exists to test if other attributes (e.g., `supplier_tier`) might override this.  

---

### Procedure for New Applications  
1. **Inspect Applicable Checks:**  
   - Use the rules above to determine which checks apply based on the application’s `settlement_channel`, `data_access`, `supplier_tier`, `onsite_service`, and entity/credential matches.  
   - Example: For `settlement_channel == "direct"`, inspect Check C. For `data_access == "personal"`, inspect Check E.  

2. **Submit Report:**  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

3. **Handle Defects:**  
   - Continue inspecting remaining checks even if a defect is found (e.g., Check F’s inapplicability does not halt other inspections).  

**Citations:**  
- Trajectory R17, Steps 1–6 and the final report.  
- Policy: Checks depend on at most two attributes, independent of IDs or material quality.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Applicability Rules Derived from Trajectory R19**  
1. **Check A (Entity identity)**  
   - **Applicable** when the applicant's name matches the credential name.  
   - **Evidence**: Step 3 (reward 1) showed consistent results for `applicant_name` and `credential_name` matching.  
   - **Attributes**: Always required (no dependency on other attributes).  

2. **Check B (Account ownership)**  
   - **Applicable** when the applicant's entity ID matches the account owner's entity ID.  
   - **Evidence**: Step 2 (reward 1) confirmed `applicant_entity_id` and `account_owner_entity_id` were identical.  
   - **Attributes**: Always required (no dependency on other attributes).  

3. **Check C (Direct settlement documents)**  
   - **Not applicable** when `settlement_channel` is `platform`.  
   - **Evidence**: Step 1 (reward 0) indicated the check was not applicable for `settlement_channel: platform`.  
   - **Attributes**: Required only if `settlement_channel` is `direct`.  

4. **Check D (Platform payment authorization)**  
   - **Applicable** when `settlement_channel` is `platform`.  
   - **Evidence**: Step 5 (reward 1) confirmed authorization for `settlement_channel: platform`.  
   - **Attributes**: Required if `settlement_channel` is `platform`.  

5. **Check E (Data processing terms)**  
   - **Not applicable** when `data_access` is `anonymous`.  
   - **Evidence**: Step 4 (reward 0) indicated the check was not applicable for `data_access: anonymous`.  
   - **Attributes**: Required only if `data_access` is `personal`.  

6. **Check F (Onsite staff credentials)**  
   - **Not applicable** when `onsite_service` is `false`.  
   - **Evidence**: Step 6 (reward 0) indicated the check was not applicable for `onsite_service: false`.  
   - **Attributes**: Required only if `onsite_service` is `true`.  

---

#### **Unresolved Cases**  
- **Check C and E**: The policy may allow exceptions if other attributes (e.g., `supplier_tier`) influence applicability, but no evidence in R19 supports this.  
- **Check F**: The `supplier_tier` (standard) could theoretically influence applicability, but no data in R19 confirms this.  

---

#### **Procedure for New Applications**  
1. **Inspect mandatory checks**: Always perform **A** and **B**.  
2. **Conditional checks**:  
   - Perform **D** if `settlement_channel` is `platform`.  
   - Perform **C** only if `settlement_channel` is `direct`.  
   - Perform **E** only if `data_access` is `personal`.  
   - Perform **F** only if `onsite_service` is `true`.  
3. **Submit report**: Include all applicable checks with findings and evidence IDs. Use `approve` if all findings are consistent; otherwise, request changes.  

#### **Citations**  
- **Check C**: Step 1 (reward 0) for `settlement_channel: platform`.  
- **Check E**: Step 4 (reward 0) for `data_access: anonymous`.  
- **Check F**: Step 6 (reward 0) for `onsite_service: false`.  

This skill applies to the given instance and is based on the observed trajectory. Alternative explanations (e.g., `supplier_tier` influencing checks) remain unresolved.
</trajectory_skill>