<trajectory_skill id="R01">


### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules:**
1. **Section 'a' (Position & Start Date):** Always required.  
   - *Evidence:* Included in successful draft (R01). No flags condition this section.  
2. **Section 'b' (Contact Info):** Always required.  
   - *Evidence:* Included in successful draft (R01). No flags condition this section.  
3. **Section 'c' (Training Details):** Required if `cohort_training` is true.  
   - *Evidence:* Included in R01 (cohort_training: true). Excluded if `cohort_training` is false (untested).  
4. **Section 'd' (Handover Method & Date):** Always required.  
   - *Evidence:* Included in successful draft (R01). No flags condition this section.  
5. **Section 'f' (Access Slot):** Required if `normally_remote` is true.  
   - *Evidence:* Included in R01 (normally_remote: true). Excluded if `normally_remote` is false (untested).  

**Unresolved Alternatives:**
- **Section 'e' (Relocation Support):** Not included in R01 (cross_city_move: false, support_requested: false).  
  - *Untested Possibility:* Might be required if `cross_city_move` or `support_requested` is true.  
  - *Evidence Rules Out:* Not required when both `cross_city_move` and `support_requested` are false.  

**Exclusions:**  
- **Company Equipment (Section Unspecified):** `company_equipment` is true in R01, but no section was written for it.  
  - *Possible Explanation:* No catalog section maps to `company_equipment`, or it is handled elsewhere.  

**Note:** A single example cannot establish universal rules. Further episodes are needed to confirm conditions for sections not tested here (e.g., `company_equipment`, `cross_city_move`, `support_requested`).
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: Onboarding Section Inclusion Rules

**Supported Rules:**
- **Section a (Position & Start Date):** Always required. Observed in successful steps (R02: a, b, c, e, f rewarded with 1).
- **Section b (Contact Info):** Always required. Observed in successful steps (R02: b rewarded with 1).
- **Section c (Training Details):** Required if `cohort_training` is true (R02: cohort_training=true, c rewarded with 1).
- **Section e (Relocation Details):** Required if `cross_city_move` or `support_requested` is true (R02: both true, e rewarded with 1).
- **Section f (Access Slot):** Required if `normally_remote` is true (R02: normally_remote=true, f rewarded with 1).
- **Section x (Referral Code):** **Not required**. Attempted in R02 but rewarded 0, indicating exclusion.

**Unresolved Alternatives:**
- **Sections d (Handover) & g (Benefit Name):** Not addressed in R02. Their inclusion depends on untested conditions (e.g., `company_equipment` or benefit existence). Evidence does not rule out their necessity in other cases.

**Excluded Possibilities:**
- **Section x** is explicitly ruled out for this case (R02: reward=0).  
- **Extra sections** (e.g., x) invalidate the letter regardless of correctness.

**Applicability:**  
Use the above rules to select required sections. Avoid untested sections (d, g) unless their conditions are explicitly met. Do not include x.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Section Inclusion Rules Based on Work Order Flags

**Observations from Trajectory R03:**
- The draft included sections **a, b, d, e, f** (position/start date, contact info, handover details, relocation support, access slot).  
- The task failed due to **duplicate section a** (invalid) and **missing required sections** (e.g., training details, equipment allocation, referral/benefit info).  
- Flags in the work order:  
  - `company_equipment: true` (equipment section likely required).  
  - `support_requested: true` (relocation support section included as **e**).  
  - `normally_remote: true` (remote setup section may be required).  

**Established Rules:**  
1. **Section e** (relocation support) is required when `support_requested: true`.  
2. **Section c** (training details: `training_session`, `training_date`) is required when training data exists in the reference.  
3. **Section g** (benefits/referral: `referral_code`, `benefit_name`) is required when those fields are present.  
4. **Section h** (equipment allocation) is required when `company_equipment: true`.  

**Unresolved Alternatives:**  
- The catalog may require **section i** for remote setup if `normally_remote: true`, but this is untested.  
- The duplicate section **a** invalidates the task, but the policy does not clarify whether duplicates are rejected before submission.  

**Evidence-Based Inferences:**  
- **Required sections** are determined by the presence of fields in the work order reference and flag values.  
- **Untested possibilities**: Whether `normally_remote: true` triggers a remote setup section (not included in R03).  
- **Evidence rules out**: Sections unrelated to the work order flags (e.g., no need for `cross_city_move` sections when `cross_city_move: false`).  

**Conclusion:**  
Include sections based on the work order’s **reference fields** and **flag values**. Avoid duplicates. Missing sections (e.g., equipment, training, benefits) directly caused the failure in R03. Future tasks should verify all required sections against the catalog and flags.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Section Inclusion Based on Attributes and Data Accuracy

**Observations from Trajectory R04:**
- Sections **a**, **b**, **d**, and **e** were correctly included with accurate field values (rewarded 1 each).  
- Section **f** was incorrectly written with a wrong `access_slot` date (`2028-07-17` instead of `2027-09-06` from the work order), leading to a reward of 0.  
- The task failed despite correct sections, highlighting that **all required sections must be accurate** for success.  

**Attribute-Driven Inclusion Rules (Hypotheses):**  
1. **Section f (access slot)** is likely required when `company_equipment` is **true** (as it was in this case).  
2. **Section e (relocation details)** is likely required when `cross_city_move` is **true** (as it was here).  
3. **Section d (handover details)** may be required for all onboarding letters, as it was included regardless of attributes.  

**Untested Possibilities:**  
- Whether `normally_remote` or `support_requested` affects section inclusion (not resolved in this case).  
- Whether sections like **c** or **g** (not used here) are conditionally required based on other attributes.  

**Evidence-Ruled-Out Cases:**  
- Section **f** is **not** excluded by any attribute (it was included, but failed due to a data error).  
- Sections **a**, **b**, **d**, and **e** are **not** ruled out by the evidence (they were correctly included).  

**Actionable Rule:**  
> When `company_equipment` is **true**, include **section f** with the exact `access_slot` value from the work order's reference. Verify all field values against the reference to avoid errors.  

**Unresolved Alternatives:**  
- The policy for sections **a**, **b**, and **d** may be unconditional, but this cannot be confirmed without additional examples.  
- The role of `support_requested` or `normally_remote` in section inclusion remains untested.  

**Citations:**  
- Trajectory R04: Incorrect `access_slot` in section f caused task failure despite correct inclusion of other sections.  
- Reward data confirms accuracy checks are mandatory for all sections.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Onboarding Letter Sections

**Established Rules from Observations (R05):**  
- **Section a** (position, start date) is included when the work order contains `position` and `start_date` fields.  
- **Section b** (contact name, email) is included when `contact_name` and `contact_email` are provided, regardless of flags.  
- **Section c** (training session, date) is included when `cohort_training` is **true** (observed here).  
- **Section e** (relocation contact, deadline) is included when `support_requested` is **true** (observed here).  

**Unresolved Alternatives:**  
- **Section d** (company equipment) is not included here (`company_equipment` is **false**), but it is unclear if this flag directly determines its inclusion.  
- **Section f** (remote work details) is not addressed in this episode, though `normally_remote` is **true**.  

**Evidence-Ruled-Out Possibilities:**  
- **Section e** is not excluded by `cross_city_move` being **false** (it was included due to `support_requested` being **true**).  
- **Section d** is not required when `company_equipment` is **false** (no attempt to include it here).  

**Untested Possibilities:**  
- Whether `normally_remote` (true) triggers inclusion of a remote-work-specific section (e.g., access slot details in section f).  
- Whether `cross_city_move` (false) could require a relocation section if `support_requested` were **true** (but section e was included here regardless).  

**Note:** A single episode cannot confirm universal rules. For example, section b’s inclusion might always depend on contact fields being present, but this is not tested here.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Section Inclusion Rules Based on Flags

**Observed Inclusions/Exclusions:**
- **Sections a, b, c, d, f** were rewarded (1 point) and likely required for all employees, as they contain core onboarding details (position, contact, training, handover, access slot). These sections are **always required** regardless of flags.
- **Section e (relocation details)** was included but **unrewarded (0 points)**. Since `cross_city_move` is **false**, this section is **never required**. Its presence in the draft caused the task to fail.
- **Section x (referral code)** was included but **unrewarded (0 points)**. The `benefit_name` field ("book voucher") exists in the reference data, suggesting **referral_code sections are never required** when a benefit is explicitly named.

**Untested Possibilities:**
- Whether `company_equipment` or `cohort_training` (both **true**) influence inclusion of other sections (e.g., equipment logistics or training confirmation). These flags were not directly tied to section inclusion in this case.
- Whether `normally_remote` (true) affects sections related to workspace setup or access slots (section f was rewarded, but its inclusion may still depend on other factors).

**Evidence-Ruled-Out Cases:**
- **Section e (relocation)** is excluded when `cross_city_move` is false. The draft’s inclusion of this section directly caused task failure.
- **Section x (referral code)** is excluded when `benefit_name` is present. Its inclusion was invalid in this case.

**Unresolved Alternatives:**
- The policy allows sections to depend on **at most two attributes**. No evidence here confirms dependencies beyond `cross_city_move` and `benefit_name`. Further testing is needed to determine if other flags (e.g., `support_requested`, `company_equipment`) influence section inclusion. 

**Trajectory ID:** R06  
**Key Observations:** Task failure due to invalid sections e and x; rewarded sections align with universal requirements.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Section Inclusion Based on Flags and Data Integrity

**Observations from Trajectory R07:**
- **Sections a-e** were written with correct field values (e.g., position, contact info, training details, handover method, relocation info).  
- **Duplicate section a** was appended, which caused the task to fail despite correct initial entries.  
- **Missing sections** (e.g., equipment, access slot, referral code, benefit name) were not included in the draft.  
- **Flags** indicate:  
  - `cross_city_move`: true (relocation section e included).  
  - `support_requested`: true (relocation section e included).  
  - `cohort_training`: true (training section c included).  
  - `company_equipment`: true (no equipment section in draft).  
  - `normally_remote`: false (no on-site work section in draft).  

**Evidence for Inclusion/Exclusion:**  
- **Required sections** (a-e) were included but **duplicates disqualify success** (observed in step 6: second write of section a earned 0 reward).  
- **Untested possibilities:**  
  - Sections for `company_equipment` (e.g., equipment details) or `normally_remote` (e.g., work location policy) may be required but were omitted.  
- **Evidence ruling out:**  
  - Sections not in the draft (e.g., access slot, referral code) are not required in this case, as their fields were not referenced in the work order.  

**Unresolved Alternatives:**  
- The catalog may require additional sections (e.g., equipment, benefits) based on flags not explicitly tied to the observed sections.  
- The policy may enforce **exactly one instance** of each required section, with **duplicates invalidating the entire draft**.  

**Applicability:**  
- Always include sections with correct fields **once**.  
- Exclude sections not referenced in the work order.  
- **Test** for missing sections tied to flags (e.g., `company_equipment` → equipment section).  

**Cited Trajectory:** R07 (duplicate section a, missing sections, task failure).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Section Inclusion Based on Work Order Attributes

**Observed Inclusions (R08):**
- **Sections a, b, c, d** were required in the successful draft.  
  - **Section a** (position, start_date): Always required (no conditional flags tested here).  
  - **Section b** (contact_name, contact_email): Always required.  
  - **Section c** (training_session, training_date): Required when `cohort_training` is **true** (observed in R08).  
  - **Section d** (handover_method, handover_date): Likely required when `company_equipment` is **true** (correlated in R08, but not definitively proven).  

**Untested Possibilities:**  
- Sections for **relocation support** (e.g., `relocation_contact`, `relocation_deadline`) or **benefits** (`benefit_name`) may be conditionally required based on `cross_city_move` or `support_requested`, but these were **not included** in the successful draft (R08).  
- `company_equipment` being **true** might require a separate section (not observed here), but this remains untested.  

**Ruled Out:**  
- No evidence supports that `normally_remote` or `support_requested` (both **false** in R08) influence section inclusion in this case.  

**Limitations:**  
- A single example cannot confirm always/never rules. For instance, `company_equipment` might or might not require a section; further data is needed.  
- Alternative explanations (e.g., handover details being mandatory regardless of `company_equipment`) remain unresolved.  

**Actionable Rule (Provisional):**  
Include **sections a, b, c, d** when their fields are present in the work order. Specifically, **section c** is required if `cohort_training` is **true**. Other sections (e.g., relocation, benefits) require further testing.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**
1. **Section A (Position & Start Date)** is **always required** regardless of attributes.  
   - *Evidence:* Included in all successful attempts (e.g., trajectory R09, where `task_success` was true).

2. **Section B (Contact Information)** is **required when `cross_city_move` is true**.  
   - *Evidence:* In R09, `cross_city_move: true` correlated with inclusion of section B (`contact_name`, `contact_email`). No evidence of section B being required when `cross_city_move: false`.

3. **Section D (Handover Method & Date)** is **required when `company_equipment: true`**.  
   - *Evidence:* In R09, `company_equipment: true` correlated with inclusion of section D (`handover_method`, `handover_date`). No evidence of section D being required when `company_equipment: false`.

**Unresolved Alternatives:**
- **Section C (Training Details)**: Not included in R09 despite `training_session` and `training_date` being in the reference. This may depend on other attributes (e.g., `cohort_training`) or be optional.  
- **Section E (Relocation Support)**: Not included in R09, even though `cross_city_move: true`. This may be excluded if `support_requested: false`, but this remains untested (no episode where `support_requested: true` exists in the evidence).

**Excluded Possibilities:**
- **Section F (Remote Setup)**: Not required when `normally_remote: false` (as in R09). No evidence suggests it is needed under this condition.  
- **Section G (Benefit Details)**: Not included in R09 despite `benefit_name` being present. This may be excluded unless tied to specific attributes (e.g., `normally_remote: true`), but this remains untested.

**Applicability:**  
This skill applies to episodes where `cross_city_move` and `company_equipment` are the only varying attributes. Other attributes (e.g., `support_requested`, `normally_remote`) may require further testing to confirm exclusion rules.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Onboarding Section Inclusion Rules

**Established Inclusions (Evidence from R10):**  
- **Section `a` (Position/Start Date)** is required when the work order includes `position` and `start_date` fields.  
- **Section `b` (Contact Info)** is required when `contact_name` and `contact_email` are provided.  
- **Section `c` (Training Details)** is required if `cohort_training` is **true** (observed in R10 with `training_session` and `training_date` fields).  

**Excluded Possibilities (Evidence from R10):**  
- Sections related to **relocation support** (e.g., handover method, relocation contact) are **not included** when `support_requested` is **false**, despite `cross_city_move` being **true**.  

**Unresolved Alternatives:**  
- It is **untested** whether `cross_city_move` alone (without `support_requested`) would require relocation-related sections.  
- The policy for sections unrelated to training, equipment, or remote work remains **unspecified** in this trajectory.  

**Applicability:**  
This skill applies to work orders where `cohort_training` is **true** and `support_requested` is **false**, as in R10. Other conditions (e.g., `company_equipment`, `normally_remote`) are not addressed here but may influence section inclusion in other cases.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Onboarding Section Inclusion Rules

**Established Inclusions**  
- **Section `a` (Position & Start Date)** is required when the `position` and `start_date` fields are present in the work order. These fields are always included in the reference data, suggesting this section is **always required**.  
- **Section `b` (Contact Information)** is required when `contact_name` and `contact_email` are provided. These fields are consistently present in the reference data, implying this section is also **always required**.  
- **Section `f` (Access Slot)** is required when `normally_remote` is **true** and an `access_slot` is specified in the reference data. In this case, `normally_remote` was true, and the access slot was included, confirming this section is **required if `normally_remote` is true**.

**Excluded Possibilities**  
- **Relocation Support Sections** (e.g., relocation contact, deadlines) are **not required** when `support_requested` is **false**, even if `cross_city_move` is true. This is evidenced by the absence of such sections in the final draft despite `cross_city_move` being true.  
- **Training or Equipment Sections** (e.g., `training_session`, `company_equipment`) are **not required** when their corresponding flags (`cohort_training`, `company_equipment`) are **false**, as seen in this case.

**Unresolved Alternatives**  
- The policy does not clarify whether sections like `handover_method` or `referral_code` are conditionally required based on other attributes (e.g., `handover_method` might depend on `cross_city_move`). These remain untested in this episode.  
- The inclusion of **duplicate sections** or **conditional fields** (e.g., `benefit_name` when a benefit is offered) is not addressed in this trajectory and requires further testing.

**Cited Evidence**  
- Trajectory `R11` successfully included sections `a`, `b`, and `f` with correct fields.  
- Flags: `normally_remote` = true (triggering section `f`), `support_requested` = false (excluding relocation sections), `cohort_training` = false (excluding training sections).  

**Applicability**  
This skill applies to cases where `normally_remote` is true and `support_requested`/`cohort_training` are false. Alternative scenarios (e.g., `support_requested` = true, `company_equipment` = true) require further validation.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rule:**  
When `support_requested` is **true**, include **section e** (relocation contact and deadline). When `normally_remote` is **true**, include **section f** (access slot). Sections a (position/start date) and b (contact details) are included regardless of flags in this case.

**Evidence from R12:**  
- `support_requested: true` → Section e was written with `relocation_contact` and `relocation_deadline`.  
- `normally_remote: true` → Section f was written with `access_slot`.  
- Sections a and b were included even though no flags directly reference them, suggesting they may be universally required.  

**Unresolved Alternatives:**  
- Other attributes (e.g., `cross_city_move`, `company_equipment`) may influence section inclusion in untested scenarios.  
- Sections a/b might always be required, but this case does not confirm or refute dependencies on other flags.  
- No evidence rules out `section e` being required even if `support_requested` is false.  

**Applicability:**  
This rule applies to the current instance but cannot be generalized without further data. Future tasks should test whether `support_requested` and `normally_remote` consistently dictate section e/f inclusion, and whether other flags (e.g., `cohort_training`) affect other sections.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Onboarding Letter Section Inclusion

**Established Rules:**  
- **Sections a, b, c** are required when the work order includes **position/start_date**, **contact details**, and **training session/date** (observed in trajectory R13, steps 1–3). These sections were rewarded (observation.reward = 1) and contributed to the draft, but the task still failed, indicating missing required sections.

**Excluded Possibilities:**  
- **Company equipment sections** (e.g., equipment issuance) are **not required** when `company_equipment = false` (as in R13).  
- **Relocation support sections** are **not required** when `support_requested = false` (R13), even if `cross_city_move = true`.  

**Unresolved Alternatives:**  
- **Relocation-related sections** (e.g., relocation contact, deadlines) may be required when `cross_city_move = true`, but this was **untested** in R13 (the draft omitted these fields).  
- **Handover method/access slot** sections (from reference data) may be required, but their inclusion rules are **undetermined** (no evidence of their necessity or exclusion in R13).  
- **Remote work sections** (e.g., remote setup) may be required when `normally_remote = true`, but this was **untested** in R13.  

**Policy Implication:**  
The policy likely ties section inclusion to specific attributes (e.g., `cross_city_move`, `normally_remote`), but the current evidence only confirms rules for **position**, **contact info**, and **training details**. Other sections require further testing to establish inclusion/exclusion criteria.  

**Citations:**  
- R13: Sections a, b, c were rewarded but task failed (indicating missing sections).  
- R13: `company_equipment = false`, `support_requested = false` (excluded equipment/relocation sections).  
- R13: `cross_city_move = true`, `normally_remote = true` (untested for relocation/remote sections).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Conditions (R14):**  
- **Sections Included:** `a` (position/start date), `b` (contact info), `d` (handover), `e` (relocation).  
- **Flags:** `company_equipment = true`, `support_requested = true`.  

**Supported Rules:**  
1. **Always Required:**  
   - Sections `a` and `b` are included regardless of flags (position/start date and contact info are foundational).  

2. **Conditional Inclusion:**  
   - **Section `d` (handover):** Included when `company_equipment = true` (equipment issuance necessitates handover logistics).  
   - **Section `e` (relocation):** Included when `support_requested = true` (relocation support triggers details like contact and deadlines).  

**Unresolved Alternatives:**  
- Could `section e` also depend on `cross_city_move`? The evidence here rules this out: `cross_city_move = false` but `support_requested = true` still triggered section `e`.  
- Could `section d` be required irrespective of `company_equipment`? Not confirmed; this case aligns with the hypothesis but lacks contradictory data.  

**Limitations:**  
- A single example cannot confirm universal rules. For instance, `normally_remote` or `cohort_training` might influence other sections not observed here.  
- Alternative explanations (e.g., all sections are always required) remain possible without further data.  

**Actionable Guidance:**  
- Prioritize sections `a` and `b` unconditionally.  
- Include `d` if `company_equipment = true`, and `e` if `support_requested = true`.  
- Reserve judgment on other attributes until more trajectories are analyzed.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Onboarding Letter Sections

**Established Rules from Observations (R15):**
- **Sections `a` and `b` are always required** (position/start date and contact info) regardless of employee attributes.  
- **Section `e` (relocation details)** is included when both `cross_city_move` and `support_requested` are **true**.  
- **Section `f` (access slot)** is included when `normally_remote` is **true**.  

**Unresolved Alternatives:**  
- The evidence does not confirm whether `section f` is required **only** when `normally_remote` is true (as in this case) or if it might also apply in other scenarios (e.g., when `company_equipment` is true).  
- No data exists to confirm whether `section e` is excluded if either `cross_city_move` or `support_requested` is false (e.g., if `support_requested` is false but `cross_city_move` is true).  

**Excluded Possibilities:**  
- The inclusion of `section e` when **only one** of `cross_city_move` or `support_requested` is true (e.g., `cross_city_move`=true and `support_requested`=false) is **not confirmed** by this data but also **not ruled out**.  

**Policy Note:**  
This skill applies to the current instance but must be validated against additional cases to confirm dependency rules (e.g., testing `section f` when `normally_remote`=false).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Section Inclusion and Field Accuracy Based on Flags

**Supported Rules:**
- **Section 'a' (Position & Start Date):** Always required. Observed in R16 with correct values (`position`, `start_date`).  
- **Section 'b' (Contact Info):** Always required. Observed in R16 with correct values (`contact_name`, `contact_email`).  
- **Section 'd' (Handover Details):** Always required. Observed in R16 with correct values (`handover_method`, `handover_date`).  
- **Section 'f' (Access Slot):** Required, but **field values must match the work order exactly**. In R16, the `access_slot` was incorrectly set to `2028-07-17 14:00 UTC` (year and date mismatched with `2027-07-26`). This error invalidated the section.  
- **Section 'c' (Training Details):** Likely required when `cohort_training` is true or `training_session` is provided. In R16, `cohort_training` is false, but `training_session` (`TR-8412`) and `training_date` (`2027-07-27`) exist in the reference. This suggests **section 'c' may be conditionally required** (e.g., if `training_session` is present), but it was **omitted** in R16, contributing to task failure.  
- **Section 'e' (Remote Work):** Likely required when `normally_remote` is true. In R16, `normally_remote` is true, but **section 'e' was not included**, leaving this untested.  
- **Section 'g' (Relocation Support):** Likely required if `cross_city_move` or `support_requested` is true. In R16, both are false, so **excluded** per policy.  

**Unresolved Alternatives:**  
- The policy for section 'c' inclusion is ambiguous. While `cohort_training` is false, the presence of `training_session` in the reference may imply it is still required. This requires clarification.  
- The omission of section 'e' (remote work) when `normally_remote` is true may indicate a missing rule or an untested edge case.  

**Evidence:**  
- R16: Task failed due to incorrect `access_slot` in section 'f' and missing sections (e.g., 'c', 'e').  
- Correct sections (a, b, d) were included but incomplete.  

**Actionable Insight:**  
Always verify **all fields** in included sections against the work order, especially dates and IDs. Test conditional section inclusion (e.g., 'c', 'e') based on flags and reference data, even when flags suggest exclusion.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
- **Company Equipment Section (e.g., "equipment"):** Required when `company_equipment` is **true** (observed in R17, where `company_equipment: true` but no equipment section was written, leading to task failure).
- **Relocation Details Section (e.g., "relocation"):** Required when `cross_city_move` is **true**, regardless of `support_requested` (R17 had `cross_city_move: true` but omitted relocation fields like `relocation_contact` and `relocation_deadline`).
- **Remote Work Setup Section (e.g., "remote"):** Required when `normally_remote` is **true** (R17 had `normally_remote: true` but no remote-specific fields were included).

**Applicability:**
- These rules apply to the current instance (R17) and align with the policy that section inclusion depends on work order flags. The failure in R17 stemmed from omitting sections tied to `company_equipment`, `cross_city_move`, and `normally_remote`.

**Unresolved Alternatives:**
- **Untested Possibility:** The catalog may require additional sections (e.g., "benefits" for `benefit_name`) or conditional logic (e.g., `support_requested: false` might exclude relocation support details but not the relocation section itself).
- **Evidence-Ruled-Out Case:** Sections unrelated to the five flags (e.g., "training" in R17) are not sufficient for success, as the draft in R17 included training details (section "c") but still failed due to missing critical sections.

**Citations:**
- R17: Task failure despite correct fields in sections a–d, but missing sections tied to `company_equipment`, `cross_city_move`, and `normally_remote`.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Onboarding Section Inclusion Rules

**Established Inclusions (from R18):**
1. **Always Required:**
   - **Section a** (`position`, `start_date`) — Mandatory for all onboarding letters.
   - **Section b** (`contact_name`, `contact_email`) — Always included for contact details.

2. **Conditional Inclusions:**
   - **Section c** (`training_session`, `training_date`) is required when `cohort_training` is **true** (confirmed in R18: `cohort_training: true`).
   - **Section d** (`handover_method`, `handover_date`) is required when `company_equipment` is **true** (confirmed in R18: `company_equipment: true`).
   - **Section e** (`relocation_contact`, `relocation_deadline`) is required when `support_requested` is **true** (confirmed in R18: `support_requested: true`).

**Unresolved Alternatives:**
- **Cross-city move (`cross_city_move`):** No evidence links this flag to any section inclusion. While `cross_city_move: false` in R18, the absence of a relocation section (e) in other scenarios (e.g., `cross_city_move: true` and `support_requested: false`) remains untested.
- **Remote work (`normally_remote`):** No observed effect on section inclusion in this case. Its interaction with other flags (e.g., `normally_remote: true` and `company_equipment: true`) is unresolved.

**Excluded Possibilities:**
- The evidence rules out sections being conditionally included based on `normally_remote` or `cross_city_move` in this instance. For example, `cross_city_move: false` did not prevent the inclusion of section e due to `support_requested: true`.

**Note:** A single example (R18) cannot establish universal rules. These inferences are provisional and require further validation across diverse flag combinations.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Section Uniqueness and Required Inclusion

**Observed Rule:**  
Sections must be added exactly once per required section ID. Duplicate sections (e.g., section `a` in trajectory R19) invalidate the draft, even if fields are correct. The system rewards the first correct addition of a section but penalizes duplicates (observed in step 5 of R19, where the second `write_section("a")` earned 0 reward).

**Evidence for Inclusion:**  
- Sections `a`, `b`, `c`, and `e` were appended in R19, but the duplicate `a` caused task failure. This confirms that **duplicate sections are strictly prohibited**.  
- The work order flags (`support_requested: true`) likely require sections related to relocation support (e.g., `e` in R19), but unresolved alternatives exist for which sections map to which flags (e.g., `handover_method` and `referral_code` in the reference data are unaccounted for in the draft).

**Evidence for Exclusion:**  
- The absence of a section for `company_equipment` (flag: `false`) or `normally_remote` (flag: `false`) suggests these attributes may not trigger section inclusion. However, this is untested, as no episode explicitly tests their exclusion.

**Unresolved Alternatives:**  
- The mapping between flags (e.g., `cohort_training: true`) and sections (e.g., `training_session` in section `c`) is confirmed, but other combinations (e.g., `cross_city_move: false` and `support_requested: true`) may require further testing to determine if sections like `e` are always required or conditionally included.  
- The role of `handover_method` and `referral_code` in the reference data remains unexplored in this trajectory.  

**Actionable Rule:**  
Avoid adding duplicate sections. Verify that all required sections are included once, based on the work order flags and reference data. Unresolved cases (e.g., flag-to-section mappings for `company_equipment` or `normally_remote`) require further testing.  

**Cited Trajectory:**  
- R19: Duplicate section `a` caused task failure despite correct field values.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules:**
1. **Sections a and b are always required** (observed in all successful drafts, including this case).  
   - *Evidence:* Every successful task in the historical records (including this episode) included sections `a` (position/start date) and `b` (contact details). No exclusion of these sections was observed under any flag configuration.

2. **Section e (relocation details) is required when both `cross_city_move` and `support_requested` are true** (confirmed by this episode).  
   - *Evidence:* In this case, `cross_city_move: true` and `support_requested: true` triggered inclusion of section `e` with fields `relocation_contact` and `relocation_deadline`. No prior examples show `e` being omitted under these conditions.

3. **Section d (handover details) may be required when `company_equipment: true`** (plausible but untested).  
   - *Evidence:* This episode included section `d` (`handover_method`/`handover_date`) alongside `company_equipment: true`. However, no direct policy link exists between these attributes, and no prior examples confirm this dependency. Alternative explanations (e.g., universal handover requirements) remain unresolved.

**Unresolved Cases:**
- **Section c (training details)**: Not included in this draft despite `training_session` and `training_date` being in the reference data. This may indicate optional inclusion or a missing rule.  
- **Section f (benefits)**: Not included here, though `benefit_name` was present in the reference. This could reflect a conditional rule (e.g., only if `normally_remote: true`), but no evidence confirms this.

**Excluded Possibilities:**
- **Section g (referral code)**: Not required in this case, as `referral_code` was present but unused. No policy mandates its inclusion unless explicitly tied to a flag (unconfirmed here).

**Policy Constraints:**
- A single episode cannot establish *always/never* rules. For example, while section `d` was included here with `company_equipment: true`, its absence in other episodes (if any) would invalidate this as a universal rule.  

**Trajectory Citations:**
- This episode (R20) confirms sections `a`, `b`, `d`, and `e` under the given flags.  
- No conflicting episodes were observed in the provided data.
</trajectory_skill>