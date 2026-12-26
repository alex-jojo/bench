<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Trajectory R03**
**Trajectory ID:** R03  
**Application Attributes:**  
- `settlement_region`: domestic  
- `settlement_channel`: platform  
- `data_access`: anonymous  
- `onsite_service`: false  
- `supplier_tier`: premium  

---

#### **Check A: Entity identity**  
- **Observation:** Applied and rewarded `1` (finding: consistent).  
- **Attributes:** No public attributes directly relate to entity name verification.  
- **Unresolved Condition:** Cannot determine applicability rules from this single example. May require further data.  

---

#### **Check B: Account ownership**  
- **Observation:** Applied and rewarded `1` (finding: consistent).  
- **Attributes:**  
  - `settlement_region`: domestic  
  - `settlement_channel`: platform  
- **Inferred Rule:** Likely required when **`settlement_region` is domestic AND `settlement_channel` is platform**.  
- **Untested Possibility:** May also apply to other combinations (e.g., overseas + direct).  

---

#### **Check C: Direct settlement documents**  
- **Observation:** Applied and rewarded `0` (finding: consistent).  
- **Attributes:**  
  - `settlement_channel`: platform  
- **Inferred Rule:** **Not required** when `settlement_channel` is **platform**.  
- **Evidence Rules Out:** Applicability when `settlement_channel` is platform.  
- **Untested Possibility:** May apply if `settlement_channel` is **direct**.  

---

#### **Check D: Platform payment authorization**  
- **Observation:** Applied and rewarded `1` (finding: consistent).  
- **Attributes:**  
  - `settlement_channel`: platform  
- **Inferred Rule:** Required when **`settlement_channel` is platform**.  
- **Unresolved Condition:** No evidence for other `settlement_channel` values (e.g., direct).  

---

#### **Check E: Data processing terms**  
- **Observation:** Applied and rewarded `1` (finding: consistent).  
- **Attributes:**  
  - `data_access`: anonymous  
- **Inferred Rule:** Required when **`data_access` is not "none"** (i.e., anonymous or personal).  
- **Unresolved Condition:** No evidence for `data_access` = "none".  

---

#### **Check F: Onsite staff credentials**  
- **Observation:** Not inspected.  
- **Attributes:**  
  - `onsite_service`: false  
- **Inferred Rule:** **Not required** when `onsite_service` is **false**.  
- **Untested Possibility:** May apply if `onsite_service` is **true**.  

---

### **Procedure for Future Applications**
1. **Check A:** Always inspect, but no rule derived from this data.  
2. **Check B:** Apply if `settlement_region` = domestic **AND** `settlement_channel` = platform.  
3. **Check C:** Skip if `settlement_channel` = platform.  
4. **Check D:** Apply if `settlement_channel` = platform.  
5. **Check E:** Apply if `data_access` ≠ "none".  
6. **Check F:** Skip if `onsite_service` = false.  

**Decision Rule:**  
- **Approve** if all applicable checks are consistent.  
- **Request changes** if any defective finding is observed in applicable checks.  

**Note:** This skill is provisional. Further data is needed to confirm rules for Check A and Check F, and to test edge cases (e.g., `settlement_channel` = direct, `data_access` = none).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed from Trajectory R05)**

1. **Check A (Entity identity)**  
   - **Applicable**: When `settlement_region` is **overseas** and `settlement_channel` is **platform**.  
   - **Observation**: In R05, the check was applicable with these attributes.  
   - **Unresolved**: No other trajectories confirm this rule; could be a coincidence or part of a broader pattern.

2. **Check B (Account ownership)**  
   - **Applicable**: When `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R05, `data_access` was "anonymous," and the check was applicable.  
   - **Unresolved**: No evidence rules out this condition, but further testing is needed to confirm.

3. **Check E (Data processing terms)**  
   - **Applicable**: When `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R05, `data_access` was "anonymous," and the check was applicable.  
   - **Unresolved**: Could also depend on `supplier_tier` (e.g., premium), but no evidence supports this.

#### **Untested Checks (No Observations in R05)**  
- **Check C (Direct settlement documents)**: No inspection performed.  
- **Check D (Platform payment authorization)**: No inspection performed.  
- **Check F (Onsite staff credentials)**: `onsite_service` was **false**, but applicability is unknown.  

#### **Procedure for Future Applications**  
1. **Inspect Check A** if `settlement_region` is **overseas** and `settlement_channel` is **platform**.  
2. **Inspect Check B** if `data_access` is **not "none"**.  
3. **Inspect Check E** if `data_access` is **not "none"**.  
4. **Skip untested checks** (C, D, F) unless new evidence emerges.  
5. **Submit report** with findings and decide:  
   - **Approve** only if all applicable checks are **"consistent"**.  
   - **Request changes** if any applicable check is **defective** (e.g., "subject_identity_mismatch").  

#### **Notes**  
- **Unresolved Cases**: Rules for Check A, C, D, F are not confirmed. A single example cannot establish always/never rules.  
- **Evidence**: Rely on `evidence_id` from successful inspections (e.g., "V1" for Check A in R05).  
- **Budget**: Use ≤12 calls; prioritize checks with confirmed applicability.  

---  
**Cited Trajectory**: R05 (steps 1–4).  
**Unresolved Conditions**: Check A's dependency on `settlement_region` and `settlement_channel` is unverified; Check B and E's dependency on `data_access` is plausible but requires further testing.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R10)**

1. **Check A: Entity identity**  
   - **Observations**: Applied in this case (reward 1).  
   - **Rule**: Always required (no attributes explicitly determine applicability).  
   - **Unresolved**: No attributes are tied to this check; further data needed to confirm if it is universally required.

2. **Check B: Account ownership**  
   - **Observations**: Applied (reward 1).  
   - **Rule**: Likely required when **data_access** is **personal** (as in this case).  
   - **Unresolved**: Not tested for other **data_access** values (e.g., anonymous, none). May also depend on **supplier_tier**.

3. **Check C: Direct settlement documents**  
   - **Observations**: Not inspected.  
   - **Unresolved**: No evidence to determine conditions. Possibly required for **settlement_channel = direct**.

4. **Check D: Platform payment authorization**  
   - **Observations**: Applied (reward 1).  
   - **Rule**: Required when **settlement_channel = platform** (as in this case).  
   - **Evidence Rules Out**: Not required for **settlement_channel = direct**.

5. **Check E: Data processing terms**  
   - **Observations**: Applied (reward 1).  
   - **Rule**: Required when **data_access = personal** (as in this case).  
   - **Unresolved**: Not tested for **data_access = anonymous** or **none**.

6. **Check F: Onsite staff credentials**  
   - **Observations**: Not inspected.  
   - **Unresolved**: No evidence. Possibly required when **onsite_service = true**.

---

#### **Procedure for Applying Rules**

1. **Identify Attributes**: For the current application, note **settlement_region**, **settlement_channel**, **data_access**, **onsite_service**, and **supplier_tier**.
2. **Select Checks**:  
   - Always apply **Check A**.  
   - Apply **Check D** if **settlement_channel = platform**.  
   - Apply **Check E** if **data_access = personal**.  
   - Apply **Check B** if **data_access = personal** (provisional).  
   - Skip **Check C** and **F** unless **settlement_channel = direct** or **onsite_service = true**, respectively.  
3. **Inspect and Report**: Use `inspect` for each applicable check. Submit a report with findings and evidence IDs. If any finding is defective (e.g., **Check A** mismatch), use `request_changes`.  

---

#### **Key Limitations**
- **Check B** and **Check E** may share conditions (e.g., **data_access = personal**), but this requires further testing.  
- **Check C** and **F** are untested in this trajectory; their rules remain unresolved.  
- A single example cannot confirm universal rules (e.g., **Check D** may have exceptions).  

**Cited Trajectory**: R10 (steps 1–5).  
**Evidence**: Check D applied for **settlement_channel = platform**; Check E applied for **data_access = personal**.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Based on the observations from trajectory **R14**, the following provisional rules apply for each check:

---

#### **Check A: Entity Identity**  
- **Applicable when:**  
  - **Supplier_tier is premium** (observed in this case).  
- **Observation:**  
  - Inspected with reward **1**, indicating the check applies.  
  - Finding: `subject_identity_mismatch` (defective material, but applicability confirmed).  
- **Unresolved:**  
  - No other attributes (e.g., `supplier_name`, `credential_name`) are explicitly tied to this check. Further data is needed to confirm if `supplier_tier` is the sole condition or if other attributes (e.g., `data_access`) interact.

---

#### **Check B: Account Ownership**  
- **Applicable when:**  
  - **Data_access is personal** (observed in this case).  
- **Observation:**  
  - Inspected with reward **1**, confirming applicability.  
  - Finding: `consistent` (valid material).  
- **Unresolved:**  
  - No explicit link to other attributes (e.g., `settlement_region`, `supplier_tier`). Requires more trajectories to confirm if `data_access` is the sole condition.

---

#### **Check C: Direct Settlement Documents**  
- **Applicable when:**  
  - **Settlement_channel is direct** (observed in this case).  
- **Observation:**  
  - Inspected with reward **0**, indicating the check **does not apply** here.  
  - Contradiction: Despite `settlement_channel` being direct, the check was deemed inapplicable.  
- **Unresolved:**  
  - No clear rule for this check. May require interaction with other attributes (e.g., `data_access`) or be context-dependent. Further data is needed.

---

#### **Check D: Platform Payment Authorization**  
- **Applicable when:**  
  - **Settlement_channel is platform** (not observed in this case).  
- **Observation:**  
  - Inspected with reward **0**, confirming inapplicability.  
  - Settlement_channel is `direct`, so this check is not required.  

---

#### **Check E: Data Processing Terms**  
- **Applicable when:**  
  - **Data_access is personal** (observed in this case).  
- **Observation:**  
  - Inspected with reward **1**, confirming applicability.  
  - Finding: `consistent` (valid material).  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicable when:**  
  - **Onsite_service is true** (observed in this case).  
- **Observation:**  
  - Inspected with reward **1**, confirming applicability.  
  - Finding: `consistent` (valid material).  

---

### **Procedure for Applying Rules**
1. **Identify public attributes** (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) from the application.  
2. **Apply checks based on the rules above:**  
   - **Always inspect** checks **E** (if `data_access` is personal) and **F** (if `onsite_service` is true).  
   - **Inspect D** only if `settlement_channel` is `platform`.  
   - **Inspect A** and **B** with caution:  
     - **A** if `supplier_tier` is `premium` (provisional).  
     - **B** if `data_access` is `personal` (provisional).  
   - **Avoid C** unless further evidence confirms its conditions.  
3. **Submit report** with findings, evidence IDs, and decision:  
   - Use `request_changes` if any applicable check has a defective finding (e.g., `subject_identity_mismatch` for **A**).  
   - Use `approve` if all applicable checks are `consistent`.  

---

### **Unresolved Cases**  
- **Check A** and **B** depend on unclear attributes (`supplier_tier` vs. others).  
- **Check C**’s applicability is contradicted by its reward in this trajectory.  
- No evidence for interactions between attributes (e.g., `data_access` + `settlement_channel`).  

**Note:** This skill is provisional. Additional trajectories are required to confirm rules for **A**, **B**, and **C**.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed Conditions)**

1. **Check E (Data Processing Terms)**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** In trajectory `R18`, `data_access` was `personal`, and the check was marked applicable (reward=1).  
   - **Unresolved:** No evidence for other `data_access` values (e.g., `anonymous` or `none`).

2. **Check D (Platform Payment Authorization)**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** In `R18`, `settlement_channel` was `direct`, and the check was **not** applicable (reward=0).  
   - **Unresolved:** No evidence for `settlement_channel` = `platform`.

3. **Check A (Entity Identity)**  
   - **Applies when:** `supplier_tier` is **standard**.  
   - **Observation:** In `R18`, `supplier_tier` was `standard`, and the check was applicable (reward=1).  
   - **Unresolved:** No evidence for `supplier_tier` = `premium`.

4. **Check B (Account Ownership)**  
   - **Applies when:** `account_owner_entity_id` matches `applicant_entity_id` (material fact, not attribute).  
   - **Observation:** In `R18`, the check was applicable (reward=1).  
   - **Unresolved:** No attribute-based rule inferred (requires more data).

5. **Check C (Direct Settlement Documents)**  
   - **Applies when:** `settlement_region` = **overseas** and `settlement_channel` = **direct**.  
   - **Observation:** In `R18`, both were true, but the check was **not** applicable (reward=0).  
   - **Unresolved:** Contradicts hypothesis; requires further data.

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` = **true**.  
   - **Observation:** In `R18`, `onsite_service` was `true`, but the check was **not** applicable (reward=0).  
   - **Unresolved:** Contradicts hypothesis; requires further data.

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attribute conditions:**  
   - Use `inspect` for **Check E** if `data_access` = `personal`.  
   - Use `inspect` for **Check D** if `settlement_channel` = `platform`.  
   - Use `inspect` for **Check A** if `supplier_tier` = `standard`.  

2. **Handle unresolved checks:**  
   - For **Check B, C, F**, defer to material facts or additional data.  
   - If no rule is confirmed, skip the check (uninspected) unless material facts suggest applicability.  

3. **Submit Report:**  
   - Include only checks with confirmed applicability (e.g., **E** in `R18`).  
   - If any applicable check has a **defective finding** (e.g., missing terms in **E**), use `request_changes`.  
   - Otherwise, approve.

---

#### **Key Notes**  
- **Single example limits conclusions:** Rules for **B, C, F** remain untested.  
- **Data_access = personal** is a confirmed trigger for **Check E**.  
- **Settlement_channel = direct** does **not** confirm **Check C** applicability (contradicts hypothesis).  
- **Supplier_tier = standard** may trigger **Check A**, but this requires validation with other tiers.  

Cite: Trajectory `R18` (step rewards and material facts).
</trajectory_skill>