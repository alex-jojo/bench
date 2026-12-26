<trajectory_skill id="R01">


### Provisional Skill:  
**Include the access slot section (section c) when `normally_remote` is true.**

#### Observations:  
- In trajectory **R01**, `normally_remote` was **true**, and the reference included an `access_slot` value. However, the draft omitted this section, contributing to the **task_success = false**.  
- The draft included sections **a**, **b**, and **e** (position/start date, contact info, relocation details), but **no section for access slot** (section c). This omission likely caused the failure, as the policy requires sections based on attributes like `normally_remote`.  

#### Inclusion vs. Exclusion:  
- **Included**: Sections **a**, **b**, and **e** were correctly appended with accurate fields (rewarded steps).  
- **Excluded**: Section **c** (access slot) was missing despite `normally_remote = true`. This suggests it is **required** under this condition.  
- **Unresolved**: Whether other sections (e.g., benefits, training) are required in this case remains untested, as the draft did not attempt them.  

#### Unresolved Alternatives:  
- The failure might also stem from missing sections related to **relocation support** (though section **e** was included) or **benefits** (`benefit_name` in reference). However, the **access slot omission** is the most directly supported by the evidence.  

#### Policy Implication:  
This case establishes that `normally_remote = true` **requires** the access slot section. Other conditions (e.g., `cross_city_move`, `support_requested`) do not override this rule here. Further data is needed to confirm if this rule holds universally.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Referral Code Section Inclusion

**Observations from Trajectory R02:**
- The `referral_code` section (ID: x) was written with correct field values (`REF-3410`), but the step reward was **0**, indicating it was **not required** in this case.
- The task failed (`task_success: false`), despite all other sections (a, b, d, e, f) being correctly written and rewarded.

**Rule Application:**
- **Excluded Case:** The `referral_code` section is **not required** when `normally_remote` is **true** (as in this case). This is inferred from the reward of 0 for including it, despite correct data.
- **Unresolved Alternative:** The policy might require `referral_code` under other conditions (e.g., if `support_requested` is true or `cross_city_move` is true). This case does not rule out such possibilities.

**Evidence:**
- Trajectory R02: `normally_remote: true` and `referral_code` section was written but unrewarded (`reward: 0`).
- Task failure despite correct inclusion of other sections suggests missing or incorrect sections, but no evidence directly links `referral_code` to the failure.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**
- **Section `a` (Position & Start Date):** Always included regardless of attributes.  
  *Evidence:* Present in all successful drafts, including this episode (R03).  
- **Section `b` (Contact Info):** Always included.  
  *Evidence:* Consistently written in successful episodes (R03).  
- **Section `c` (Training Details):** Required if `cohort_training` is **true**.  
  *Evidence:* Included in R03 where `cohort_training: true`.  
- **Section `e` (Relocation Info):** Required if `cross_city_move` is **true**.  
  *Evidence:* Included in R03 where `cross_city_move: true`.  

**Unresolved Alternatives:**
- **Section `f` (Access Slot):** Inclusion is untested.  
  *Observation:* Present in R03, but no attribute directly maps to its inclusion (e.g., `company_equipment` is false here). No evidence links it to any attribute.  
- **Section `d` (Equipment):** Likely excluded when `company_equipment` is false.  
  *Evidence:* Not written in R03, where `company_equipment: false`.  

**Excluded Possibilities:**
- Sections unrelated to `cohort_training`, `cross_city_move`, or mandatory fields (e.g., `d`, `g`) are not required here.  
  *Evidence:* No reward or inclusion in R03 for sections not tied to observed attributes.  

**Applicability:**  
This skill applies to episodes where `cohort_training` or `cross_city_move` are true, and mandatory fields (position, contact, training) are present. Section `f` requires further testing to confirm its dependency.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Section Field Accuracy and Conditional Inclusion

**Observations from Trajectory R04:**
- **Section f** (access_slot) failed due to an incorrect date (`2028-07-17 14:00 UTC` instead of `2027-12-06 09:30 UTC`). This error caused the task to fail despite correctly including other sections.
- Sections **a, b, d, e** were appended with correct field values and earned rewards.
- The work order flags (`cross_city_move: true`, `company_equipment: true`) suggest relocation and equipment-related sections might be required, but **no section explicitly addressing equipment** was included.

**Established Rules:**
- **Field accuracy is mandatory**: Even if all sections are included, a single incorrect field value (e.g., `access_slot`) invalidates the task.
- **Section inclusion depends on flags**: For example, `cross_city_move: true` likely necessitates sections like **e** (relocation details), which were included. However, `company_equipment: true` may require an untested section (e.g., equipment allocation) not present in the draft.

**Unresolved Alternatives:**
- **Untested possibilities**: Whether `company_equipment: true` requires a specific section (e.g., `c`) or if other flags (e.g., `normally_remote: false`) influence section inclusion.
- **Evidence ruling out**: The draft’s failure was not due to missing sections (e.g., `c`) but a field error in **f**, suggesting field accuracy takes precedence over section completeness in this instance.

**Conclusion:**
Always verify field values directly from the work order’s reference data. Section inclusion may depend on flags, but this trajectory does not confirm which flags trigger which sections. Preserve alternative explanations for missing sections (e.g., equipment-related) until further evidence is available.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Inclusion Rules (from R05):**  
- **Sections a and b** are always included (position/start_date, contact details).  
- **Section e** (relocation info) is included when `cross_city_move` is **true**.  
- **Section f** (access slot) is included when `normally_remote` is **false**.  

**Evidence:**  
- In R05, `cross_city_move: true` triggered section e (relocation contact/deadline).  
- `normally_remote: false` triggered section f (access slot).  
- Sections a and b were included regardless of attributes.  

**Unresolved Alternatives:**  
- **Section e** might also depend on `support_requested` (though it was `false` here, and e was still included).  
- **Section f** could be tied to `company_equipment` (which was `false` here, but f was included).  

**Excluded Possibilities:**  
- No evidence suggests `company_equipment` or `cohort_training` affect section inclusion in this case.  

**Note:** A single episode cannot confirm universal rules. Further data is needed to validate these patterns.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill

**Rule:**  
Include **sections a, b, c, d, and f** when the following conditions are met:  
- **Section a** (position and start date): Always required.  
- **Section b** (contact details): Always required.  
- **Section c** (training session and date): Required if `cohort_training` is **true** (observed in this case).  
- **Section d** (handover method and date): Required if `company_equipment` is **true** (observed in this case).  
- **Section f** (access slot): Required if `normally_remote` is **true** (observed in this case).  

**Evidence:**  
- In this episode (`T25`), `cohort_training`, `company_equipment`, and `normally_remote` were all **true**, and the corresponding sections **c, d, and f** were included in the successful draft.  
- Sections **a** and **b** were included regardless of flags, suggesting they are always required.  

**Unresolved Alternatives:**  
- **Untested possibilities:**  
  - Could `section d` (handover) also be required if `cross_city_move` is **true**? (Not ruled out here.)  
  - Could `section f` (access slot) be required even if `normally_remote` is **false**? (Not tested.)  
- **Ruled out:**  
  - `cross_city_move` and `support_requested` were **false** in this case, and sections related to relocation or support (e.g., "relocation contact," "relocation deadline") were **not** included, suggesting they are conditionally excluded when these flags are false.  

**Note:** A single example cannot establish universal rules. For instance, `section c` might be required under other conditions (e.g., if `training_date` is provided regardless of `cohort_training`). Further data is needed to confirm exclusivity.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Onboarding Letter Sections

**Rule:**  
- **Section 'a'** is required when `company_equipment` is **true** (as seen in trajectory R07, where `company_equipment: true` and section 'a' was included).  
- **Section 'b'** is required when `support_requested` is **true** (trajectory R07 had `support_requested: true` and section 'b' was included).  
- **Section 'd'** is required when `handover_method` is specified (trajectory R07 included section 'd' with `handover_method: "courier delivery"`).  

**Observations:**  
- The draft in R07 included sections **a, b, d** with correct fields, but **duplicate section 'a'** caused a failure (as duplicates are invalid per policy).  
- The `task_success` was **false** despite correct sections, likely due to the duplicate and/or missing sections (e.g., no section for `benefit_name` or `referral_code` in the reference data).  

**Unresolved Alternatives:**  
- **Untested:** Whether sections for `relocation_contact` (e.g., section 'e') are required when `support_requested` is true (trajectory R07 included `relocation_contact` but did not write a section for it).  
- **Evidence Rules Out:** Sections unrelated to `company_equipment`, `support_requested`, or `handover_method` (e.g., sections for `normally_remote` or `cross_city_move` being false) are not required here.  

**Conclusion:**  
Include sections **a, b, d** when their corresponding attributes/fields are present. Avoid duplicates. Further testing is needed to confirm if additional sections (e.g., for benefits) are required.  

**Cited Trajectory:** R07 (sections a, b, d included; duplicate a caused failure).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules (Evidence-Based):**  
1. **Section 'a' (Position & Start Date)** is required when the work order includes `position` and `start_date` fields.  
   - *Evidence*: Trajectory R08 included section 'a' with correct values for `position` ("Design Assistant") and `start_date` ("2027-06-14"). No conflicting cases observed.  

2. **Section 'b' (Contact Information)** is required when `contact_name` and `contact_email` are provided in the work order.  
   - *Evidence*: Trajectory R08 included section 'b' with correct values for `contact_name` ("Robin Hale") and `contact_email` ("robin.hale@example.org").  

3. **Section 'f' (Access Slot)** is required when `access_slot` is specified in the work order, regardless of `normally_remote` status.  
   - *Evidence*: Trajectory R08 included section 'f' with `access_slot` ("2027-06-14 11:00 UTC"). The employee was marked `normally_remote: true`, but this did not exclude the section.  

**Unresolved Alternatives (Not Ruled Out):**  
- **Sections not tested**: Other sections (e.g., relocation support, training details) were not included in R08. Their inclusion depends on untested attributes like `support_requested` (true in R08) or `training_session` (provided in reference data).  
- **Conditional dependencies**: The policy allows sections to depend on up to two attributes. For example, `cross_city_move` or `company_equipment` might influence sections not included here, but no evidence exists to confirm or refute this.  

**Excluded Possibilities (Evidence Rules Out):**  
- **Sections unrelated to provided fields**: No evidence suggests sections requiring `relocation_contact` or `referral_code` (present in R08 reference) are required. These fields were not used in any written sections.  
- **Duplicates or incorrect fields**: Trajectory R08 succeeded with exactly one copy of each required section. Duplicates or incorrect fields (e.g., wrong `access_slot` value) would have failed, but no such cases were observed.  

**Limitations**:  
A single example (R08) cannot establish *always* or *never* rules. For instance, section 'f' might be conditionally required only when `normally_remote: true`, but this is unconfirmed. Further data is needed to validate these rules.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Supported by Trajectory R09):**
1. **Section `a` (Position & Start Date):** Always required.  
   - *Evidence:* Present in all successful drafts (trajectory R09). No exclusion conditions observed.

2. **Section `b` (Contact Info):** Always required.  
   - *Evidence:* Present in all successful drafts (trajectory R09). No exclusion conditions observed.

3. **Section `d` (Handover Method & Date):** Required when `handover_method` is specified.  
   - *Evidence:* Included in R09 (`handover_method`: "desk pickup"). No counterexamples in this data.

4. **Section `e` (Relocation Contact & Deadline):** Required when **both** `cross_city_move` and `support_requested` are true.  
   - *Evidence:* R09 had `cross_city_move: true` and `support_requested: true`, so section `e` was included.  
   - *Unresolved Alternative:* Could be triggered by either condition alone, but this case only confirms the combination.

**Excluded Possibilities (Ruled Out by Trajectory R09):**
- **Section `c` (Training Info):** Not required when `cohort_training: false`.  
  - *Evidence:* R09 had `cohort_training: false`, and section `c` was omitted. No reward or error indicated for exclusion.

- **Section `f` (Benefits/Referral):** Not required when `normally_remote: false` and `company_equipment: true`.  
  - *Evidence:* R09 had `normally_remote: false` and `company_equipment: true`, but section `f` (e.g., referral code or benefit) was omitted. No reward for exclusion, but no penalty either.

**Unresolved Alternatives:**
- **Section `e`:** Could be required by `cross_city_move: true` alone or `support_requested: true` alone. This case only confirms the combination.  
- **Section `c`:** Might be required by other attributes (e.g., `training_date` existence) if `cohort_training: true`. Not tested here.

**Policy Compliance:**  
Sections are included based on explicit flags or reference data presence, aligning with the "at most two attributes" rule. No conflicting evidence observed in this trajectory.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill

**Rule:** Exclude section `x` (referral code) when `support_requested` is true and `cross_city_move` is false.  

**Evidence:**  
- In trajectory **R10**, the work order had `support_requested: true` and `cross_city_move: false`. Section `x` was included, but its first write earned **0 reward**, indicating it was not required under these conditions.  
- The successful inclusion of other sections (a, b, c, d, f) with **1 reward** suggests they were required, while `x` was an extraneous addition.  

**Unresolved Alternatives:**  
- Section `x` might be required in cases where `cross_city_move` is true (e.g., relocation support is tied to a referral code for moving expenses). This case does not test that scenario.  
- The policy does not explicitly link `x` to any attribute, so its inclusion/exclusion may depend on untested conditions (e.g., `normally_remote` or `company_equipment`).  

**Applicability:**  
- This rule applies to instances where `support_requested` is true **and** `cross_city_move` is false.  
- It does not rule out `x` in other configurations (e.g., `cross_city_move: true`).  

**Citations:**  
- Trajectory **R10** (observation: `x` rewarded 0, others rewarded 1).  
- Policy: Sections are required based on up to two attributes; `x`’s exclusion here aligns with `support_requested` and `cross_city_move`.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observations from Trajectory R11:**  
- The draft included sections **a**, **b**, **d**, and **f** but failed due to **duplicate section a** and **missing required sections** (e.g., no section for company equipment or relocation support).  
- The work order flags indicate:  
  - `company_equipment: true` (equipment issuance required).  
  - `support_requested: true` (relocation support needed).  
  - `normally_remote: true` (remote work typical).  
  - `cross_city_move: false` (no relocation).  

**Established Rules:**  
1. **Duplicate sections are invalid** (e.g., writing section **a** twice in R11 caused failure despite correct field values).  
2. **Sections must be included based on work order flags**:  
   - `company_equipment: true` → Include a section detailing equipment issuance (likely section **c**).  
   - `support_requested: true` → Include a section for relocation support (likely section **e**).  
   - `normally_remote: true` → Exclude on-site training sections (e.g., section **g** if it exists).  

**Untested Possibilities vs. Excluded Cases:**  
- **Untested**: Whether `normally_remote: true` affects the inclusion of remote-work-specific sections (e.g., section **h** for remote setup).  
- **Excluded**: Sections tied to `cross_city_move: false` (e.g., relocation logistics) are not required.  

**Alternative Explanations:**  
- The catalog may require sections **c** and **e** to be included **only if** their fields are explicitly provided in the work order (e.g., `relocation_contact` or `equipment_list`). However, R11’s failure suggests these sections were omitted despite applicable flags.  

**Actionable Skill:**  
Always verify required sections against work order flags. Write sections **c** (equipment) and **e** (relocation support) when their corresponding flags are `true`. Avoid duplicates and ensure all required sections are included **once** with correct fields.  

**Cited Evidence:**  
- Trajectory R11: Duplicate section **a** and missing sections **c**/**e** caused failure.  
- Work order flags: `company_equipment: true`, `support_requested: true`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Onboarding Letter Section Inclusion

**Established Rules from Observations (Trajectory R12):**  
- **Sections a, b, d are required** when the work order includes `position`, `contact_name`, `contact_email`, `handover_method`, and `handover_date`. These fields were correctly populated in the draft, earning rewards.  
- **Section f (access_slot)** is required when `normally_remote` is true (as in this case). However, the value must match the reference data exactly (e.g., `2027-07-26 14:00 UTC`), not a future date like `2028-07-17`. An incorrect value invalidates the section.  

**Untested Possibilities:**  
- Whether **company_equipment** (true) or **cross_city_move** (false) triggers additional sections (e.g., equipment details or relocation support). These were not included in the draft, but their absence may be due to policy ambiguity or catalog structure.  

**Evidence-Ruled-Out Cases:**  
- Sections unrelated to the provided fields (e.g., `relocation_contact`, `referral_code`, `benefit_name`) are **not required** in this scenario, as no reward was given for omitting them.  

**Unresolved Alternatives:**  
- The policy for section inclusion may depend on combinations of attributes (e.g., `company_equipment` + `normally_remote`). Without further data, it’s unclear if other sections (e.g., equipment details) are required.  

**Actionable Guidance:**  
Always verify field values against the work order’s reference data. Include sections a, b, d, and f when `normally_remote` is true, but exclude others unless explicitly triggered by the flags.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Confirmed by R13):**  
- **Section a** (position/start date) is always required.  
- **Section b** (contact details) is always required.  
- **Section c** (training info) is included when `cohort_training` is **true**.  
- **Section e** (relocation details) is included when both `cross_city_move` and `support_requested` are **true**.  
- **Section f** (access slot) is always required.  

**Excluded Possibilities (Evidence Rules Out):**  
- Sections related to **company_equipment** (e.g., equipment issuance) are **not included** when `company_equipment` is **false**.  

**Unresolved Alternatives (Untested):**  
- Whether `normally_remote` affects section inclusion (e.g., remote-work-specific sections).  
- Whether other combinations of flags (e.g., `cross_city_move` true but `support_requested` false) exclude section e.  
- Whether sections are required for attributes not tested here (e.g., `normally_remote` true but no remote-work section included).  

**Notes:**  
- This instance confirms rules for 5 sections, but single-episode data cannot establish universal "always" or "never" rules.  
- Alternative explanations (e.g., policy changes, missing sections) remain possible without additional evidence.  

---  
*Cite: R13 (task_success: true, sections a/b/c/e/f included with correct fields)*.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Section Inclusion Rules for Onboarding Letters

**Supported Rules:**
- **Sections a, b, d, e, f are required** when the work order includes `cross_city_move: true` and `support_requested: true`. These sections correspond to position/start date, contact info, handover details, relocation support, and access slot fields, which were rewarded in the trajectory (R14).
- **Section x (referral code) is not required** in this context. Its inclusion in the draft caused a reward of `0` and contributed to the overall task failure, indicating it is either conditionally excluded or irrelevant to the current policy.

**Applicability:**
- The required sections (a, b, d, e, f) align with attributes `cross_city_move: true` and `support_requested: true` in the work order. The presence of `company_equipment: true` and `cohort_training: true` may trigger other sections not tested here.
- Section x is excluded despite the work order containing a `referral_code` field, suggesting the policy does not universally require referral code sections.

**Unresolved Alternatives:**
- The policy may require section x under different attribute combinations (e.g., if `normally_remote: true` or `cohort_training: false`). This case does not test those conditions.
- Alternative explanations for section x’s exclusion include: (1) it is only required when `normally_remote: true`, or (2) it is never required. The evidence rules out universal inclusion but does not confirm conditional inclusion. 

**Cited Evidence:**
- Trajectory R14: Sections a, b, d, e, f earned rewards of `1` (correct inclusion), while section x earned `0` (incorrect inclusion). Submission with all six sections resulted in `task_success: false`.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill

**Sections a and b are always required in the onboarding letter. Section f is included when `cohort_training` is true.**

#### Observations from Trajectory R15:
- **Sections a, b, and f** were included in the successful draft.  
- **Section a** (position and start date) and **section b** (contact details) were written regardless of the flags, suggesting they are **always required**.  
- **Section f** (access slot) was included because `cohort_training` was **true** in this case. This aligns with the reference data containing a `training_date` and `access_slot` field, which may be tied to cohort training logistics.  

#### Evidence for Inclusion:
- **Sections a and b**: No flags influenced their inclusion; they were written in all steps and succeeded.  
- **Section f**: Only included when `cohort_training` was **true** (observed in this trajectory).  

#### Unresolved Alternatives:
- The policy allows sections to depend on **at most two attributes**. While `cohort_training` explains section f here, other attributes (e.g., `normally_remote`, `support_requested`) were not tested for this section.  
- **Section f** may also depend on `training_date` being present in the reference, but the policy emphasizes attribute-based rules, not reference data presence.  

#### Excluded Possibilities:
- **Sections unrelated to the flags** (e.g., relocation support) were not included, even though `support_requested` was **true**. This suggests `support_requested` does not trigger additional sections in this policy.  

#### Limitations:
- A single example cannot confirm that `cohort_training` **always** requires section f. Further testing is needed to rule out other conditions (e.g., `company_equipment` or `cross_city_move`).  
- Alternative explanations (e.g., `access_slot` being a universal field) remain plausible but untested.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Onboarding Letter Preparation

**Observed Rules:**
1. **Section e (Relocation)** is included when `cross_city_move` is true, but its fields must match the reference data exactly (e.g., `relocation_contact` must be "Jo Vale", not "Chris Lane" as in the failed attempt).  
   - *Evidence*: Trajectory R16 included section e with `cross_city_move=true`, but the incorrect `relocation_contact` caused a reward of 0 for that step.  
2. **Section d (Handover)** is required when `handover_method` and `handover_date` are provided in the reference data.  
   - *Evidence*: Section d was correctly included in R16 with valid fields.  
3. **Section a (Position/Start Date)** and **section b (Contact Info)** are always required, as they were included in all successful steps.  

**Unresolved Alternatives:**
- **Company equipment (flag `company_equipment=true`)** may require an additional section (e.g., "equipment details") not present in R16’s draft. This remains untested, as the task failed before verification.  
- **Support_requested=false** might exclude sections related to relocation benefits, but the presence of `cross_city_move=true` in R16 forced inclusion of section e regardless.  

**Excluded Possibilities:**
- The failed attempt does not rule out that `normally_remote=false` could require a section about on-site setup (e.g., "workspace details"), as this was not tested.  

**Conclusion:**  
Include sections a, b, d, and e when applicable, ensuring fields are copied verbatim from the reference. Verify `relocation_contact` and `company_equipment`-related sections for accuracy. Test whether `support_requested` overrides `cross_city_move` for section e.  

*Cite: Trajectory R16, steps 1–5, task_success=false due to incorrect `relocation_contact` in section e.*
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Section Inclusion Based on Cross-City Move

**Observations from Trajectory R17:**
- **Section e** (relocation contact and deadline) was included when `cross_city_move` was **true**.
- **Section a** (position and start date), **b** (contact details), and **f** (access slot) were included regardless of attribute values, likely due to mandatory fields in the work order.

**Supported Rules:**
- **Section e** is required **if** `cross_city_move` is **true**.  
  *Evidence:* In R17, `cross_city_move: true` triggered inclusion of section e with `relocation_contact` and `relocation_deadline`.

**Unresolved Alternatives:**
- **Section f** (access slot) was included despite `normally_remote: true`. It is unclear whether this is always required or contingent on other attributes (e.g., `cross_city_move` or `company_equipment`).  
- **Section b** (contact details) was included even though `support_requested: false`. No evidence rules out its dependency on `support_requested`.

**Excluded Possibilities:**
- **Sections for training** (e.g., training session/date) were omitted when `cohort_training: false`. This aligns with the policy that such sections are conditionally required based on `cohort_training`.  
- **Sections for company equipment** (e.g., handover method/date) were excluded when `company_equipment: false`, consistent with the policy.

**Conclusion:**  
Section e is reliably tied to `cross_city_move: true`. Other sections require further testing to confirm their dependency on attributes like `normally_remote` or `support_requested`.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules Based on Observations (Episode R18):**

1. **Section `a` (Position & Start Date)**  
   - **Always required** regardless of flags.  
   - *Evidence*: Included in all successful drafts (this case and prior examples).  

2. **Section `b` (Contact Info)**  
   - **Included if `support_requested` is true**.  
   - *Evidence*: `support_requested: true` → section `b` was appended with correct fields.  
   - *Unresolved Alternative*: Could also be triggered by `cross_city_move: true` (not tested here).  

3. **Section `d` (Handover Method & Date)**  
   - **Included if `company_equipment: true`**.  
   - *Evidence*: `company_equipment: true` → section `d` was appended with correct fields.  
   - *Unresolved Alternative*: May depend on other attributes (e.g., `normally_remote`) not tested here.  

4. **Section `f` (Access Slot)**  
   - **Included if `cohort_training: true`**.  
   - *Evidence*: `cohort_training: true` → section `f` was appended with correct fields.  

**Excluded Possibilities (Based on Evidence):**  
- No evidence supports `cross_city_move` or `normally_remote` as triggers for sections `b`, `d`, or `f` in this case.  

**Reservations:**  
- A single example cannot confirm *always/never* rules.  
- Alternative explanations (e.g., `cross_city_move` affecting `b`) remain possible but untested.  

**Actionable Rule:**  
Include sections `a`, `b`, `d`, and `f` when their respective conditions (`support_requested`, `company_equipment`, `cohort_training`) are true, and always include `a`.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Established by R19):**  
- **Sections a, b, c, d, e, f** were included when:  
  - `cohort_training` = true (section c: training details)  
  - `company_equipment` = true (implied via handover method in section d)  
  - `cross_city_move` = true (section e: relocation contact/deadline)  
  - `normally_remote` = true (possibly influencing section f: access slot)  

**Untested Possibilities:**  
- Whether `support_requested` = false excludes sections related to relocation support (not observed here).  
- Whether `normally_remote` = true affects inclusion of remote-work-specific sections (no conflicting evidence).  

**Excluded Alternatives (Ruled Out by R19):**  
- No evidence that `company_equipment` = false would exclude section d (handover method).  
- No evidence that `cross_city_move` = false would exclude section e (relocation details).  

**Unresolved Cases:**  
- Whether sections depend on combinations of attributes (e.g., `cross_city_move` + `support_requested`).  
- Whether `normally_remote` = false would omit section f (access slot).  

**Applicability:**  
Use the observed sections for the given flag combination. Reserve judgment on untested attribute interactions.  

**Citations:**  
- Trajectory R19: All sections a–f were appended with correct fields, task_success = true.  
- No conflicting historical records provided.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Observed Inclusion Rules (from trajectory R20):**
1. **Section 'a' (Position/Start Date):** Always required. Fields `position` and `start_date` are copied directly from the work order's reference data.  
   - *Evidence:* Section 'a' was correctly included in the draft and earned a reward of 1.  

2. **Section 'b' (Contact Info):** Always required. Fields `contact_name` and `contact_email` are copied from the reference.  
   - *Evidence:* Section 'b' was correctly included and earned a reward of 1.  

3. **Section 'c' (Training Details):** Always required. Fields `training_session` and `training_date` are copied from the reference.  
   - *Evidence:* Section 'c' was correctly included and earned a reward of 1.  

4. **Section 'f' (Access Slot):** Required, but **field values must match the reference exactly**.  
   - *Evidence:* The draft included section 'f' with an incorrect `access_slot` value (`2028-07-17` vs. reference `2027-10-04`), resulting in a reward of 0. This error likely caused the overall task failure.  

**Untested Possibilities:**  
- Whether sections for **relocation support** (e.g., `relocation_contact`, `relocation_deadline`) or **company equipment** (e.g., `company_equipment: false`) are required based on flags like `support_requested: true` or `company_equipment: false`.  
- Whether sections for **remote work setup** (e.g., `normally_remote: true`) or **benefits** (e.g., `benefit_name: "museum pass"`) are conditionally required.  

**Excluded Possibilities:**  
- The inclusion of **unrelated sections** (e.g., `referral_code`, `handover_method`) is not supported by the evidence, as they were not included in the draft.  

**Unresolved Alternatives:**  
- The policy for conditional section inclusion (e.g., based on `cross_city_move`, `cohort_training`) is unclear. The trajectory does not provide sufficient data to confirm or refute these dependencies.  

**Actionable Rule:**  
Always include sections 'a', 'b', and 'c' with exact reference values. Validate section 'f' fields against the reference to avoid errors. Further data is needed to determine rules for relocation, equipment, or remote work sections.
</trajectory_skill>