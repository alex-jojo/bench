<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Inferred from Trajectory R04)**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R04, `settlement_channel` was "direct", and the check returned reward `1`.  
   - **Evidence**: Trajectory R04, step 4: `settlement_channel: direct` → check C applied.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R04, `data_access` was "personal", and the check returned reward `1`.  
   - **Evidence**: Trajectory R04, step 3: `data_access: personal` → check E applied.

3. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R04, `settlement_channel` was "direct", and the check returned reward `0`.  
   - **Evidence**: Trajectory R04, step 6: `settlement_channel: direct` → check D did not apply.

4. **Check F (Onsite staff credentials)**  
   - **Unresolved condition**:  
     - **Observation**: In R04, `onsite_service` was `true`, but the check returned reward `0`.  
     - **Possibility 1**: May apply if `onsite_service == true AND supplier_tier == "premium"` (untested).  
     - **Possibility 2**: May not apply if `supplier_tier == "standard"` (as in R04).  
   - **Evidence**: Trajectory R04, step 1: `onsite_service: true`, `supplier_tier: standard` → check F did not apply.

5. **Check A (Entity identity)**  
   - **Unresolved condition**:  
     - **Observation**: In R04, check A returned reward `1`, but no attributes directly linked (e.g., `supplier_name` matched credential, but this is material, not attributes).  
     - **Possibility**: May apply if `data_access == "personal"` or `onsite_service == true` (untested).  
   - **Evidence**: Trajectory R04, step 5: check A applied, but attributes alone cannot confirm a rule.

6. **Check B (Account ownership)**  
   - **Unresolved condition**:  
     - **Observation**: In R04, check B returned reward `1`, but no attributes clearly linked (e.g., `applicant_entity_id` matched `account_owner_entity_id`, which is material).  
     - **Possibility**: May apply if `supplier_tier == "premium"` or `data_access == "personal"` (untested).  
   - **Evidence**: Trajectory R04, step 2: check B applied, but attributes alone cannot confirm a rule.

---

#### **Procedure for Applying Rules**

1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Apply checks based on inferred rules**:  
   - **Check C**: If `settlement_channel == "direct"`, inspect.  
   - **Check E**: If `data_access == "personal"`, inspect.  
   - **Check D**: If `settlement_channel == "platform"`, inspect.  
   - **Check F**: If `onsite_service == true AND supplier_tier == "premium"`, inspect (untested; may require further validation).  
   - **Check A and B**: No clear attribute-based rule yet; may require additional data or material checks.

3. **Submit report**:  
   - Include only checks that applied (e.g., C, E in R04).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a defective finding, decide `request_changes`; otherwise, `approve`.

---

#### **Unresolved Cases**  
- **Check A and B**: No attribute-based rule confirmed; require more examples.  
- **Check F**: Unclear if `supplier_tier` or other attributes influence applicability.  

**Cite**: Trajectory R04 (steps 1–7) for observed conditions and rewards.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R09)**

1. **Check C: Direct settlement documents**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R09, `settlement_channel` was "direct", and the check was applied with reward 1. No counterexamples exist in this data.  
   - **Unresolved**: Whether this rule holds for all applications with `settlement_channel: direct` (e.g., overseas settlements with direct channels).  

2. **Check E: Data processing terms**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R09, `data_access` was "personal", and the check was applied with reward 1.  
   - **Unresolved**: Whether this rule holds for `data_access: anonymous` or `none` (no evidence in this data).  

3. **Check B: Account ownership**  
   - **Applies when**: `data_access` is **personal** (tentative).  
   - **Observation**: In R09, `data_access` was "personal", and the check was applied with reward 1.  
   - **Unresolved**: No other attributes (e.g., `onsite_service`, `supplier_tier`) were tested for this check.  

4. **Check A: Entity identity**  
   - **Applies when**: Always required?  
   - **Observation**: Applied in R09 with reward 1, but no attributes were explicitly tied to its applicability.  
   - **Unresolved**: No evidence to confirm dependency on attributes (e.g., `supplier_name` or `supplier_tier`).  

5. **Check D: Platform payment authorization**  
   - **Unresolved**: Not inspected in R09. No evidence to infer applicability rules.  

6. **Check F: Onsite staff credentials**  
   - **Unresolved**: Not inspected in R09. No evidence to infer applicability rules.  

---

### **Procedure for Applying Rules**  
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Apply checks based on observed rules**:  
   - **Check C**: If `settlement_channel` is "direct", inspect.  
   - **Check E**: If `data_access` is "personal", inspect.  
   - **Check B**: If `data_access` is "personal", inspect (tentative).  
   - **Check A**: Inspect unconditionally (tentative).  

3. **Submit report**:  
   - Include only checks with reward 1 (applicable).  
   - Use findings and evidence IDs from inspections.  
   - If any check has a defective finding (e.g., `account_owner_mismatch`), submit `request_changes`.  

---

### **Notes**  
- **Unresolved conditions**: Rules for checks **A, B, D, F** require additional data.  
- **No assumptions**: A single example (R09) does not confirm universal rules.  
- **Evidence**: Trajectory R09 (steps 1–5) confirms checks C and E under observed conditions.  

**Cite**: Trajectory R09 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules from Observed Trajectory R14**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Evidence**: In trajectory R14, the application had `settlement_channel: direct`, and the first inspection of Check C returned **reward 1** (indicating applicability). No other attributes (e.g., `data_access`, `supplier_tier`) were linked to this check in this case.  
   - **Unresolved**: Whether other attributes (e.g., `settlement_region`) influence this check’s applicability is untested.

2. **Checks A (Entity identity) and B (Account ownership)**  
   - **Observed applicability**: Both checks were applied in R14 and returned **reward 1**, but no attributes were explicitly tied to their applicability in this case.  
   - **Unresolved**: The policy for these checks is unclear. They may be **always required** (e.g., universal identity/ownership verification), but this cannot be confirmed with the current data. Alternative explanations (e.g., dependency on `data_access` or `supplier_tier`) are preserved.

3. **Checks D (Platform payment authorization), E (Data processing terms), F (Onsite staff credentials)**  
   - **No evidence of applicability** in R14.  
   - **Unresolved**:  
     - Check D may apply when `settlement_channel` is **platform** (opposite of C).  
     - Check E might depend on `data_access: personal` (untested here).  
     - Check F may apply when `onsite_service: true` (untested in this case, as the check was not inspected).

---

#### **Procedure for Applying Rules**
1. **Inspect Check C** if `settlement_channel` is **direct**.  
   - Use `inspect(application_id, "C")` to verify documents.  
   - Include in the report if `finding` is **consistent** or **defective** (material defects still require reporting).  

2. **Inspect Checks A and B** unconditionally (based on R14’s observed applicability).  
   - Use `inspect(application_id, "A")` and `inspect(application_id, "B")`.  
   - Include in the report if findings are **consistent** or **defective**.  

3. **Inspect other checks (D, E, F)** only if their attributes match hypothesized conditions (e.g., `settlement_channel: platform`, `data_access: personal`, `onsite_service: true`).  
   - These conditions are **unconfirmed** and require further testing.  

4. **Submit Report**  
   - Include all applicable checks (A, B, C) with their findings and evidence IDs.  
   - Use `submit_report(application_id, report)` with `decision: approve` if all findings are **consistent**; otherwise, `decision: request_changes`.  

---

#### **Unresolved Cases**
- **Checks A and B**: No attribute dependency is confirmed. Could be universal or conditional on untested attributes.  
- **Checks D, E, F**: No evidence of applicability in R14. Hypotheses (e.g., `settlement_channel`, `data_access`, `onsite_service`) are speculative.  
- **Material defects**: A defective material (e.g., invalid document) can still earn a **reward 1** for applicability.  

**Cite**: Trajectory R14 (steps 1–4) confirms Check C’s dependency on `settlement_channel: direct`. Other rules require further testing.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R17**

1. **Check A (Entity identity)**  
   - **Observations**: Applied in this case (reward 1), with applicant name matching credential name.  
   - **Rule**: **Unresolved**. No clear dependency on public attributes (name is not an attribute). May apply universally or require further data.  
   - **Evidence**: Trajectory R17, step 5 (reward 1).

2. **Check B (Account ownership)**  
   - **Observations**: Applied (reward 1). Applicant and account owner entity IDs matched.  
   - **Rule**: **Unresolved**. No explicit attribute link (entity IDs are not public attributes). May depend on supplier_tier (premium here), but insufficient data.  
   - **Evidence**: Trajectory R17, step 2 (reward 1).

3. **Check C (Direct settlement documents)**  
   - **Observations**: Applied (reward 1). Settlement_channel was **direct**.  
   - **Rule**: **Applies when `settlement_channel` is `direct`**.  
   - **Evidence**: Trajectory R17, step 3 (reward 1).

4. **Check D (Platform payment authorization)**  
   - **Observations**: Did not apply (reward 0). Settlement_channel was **direct**, not `platform`.  
   - **Rule**: **Applies when `settlement_channel` is `platform`**.  
   - **Evidence**: Trajectory R17, step 1 (reward 0).

5. **Check E (Data processing terms)**  
   - **Observations**: Applied (reward 1). `data_access` was **personal**.  
   - **Rule**: **Applies when `data_access` is `personal`**.  
   - **Evidence**: Trajectory R17, step 4 (reward 1).

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Did not apply (reward 0). `onsite_service` was **false**.  
   - **Rule**: **Applies when `onsite_service` is `true`**.  
   - **Evidence**: Trajectory R17, step 6 (reward 0).

---

#### **Procedure for Applying Rules**

1. **Identify public attributes** of the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Select applicable checks** based on rules:  
   - **Check C**: If `settlement_channel` is `direct`.  
   - **Check D**: If `settlement_channel` is `platform`.  
   - **Check E**: If `data_access` is `personal`.  
   - **Check F**: If `onsite_service` is `true`.  
   - **Check A and B**: **Unresolved**; require additional data or explicit policy clarification.

3. **Inspect and report** only applicable checks.  
   - Use findings and evidence IDs from successful inspections.  
   - Submit `approve` if all applicable checks are consistent; otherwise, `request_changes`.

---

#### **Unresolved Cases**

- **Check A and B**: No clear dependency on public attributes. Need more trajectories to confirm rules.  
- **Check B**: Potential link to `supplier_tier` (premium in this case), but unverified.  

#### **Final Note**  
This skill is provisional. Re-evaluate with additional trajectories to resolve ambiguities in Check A and B.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R20)**

1. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R20, `settlement_channel` was "direct", and the check was applied successfully.  
   - **Evidence**: `observation.reward = 1` for check C in step 3.

2. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R20, `onsite_service` was "true", and the check was applied successfully.  
   - **Evidence**: `observation.reward = 1` for check F in step 1.

3. **Check A (Entity Identity)**  
   - **Unresolved condition**: The check was applied, but no direct attribute link is evident (e.g., `supplier_name` matches credential name).  
   - **Observation**: Check A was applied successfully in step 2, but its dependency on attributes (e.g., `supplier_name`, `data_access`, or `supplier_tier`) is unclear.  
   - **Untested possibility**: May depend on `supplier_name` or `data_access` (e.g., non-"none" access).  

4. **Check B (Account Ownership)**  
   - **Unresolved condition**: Applied successfully, but no clear attribute dependency (e.g., `supplier_tier` or `account_owner_entity_id`).  
   - **Observation**: Check B was applied in step 4, but the rule for its applicability is indeterminate.  

5. **Check D (Platform Payment Authorization)**  
   - **Untested possibility**: Likely applies when `settlement_channel` is **platform** (not tested in this trajectory).  
   - **Observation**: Not applied in R20, as `settlement_channel` was "direct".  

6. **Check E (Data Processing Terms)**  
   - **Untested possibility**: May apply when `data_access` is **personal** (not tested in this trajectory).  
   - **Observation**: Not applied in R20, as `data_access` was "anonymous".  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `inspect(P1, C)` if `settlement_channel` is "direct".  
   - Use `inspect(P1, F)` if `onsite_service` is "true".  
   - For checks A, B, D, E, inspect if unresolved conditions match (e.g., test D when `settlement_channel` is "platform").  

2. **Submit report**:  
   - Include only checks with `observation.reward = 1` (e.g., C, F in R20).  
   - Use `submit_report` with findings and evidence IDs from successful inspections.  
   - Decision: "approve" if all applicable checks are consistent; "request_changes" if any defective findings are found.  

---

#### **Unresolved Cases**  
- **Check A and B**: No clear attribute dependency inferred from this trajectory. Further data is needed to determine their rules.  
- **Check D and E**: Not tested here; their applicability depends on unobserved conditions (e.g., `settlement_channel` = "platform", `data_access` = "personal").  

**Cite**: Trajectory R20 (steps 1–5), `observation.reward = 1` for checks C and F.
</trajectory_skill>