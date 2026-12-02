<trajectory_skill id="R06">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on Trajectory R06 (Step 1–4)**  

#### **Applicable Checks and Conditions**  
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel = "direct"`  
   - **Observation**: The application has `settlement_channel = "direct"`, and the check was successfully inspected (reward = 1).  
   - **Finding**: Consistent (certificate valid, issuer verified).  

2. **Check A (Entity identity)**  
   - **Applies when**: `data_access = "personal"`  
   - **Observation**: The application has `data_access = "personal"`, and the check was inspected (reward = 1).  
   - **Finding**: Subject identity mismatch (applicant name "S1" vs. credential name "S2").  

3. **Check B (Account ownership)**  
   - **Applies when**: `data_access = "personal"`  
   - **Observation**: The application has `data_access = "personal"`, and the check was inspected (reward = 1).  
   - **Finding**: Consistent (applicant entity ID matches account owner).  

---

#### **Untested Possibilities**  
- **Check D (Platform payment authorization)**  
  - **Untested**: Not inspected in this trajectory.  
  - **Hypothesis**: May apply if `settlement_channel = "platform"`. Since the application has `settlement_channel = "direct"`, this check is **not required** in this case.  

- **Check E (Data processing terms)**  
  - **Untested**: Not inspected in this trajectory.  
  - **Hypothesis**: May apply if `data_access = "personal"` (as in this case). However, the applicability is **not confirmed** by this episode.  

- **Check F (Onsite staff credentials)**  
  - **Untested**: Not inspected in this trajectory.  
  - **Hypothesis**: May apply if `onsite_service = true`. Since the application has `onsite_service = false`, this check is **not required** in this case.  

---

#### **Key Distinguishable Rules**  
- **Check C** is **always required** when `settlement_channel = "direct"`.  
- **Check A and B** are **required when `data_access = "personal"`**.  
- **Checks D, E, F** are **not required** in this case due to attribute mismatches, but their applicability depends on untested conditions (e.g., `settlement_channel = "platform"`, `onsite_service = true`).  

---

#### **Preserved Alternative Explanations**  
- **Check A** could apply regardless of `data_access`, but the trajectory confirms it is tied to `data_access = "personal"`.  
- **Check B** may depend on `supplier_tier` or `data_access`, but the trajectory attributes (`data_access = "personal"`) support its applicability.  
- **Untested checks (D, E, F)** could have different conditions, but the current evidence does not confirm them.  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks** based on the five attributes:  
   - **Settlement_channel** (direct/platform) → Check C/D.  
   - **Data_access** (none/anonymous/personal) → Check A/B/E.  
   - **Onsite_service** (true/false) → Check F.  
2. **Submit a report** with all applicable checks, their findings, and evidence IDs.  
3. **Decision**: Use `request_changes` if any check finds a defect (e.g., Check A).  

**Note**: This skill is provisional and may require further validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules Based on Attributes**
1. **Check A (Entity Identity)**  
   - **Applies** when the supplier's name matches the credential name (always true in this case).  
   - **Evidence**: Reward of 1 for first inspection (consistent finding).  
   - **Conditions**: No specific attributes required; always applicable.

2. **Check B (Account Ownership)**  
   - **Applies** when the account owner's entity ID matches the applicant's (always true in this case).  
   - **Evidence**: Reward of 1 for first inspection (consistent finding).  
   - **Conditions**: No specific attributes required; always applicable.

3. **Check F (Onsite Staff Credentials)**  
   - **Applies** when `onsite_service` is true (matches the application's `onsite_service: true`).  
   - **Evidence**: Reward of 1 for first inspection (consistent finding).  
   - **Conditions**: `onsite_service` = true.

4. **Check C (Direct Settlement Documents)**  
   - **Does not apply** when `settlement_channel` is "platform" (application's `settlement_channel: platform`).  
   - **Evidence**: Reward of 0 for first inspection (inapplicable).  
   - **Conditions**: `settlement_channel` = "direct" (untested possibility).

5. **Check D (Platform Payment Authorization)**  
   - **Does not apply** when `data_access` is "none" (application's `data_access: none`).  
   - **Evidence**: Reward of 0 for first inspection (inapplicable).  
   - **Conditions**: `data_access` = "personal" or "anonymous" (untested possibility).

6. **Check E (Data Processing Terms)**  
   - **Does not apply** when `data_access` is "none" (application's `data_access: none`).  
   - **Evidence**: Reward of 0 for first inspection (inapplicable).  
   - **Conditions**: `data_access` = "personal" or "anonymous" (untested possibility).

---

### **Key Distinctions**
- **Tested Possibility**:  
  - **Check F** is confirmed applicable when `onsite_service` is true (application's value: true).  
- **Untested Possibility**:  
  - **Check C** (direct payments) is not applicable here due to `settlement_channel: platform`, but its applicability depends on `settlement_channel: direct`.  
  - **Check D** and **Check E** are not applicable here due to `data_access: none`, but their applicability depends on `data_access: personal` or `data_access: anonymous`.

---

### **Report Submission**
**Checks to include**: A, B, F (all consistent).  
**Decision**: `approve` (no defective findings).  
**Evidence IDs**:  
- A: `V5`  
- B: `V4`  
- F: `V2`  

**Procedure**:  
1. Call `inspect` for checks A, B, F.  
2. Submit report with findings and evidence IDs.  
3. Decision: `approve` if all checks are consistent (as observed).  

**Unresolved Cases**:  
- Applicability of checks C, D, E depends on untested attributes (`settlement_channel: direct`, `data_access: personal/anonymous`).  
- No further data to confirm these rules.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Review Check Applicability Rules  
Based on the trajectory **R11** (steps 1–4), the following rules govern check applicability for the given attributes:  

#### **Applicable Checks**  
1. **Check A (Entity Identity)**  
   - **Condition**: `data_access = "none"`  
   - **Observation**: Applied in **R11** (step 3), reward = 1.  
   - **Finding**: Consistent (applicant name "S1" matches credential).  

2. **Check B (Account Ownership)**  
   - **Condition**: `supplier_tier = "standard"`  
   - **Observation**: Applied in **R11** (step 2), reward = 1.  
   - **Finding**: Consistent (entity IDs "U1" match).  

3. **Check C (Direct Settlement Documents)**  
   - **Condition**: `settlement_channel = "direct"`  
   - **Observation**: Applied in **R11** (step 2), reward = 1.  
   - **Finding**: Consistent (valid document with issuer verification).  

#### **Untested Possibilities**  
- **Check D (Platform Payment Authorization)**  
  - **Condition**: `settlement_channel = "platform"` (untested in this trajectory).  
  - **Evidence**: No inspection performed.  

- **Check E (Data Processing Terms)**  
  - **Condition**: `data_access = "personal"` (untested in this trajectory).  
  - **Evidence**: No inspection performed.  

- **Check F (Onsite Staff Credentials)**  
  - **Condition**: `onsite_service = true` (untested in this trajectory).  
  - **Evidence**: No inspection performed.  

#### **Policy Inference**  
- Each check depends on **at most two attributes** (as per policy).  
- **Checked rules** are grounded in the trajectory’s attributes:  
  - Check A: `data_access = "none"`  
  - Check B: `supplier_tier = "standard"`  
  - Check C: `settlement_channel = "direct"`  
- **Untested rules** (D, E, F) require further evidence to confirm their conditions.  

#### **Report Procedure**  
For a new application, inspect all checks whose conditions match the attributes:  
1. **Check A** if `data_access = "none"`.  
2. **Check B** if `supplier_tier = "standard"`.  
3. **Check C** if `settlement_channel = "direct"`.  
4. Submit a report with findings and evidence IDs from successful inspections. Use `request_changes` if any check is defective.  

**Note**: This skill is provisional and may require refinement with additional trajectories. Unobserved checks (D, E, F) are not yet validated.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Review Check Applicability Rules  
**Based on the recorded trajectory (R17, step 5), the following rules govern check applicability:**  

---

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Applicable if**: Supplier tier is *premium* (as in this case).  
   - **Evidence**: Consistent (applicant name matches credential).  
   - **Rule**: Always required for premium-tier suppliers.  

2. **Check B (Account Ownership)**  
   - **Applicable if**: Entity IDs (applicant and account owner) match.  
   - **Evidence**: Consistent (entity IDs are identical).  
   - **Rule**: Always required when entity IDs are identical, regardless of tier.  

3. **Check E (Data Processing Terms)**  
   - **Applicable if**: Data access is *anonymous* (as in this case).  
   - **Evidence**: Consistent (terms for purpose limitation, access control, and deletion are present).  
   - **Rule**: Always required when data access is *anonymous*.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicable if**: Onsite service is *true* (as in this case).  
   - **Evidence**: Consistent (staff credentials are valid).  
   - **Rule**: Always required when onsite service is *true*.  

---

#### **Untested Possibilities**  
- **Check C (Direct Settlement Documents)**  
  - **Untested**: Not inspected in this trajectory.  
  - **Unresolved**: The settlement channel is *platform*, but the check’s applicability depends on whether *settlement_channel* being *platform* excludes it. However, the policy states checks depend on at most two attributes, and this case does not confirm whether *platform* makes it inapplicable.  

- **Check D (Platform Payment Authorization)**  
  - **Untested**: Not inspected in this trajectory.  
  - **Unresolved**: The settlement channel is *platform*, but the check’s applicability depends on whether *settlement_region* (overseas) or *settlement_channel* (platform) triggers it. No evidence rules this out definitively.  

---

#### **Policy Inference**  
- **Always Required**: Checks A, B, E, F are required based on the attributes in this case.  
- **Conditional on Attributes**:  
  - Check A: *Supplier tier = premium*  
  - Check B: *Entity IDs match*  
  - Check E: *Data access = anonymous*  
  - Check F: *Onsite service = true*  
- **Unresolved**: Checks C and D may depend on *settlement_channel* or *settlement_region*, but no evidence confirms this.  

---

#### **Procedure for Future Applications**  
1. **Inspect all checks** (A–F) in any order.  
2. **Apply rules** based on the five attributes:  
   - **Settlement_region** (domestic/overseas)  
   - **Settlement_channel** (direct/platform)  
   - **Data_access** (none/anonymous/personal)  
   - **Onsite_service** (true/false)  
   - **Supplier_tier** (standard/premium)  
3. **Submit a report** with findings and evidence IDs for all applicable checks.  
4. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check finds a defect.  

**Note**: This skill is based on the single trajectory (R17) and cannot generalize beyond it. Unresolved cases (e.g., Check C/D) require further evidence.  

--- 

**Cited Trajectory**: R17 (steps 1–5).  
**Key Observations**:  
- Check A: Consistent (supplier tier = premium).  
- Check B: Consistent (entity IDs match).  
- Check E: Consistent (data access = anonymous).  
- Check F: Consistent (onsite service = true).  
- Checks C and D: Not inspected.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Review Applicability Rules

**Observations Establish:**  
- **Check A (Entity identity)** applies when the supplier's name matches the credential (reward 1, consistent finding).  
- **Check B (Account ownership)** applies when the account owner's entity ID does not match the applicant's (reward 1, account_owner_mismatch finding).  
- **Check C (Direct settlement documents)** applies when the document is valid (reward 1, consistent finding).  
- **Check E (Data processing terms)** applies when terms like purpose limitation, access control, and deletion are present (reward 1, consistent finding).  
- **Check D (Platform payment authorization)** is **not applicable** when the settlement_channel is **direct** (reward 0, consistent finding).  
- **Check F (Onsite staff credentials)** is **not applicable** when onsite_service is **false** (reward 0, consistent finding).  

**Untested Possibility vs. Ruled Out:**  
- **Check D** is ruled out for this application due to `settlement_channel = "direct"`, as the policy requires checks to depend on at most two attributes.  
- **Check F** is ruled out for this application due to `onsite_service = false`, as the policy mandates checks are based on attributes, not material defects.  

**Alternative Explanations:**  
- **Check D** might apply if the settlement_channel were "platform," but the current application uses "direct."  
- **Check F** might apply if onsite_service were true, but the current application specifies false.  

**Applicability Rules:**  
- **Check A**: Always applies (no attribute dependency).  
- **Check B**: Always applies (no attribute dependency).  
- **Check C**: Applies when `settlement_channel = "direct"` (confirmed by reward 1).  
- **Check E**: Applies when `data_access = "personal"` (confirmed by reward 1).  
- **Check D**: Applies when `settlement_channel = "platform"` (untested in this case).  
- **Check F**: Applies when `onsite_service = true` (untested in this case).  

**Procedure for Submission:**  
1. **Inspect all checks** (A-F) in any order.  
2. **Include only applicable checks** in the report (A, B, C, E for this application).  
3. **Use findings and evidence IDs** from successful inspections.  
4. **Decide "request_changes"** if any finding is defective (e.g., B's mismatch).  
5. **Submit the report** after inspecting all applicable checks, even if defects are found.  

**Cited Trajectory:**  
- **R19, step 1–6**: Confirmed applicability of A, B, C, E; ruled out D and F.  
- **R19, step 7**: Submitted report with checks A, B, E and decision "request_changes."  

**Unresolved Cases:**  
- **Check D** and **Check F** remain untested for this application but are applicable under different attribute conditions.  
- The policy’s fixed rules are confirmed for A, B, C, E, but D and F require further validation in other cases.
</trajectory_skill>