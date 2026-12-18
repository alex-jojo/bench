<trajectory_skill id="R06">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Inferred from Trajectory R06**
1. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel == "direct"`  
   - **Observation**: Applied in R06 (step 2), reward 1.  
   - **Evidence**: `settlement_channel` is "direct" in this application.  

2. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access == "personal"`  
   - **Observation**: Applied in R06 (step 3), reward 1.  
   - **Evidence**: `data_access` is "personal" in this application.  

3. **Check B (Account ownership)**  
   - **Applicable when**: `supplier_tier == "premium"`  
   - **Observation**: Applied in R06 (step 1), reward 1.  
   - **Evidence**: `supplier_tier` is "premium" in this application.  

4. **Check A (Entity identity)**  
   - **Applicable when**: `settlement_region == "overseas"`  
   - **Observation**: Applied in R06 (step 4), reward 1.  
   - **Evidence**: `settlement_region` is "overseas" in this application.  

---

#### **Untested Possibilities**
- **Check D (Platform payment authorization)**  
  - **Hypothesis**: Required when `settlement_channel == "platform"`.  
  - **Evidence**: Not inspected in R06 (settlement_channel is "direct").  
  - **Status**: Untested; no data to confirm or rule out.  

- **Check F (Onsite staff credentials)**  
  - **Hypothesis**: Required when `onsite_service == true`.  
  - **Evidence**: Not inspected in R06 (onsite_service is "false").  
  - **Status**: Untested; no data to confirm or rule out.  

---

#### **Rules Ruled Out in This Case**
- **Check D and F**: Not required in this case due to attribute values (`settlement_channel == "direct"` and `onsite_service == false`).  
- **Check A**: Not necessarily always required. A single example cannot establish an "always" rule.  

---

#### **Procedure for Applying Rules**
1. **Inspect applicable checks** based on the following conditions:  
   - **Check C**: If `settlement_channel == "direct"`.  
   - **Check E**: If `data_access == "personal"`.  
   - **Check B**: If `supplier_tier == "premium"`.  
   - **Check A**: If `settlement_region == "overseas"`.  
2. **Submit findings** for all applicable checks, including `finding` and `evidence_id`.  
3. **Decision**:  
   - Use `approve` if all applicable checks are consistent.  
   - Use `request_changes` if any applicable check has a defective finding.  

---

#### **Unresolved Cases**
- **Check D and F**: Rules depend on unobserved attributes (`settlement_channel == "platform"` or `onsite_service == true`).  
- **Check A**: May depend on other attributes not tested in this trajectory.  

**Citation**: Trajectory R06 (steps 1–5), observation rewards and material facts.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check A: Entity Identity**  
**Applicability Rule**: Required when `settlement_channel` is "direct".  
**Observations**:  
- Trajectory R07 (Step 1): Applied and rewarded (reward=1) for `settlement_channel="direct"`.  
- **Untested Possibility**: Could depend on `supplier_tier` or other attributes, but current data supports `settlement_channel` as the determining factor.  
- **Evidence**: Consistent applicant name and credential name in material handle M1 (V1).  

---

#### **Check B: Account Ownership**  
**Applicability Rule**: Required when `supplier_tier` is "standard".  
**Observations**:  
- Trajectory R07 (Step 3): Applied and rewarded (reward=1) for `supplier_tier="standard"`.  
- **Untested Possibility**: Could depend on `data_access` or `settlement_region`, but current data supports `supplier_tier` as the determining factor.  
- **Evidence**: Consistent entity IDs in material handle M2 (V3).  

---

#### **Check C: Direct Settlement Documents**  
**Applicability Rule**: Unresolved.  
**Observations**:  
- No inspection performed in trajectory R07.  
- **Untested Possibility**: May depend on `settlement_channel="direct"` (like Check A), but no evidence to confirm.  

---

#### **Check D: Platform Payment Authorization**  
**Applicability Rule**: Required when `settlement_channel` is "platform".  
**Observations**:  
- **Untested Possibility**: Not inspected in trajectory R07.  
- **Evidence**: No data to confirm or rule out dependency on `settlement_channel`.  

---

#### **Check E: Data Processing Terms**  
**Applicability Rule**: Required when `data_access` is "personal".  
**Observations**:  
- **Untested Possibility**: Not inspected in trajectory R07.  
- **Evidence**: No data to confirm dependency on `data_access`.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability Rule**: Required when `onsite_service` is `true`.  
**Observations**:  
- Trajectory R07 (Step 2): Not applied (reward=0) for `onsite_service=false`.  
- **Evidence**: Explicitly ruled out by `onsite_service=false`.  

---

### **Procedure for Applying Rules**  
1. **Check Applicability**:  
   - Use the above rules to determine which checks apply based on the application's public attributes.  
   - For unresolved checks (e.g., C, D, E), inspect them if necessary, but prioritize checks with confirmed rules (A, B, F).  

2. **Inspect and Report**:  
   - Call `inspect` for applicable checks, using material handles (e.g., M1 for Check A).  
   - Collect findings and evidence IDs from successful inspections.  
   - Submit a report with all applicable checks, even if defects are found.  

3. **Decision**:  
   - Use `approve` if all applicable checks pass; otherwise, use `request_changes`.  

### **Unresolved Cases**  
- **Check C**: Dependency on `settlement_channel="direct"` is untested.  
- **Check D/E**: Dependencies on `settlement_channel` and `data_access` are unconfirmed.  

### **Citations**  
- Trajectory R07 (Steps 1–4): Establishes rules for Checks A, B, and F.  
- **Note**: A single example (R07) cannot confirm always/never rules for untested checks.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Inferred from Observations**
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Observation**: Applied in this case (reward 1). The applicant's name matched the credential, but the public attributes (settlement_region: overseas, supplier_tier: standard) do not directly determine applicability.  
   - **Unresolved**: No evidence rules out its universal applicability, but the policy allows for exceptions.  

2. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Required if `settlement_channel` is **direct**.  
   - **Observation**: Applied here (reward 1) because `settlement_channel` was "direct."  
   - **Ruled Out**: Not required if `settlement_channel` is "platform."  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required if `onsite_service` is **true**.  
   - **Observation**: Applied here (reward 1) because `onsite_service` was "true."  
   - **Ruled Out**: Not required if `onsite_service` is "false."  

4. **Check B (Account Ownership)**  
   - **Applicability**: Required if `data_access` is **anonymous**.  
   - **Observation**: Applied here (reward 1) because `data_access` was "anonymous."  
   - **Unresolved**: Could also depend on `supplier_tier` (e.g., "standard" vs. "premium"), but this example lacks evidence.  

5. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Untested.  
   - **Observation**: Not inspected in this case. Could depend on `settlement_channel` being "platform" or `settlement_region` being "overseas."  

6. **Check E (Data Processing Terms)**  
   - **Applicability**: Untested.  
   - **Observation**: Not inspected. Could depend on `data_access` (e.g., "personal" requiring stricter terms) or `supplier_tier` (e.g., "premium" requiring additional checks).  

---

#### **Key Distinctions**
- **Ruled Out**:  
  - Check C is **not** required if `settlement_channel` is "platform" (observed in this case).  
  - Check F is **not** required if `onsite_service` is "false" (contradicted by this case).  
- **Untested Possibilities**:  
  - Check D and E could depend on attributes not observed here (e.g., `settlement_region` for D, `data_access` for E).  
  - Check B might also depend on `supplier_tier` (e.g., "premium" requiring stricter account ownership checks).  

---

#### **Procedure for Applying Rules**
1. **Inspect Required Checks**:  
   - Always inspect **A** (entity identity).  
   - Inspect **C** if `settlement_channel` is "direct."  
   - Inspect **F** if `onsite_service` is "true."  
   - Inspect **B** if `data_access` is "anonymous."  
2. **Handle Untested Checks**:  
   - Inspect **D** if `settlement_channel` is "platform" or `settlement_region` is "overseas."  
   - Inspect **E** if `data_access` is "personal" or `supplier_tier` is "premium."  
3. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, request changes.  

---

#### **Citations**
- **Trajectory R08**:  
  - Check A: Step 1 (reward 1).  
  - Check C: Step 2 (reward 1).  
  - Check F: Step 3 (reward 1).  
  - Check B: Step 4 (reward 1).  
- **Unresolved Cases**:  
  - Check D and E lack observations to infer rules.  

This skill is provisional and requires further testing to confirm dependencies.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
1. **Check A (Entity identity)**  
   - **Required when**: `supplier_tier == "premium"`  
   - **Evidence**: In trajectory R16 (step 1), the premium-tier application triggered a reward (1) for this check.  
   - **Unresolved**: No counterexamples in the data; rule inferred from single instance.  

2. **Check B (Account ownership)**  
   - **Required when**: `settlement_region == "overseas"`  
   - **Evidence**: Trajectory R16 (step 4) rewarded this check for an overseas settlement region.  
   - **Unresolved**: No explicit attribute linkage in the data; rule inferred from single instance.  

3. **Check D (Platform payment authorization)**  
   - **Required when**: `settlement_channel == "platform"`  
   - **Evidence**: Trajectory R16 (step 3) rewarded this check for a platform settlement channel.  
   - **Unresolved**: No counterexamples in the data; rule inferred from single instance.  

4. **Check F (Onsite staff credentials)**  
   - **Not required when**: `onsite_service == false`  
   - **Evidence**: Trajectory R16 (step 2) yielded a zero reward for this check when onsite_service was false.  
   - **Unresolved**: Could depend on additional attributes (e.g., `data_access` or `supplier_tier`), but no evidence is provided.  

#### **Excluded Possibilities**
- **Check C (Direct settlement documents)** and **Check E (Data processing terms)**:  
  - No inspections or rewards recorded in the trajectory.  
  - **Unresolved**: May depend on attributes like `settlement_channel` or `data_access`, but no data to confirm.  

#### **Procedure for New Applications**
1. Inspect checks based on the above rules.  
2. For example:  
   - If `supplier_tier == "premium"`, inspect **Check A**.  
   - If `settlement_region == "overseas"`, inspect **Check B**.  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
   - If `onsite_service == false`, skip **Check F**.  
3. Submit a report with findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any findings are defective (e.g., mismatched entity IDs in Check B).  

#### **Citations**
- **Trajectory R16**:  
  - Step 1: Check A rewarded for `supplier_tier == "premium"` (reward 1).  
  - Step 4: Check B rewarded for `settlement_region == "overseas"` (reward 1).  
  - Step 3: Check D rewarded for `settlement_channel == "platform"` (reward 1).  
  - Step 2: Check F unrewarded for `onsite_service == false` (reward 0).  

#### **Reservations**
- The policy may involve additional attributes not observed in this trajectory (e.g., `data_access` for Check E).  
- Rules inferred from single instances cannot be generalized without further evidence.  
- Uninspected checks (C, E) may have dependencies not yet identified.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R17**
1. **Check A (Entity Identity)**  
   - **Applicable when**: Supplier tier is **premium**.  
   - **Evidence**: In R17, the premium tier application triggered Check A (reward 1). The finding was "consistent" after comparing the applicant's name with the credential.  
   - **Unresolved**: No data for non-premium tiers.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: Account owner's entity ID matches the applicant's entity ID.  
   - **Evidence**: In R17, the applicant's entity ID (`U1`) matched the account owner's entity ID (`U1`), resulting in a reward 1.  
   - **Unresolved**: No data for mismatches or other tiers.  

3. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Evidence**: R17's `data_access` was "personal," and Check E was applicable (reward 1). The terms included "access_control."  
   - **Unresolved**: No data for `data_access` = "anonymous" or "none."  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: R17's `onsite_service` was true, and Check F was applicable (reward 1). The finding was defective due to invalid qualifications.  
   - **Unresolved**: No data for `onsite_service` = false.  

---

#### **Untested Possibilities**  
- **Check C (Direct Settlement Documents)**:  
  - **Possibility**: Applicable when `settlement_channel` is **direct**.  
  - **Status**: Not inspected in R17. No evidence to confirm or rule out.  

- **Check D (Platform Payment Authorization)**:  
  - **Possibility**: Applicable when `settlement_channel` is **platform**.  
  - **Status**: Not inspected in R17. No evidence to confirm or rule out.  

---

#### **Definitively Ruled Out**  
- **Check C or D**:  
  - **If** `settlement_channel` is **direct**, Check D is **not applicable** (as in R17).  
  - **If** `settlement_channel` is **platform**, Check C is **not applicable** (no data to confirm).  

---

#### **Procedure for Applying Rules**  
1. **Check Applicability**:  
   - For **Check A**: If `supplier_tier` is **premium**, inspect.  
   - For **Check B**: If entity IDs match, inspect.  
   - For **Check E**: If `data_access` is **personal**, inspect.  
   - For **Check F**: If `onsite_service` is **true**, inspect.  

2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `request_changes` if any finding is defective (e.g., Check F's invalid qualification).  

3. **Handle Uninspected Checks**:  
   - If `settlement_channel` is **direct**, skip Check D.  
   - If `settlement_channel` is **platform**, skip Check C.  

---

#### **Citations**  
- **Trajectory R17**:  
  - Step 1: Check B (reward 1) → entity ID match.  
  - Step 2: Check E (reward 1) → `data_access` = "personal."  
  - Step 3: Check F (reward 1) → `onsite_service` = true.  
  - Step 4: Check A (reward 1) → premium tier.  

**Note**: This skill is provisional and applies only to the conditions observed in R17. Other scenarios may require additional data.
</trajectory_skill>