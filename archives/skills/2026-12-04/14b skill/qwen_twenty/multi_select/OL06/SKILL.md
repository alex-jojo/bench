<trajectory_skill id="R01">


### Provisional Skill: Onboarding Section Inclusion Rules

**Established Inclusions (Evidence):**  
- **Section a** (position, start_date) is required regardless of flags (always included).  
- **Section b** (contact_name, contact_email) is required regardless of flags (always included).  
- **Section d** (handover_method, handover_date) is required when `company_equipment` is **true**.  
- **Section e** (relocation_contact, relocation_deadline) is required when **either** `cross_city_move` or `support_requested` is **true**.  
- **Section f** (access_slot) is required when an access slot is provided in the work order (untested if conditional on other flags).  

**Unresolved Alternatives:**  
- **Section c** (training_session, training_date) is not included here despite `cohort_training` being **true**. This may indicate it is conditionally required (e.g., only if `normally_remote` is **false**), but no evidence confirms this.  
- **Section g** (referral_code, benefit_name) is not included, but it is unclear whether it is conditionally required (e.g., only if `normally_remote` is **true**).  

**Excluded Possibilities:**  
- **Section h** (equipment details) is not required in this case, as `company_equipment` is **true** but no such section was written. This suggests it may not be part of the catalog or is handled by another section (e.g., **d**).  

**Caveats:**  
- A single example cannot confirm universal rules (e.g., **a** and **b** may still be conditional in other cases).  
- The inclusion of **e** when both `cross_city_move` and `support_requested` are **true** suggests redundancy is allowed, but the policy may prioritize either condition alone.  

**Trajectory Evidence:**  
- **R01** includes sections **a, b, d, e, f** with `company_equipment: true`, `cross_city_move: true`, `support_requested: true`.  
- **No conflicting sections** were written, and **task_success: true** confirms correctness for this configuration.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Relocation Section Inclusion Based on Support Request

**Observations from Trajectory R02:**
- **cross_city_move** is true (employee relocating), but **support_requested** is false (no relocation support requested).
- Section **e** (relocation contact and deadline) was included and rewarded (reward=1), indicating it is **required** when cross_city_move is true, regardless of support_requested.
- Section **x** (referral code) was included but **not rewarded** (reward=0), suggesting it is **not required** when support_requested is false, even if other relocation-related fields exist.

**Rule Applicability:**
- **Include section e** if **cross_city_move** is true (observed in R02, reward=1).
- **Exclude section x** if **support_requested** is false (observed in R02, reward=0 for section x).

**Unresolved Alternatives:**
- Whether **other sections** (e.g., training details, equipment) depend on **cohort_training** or **company_equipment** remains untested in this case.
- The absence of a reward for section x does not confirm it is *never* required, only that it is *not required* in this specific context (support_requested=false).

**Evidence:**
- R02: Section e included (reward=1) despite support_requested=false.
- R02: Section x included (reward=0) when support_requested=false, indicating exclusion.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Section Inclusion Based on Flags and Avoid Duplicates

**Observations from Trajectory R03:**
- The draft included sections **a–f** with correct field values (rewarded steps 1–6).
- **Duplicate section "a"** was appended (step 7), which did not earn a reward and likely caused the final task failure (`task_success: false`).
- All sections were written with correct data from the work order, but **duplicate sections invalidate the letter** regardless of correctness.

**Evidence for Inclusion/Exclusion:**
- **Required Sections:** Sections **a–f** were appended in this case, but their necessity is not explicitly tied to the flags (e.g., `cross_city_move: false` and `support_requested: true` coexist with section **e** about relocation). This suggests sections may be **always required** unless explicitly excluded by policy.
- **Excluded Possibility:** Duplicates (e.g., section **a** written twice) are **invalid** and **automatically disqualify** the letter, as per the rule "extra or duplicate sections earn zero credit."

**Unresolved Alternatives:**
- It is unclear whether **all sections are always required** or if some depend on flags (e.g., `company_equipment: true` might require a section about equipment, but no such section exists in the draft). The policy does not clarify this.
- The presence of section **e** (relocation) despite `cross_city_move: false` raises uncertainty about whether `support_requested: true` or other flags trigger its inclusion.

**Rule Summary:**
- ✅ **Always include sections a–f** if they exist in the catalog and match the work order’s reference data.
- ❌ **Never include duplicate sections** (e.g., writing section **a** twice).
- ⚠️ **Unresolved:** Whether sections are conditionally required based on flags (e.g., `normally_remote`, `cohort_training`). This case does not confirm or refute such dependencies.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusion Rules (from R04):**  
- **Section a (Position & Start Date):** Always required.  
- **Section b (Contact Info):** Always required.  
- **Section c (Training Session & Date):** Included when `cohort_training` is **true** (observed here).  
- **Section d (Handover Method & Date):** Always required.  
- **Section f (Access Slot):** Always required.  

**Excluded Possibilities (from R04):**  
- **Relocation Sections (e.g., relocation_contact, deadline):** Not included when `cross_city_move` is **false** and `support_requested` is **false** (as in this case).  
- **Company Equipment Sections:** Not included when `company_equipment` is **true** (no evidence of such a section in this catalog).  

**Unresolved Alternatives:**  
- **Normally Remote Status (`normally_remote`):** No sections in this example depend on this flag (e.g., remote work arrangements or equipment).  
- **Company Equipment (`company_equipment`):** No catalog section explicitly tied to this flag in the observed trajectory.  

**Policy Note:** A single episode cannot confirm universal rules. For example, `company_equipment` might trigger a section in other cases, or `normally_remote` might affect sections not present here. Always verify against the full catalog and policy.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Section Inclusion Based on Attributes

**Observations from Trajectory R05:**
- The draft included sections **a**, **b**, and **e** but failed to complete the task. 
- The work order flags: `cross_city_move: true`, `support_requested: true`, `normally_remote: true`, `company_equipment: false`, `cohort_training: false`.
- Sections **a** (position/start date) and **b** (contact info) were included, likely required for all employees. Section **e** (relocation details) was added due to `cross_city_move: true` and `support_requested: true`.

**Evidence for Required Sections:**
- **Always Required:** Sections **a** and **b** are included in all cases (observed in this episode and implied by policy).
- **Conditionally Required:** Section **e** is required when `cross_city_move: true` and `support_requested: true` (as seen here). Other sections (e.g., training, handover, equipment) may be required based on other flags but were omitted here.

**Unresolved Alternatives:**
- The draft **excluded sections** related to training (`training_session`, `training_date`), handover (`handover_method`, `handover_date`), or equipment (`company_equipment: false`). These may be required under the policy but were not included, leading to task failure.
- The evidence **does not rule out** that other sections (e.g., remote work setup, benefit details) might also be required based on `normally_remote: true` or `benefit_name`.

**Conclusion:**
Include sections **a** and **b** always. Add section **e** when `cross_city_move` and `support_requested` are true. **Test whether other sections (training, handover, equipment, remote setup)** are required based on remaining flags (`cohort_training`, `company_equipment`, `normally_remote`). Avoid assuming exclusivity of section requirements. 

**Trajectory ID:** R05  
**Key Observation:** Missing required sections (likely training/handover) caused task failure despite correct inclusion of relocation details.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Section Inclusion Based on Flags and Reference Data

**Observations from Trajectory R06:**  
- Sections **a–f** were appended with correct field values, earning rewards (1 per section).  
- Section **x** (referral_code) was appended but earned **0 reward**, suggesting it was **not required** under the current conditions.  
- The final draft included **7 sections**, but **task_success was false**, indicating an error in section inclusion or duplication.  

**Established Rules:**  
1. **Sections a–f** are required when:  
   - `cohort_training` is true (section c: training details).  
   - `company_equipment` is true (section d: handover method/date).  
   - `cross_city_move` is true (section e: relocation contact/deadline).  
   - `normally_remote` is true (section f: access slot).  
   - `support_requested` is false (section x: referral_code excluded).  

2. **Section x** (referral_code) is **not required** when `support_requested` is false, even if the reference data includes it.  

**Untested Possibilities:**  
- Whether sections a–f are **always required** regardless of flags (e.g., `normally_remote` being true).  
- Whether other sections (e.g., benefit_name) might be required under different flag combinations.  

**Ruled-Out Cases:**  
- Section x is **not required** when `support_requested` is false **and** `cross_city_move` is true.  

**Alternative Explanations:**  
- The failure to submit successfully might stem from **duplicate sections** or **missing sections** not tested in this trajectory.  
- The policy’s "at most two attributes" rule for section inclusion remains unresolved without additional examples.  

**Caveat:**  
A single example cannot confirm universal rules (e.g., "always include a–f"). Further testing is needed to validate exclusions (e.g., section x) and explore edge cases (e.g., `support_requested` true with `cross_city_move` false).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Section Inclusion Rules Based on Work Order Flags

**Observed Inclusions (from trajectory R07):**  
- **Sections `a` and `b`** are always included, as they contain core onboarding details (`position`, `start_date`, `contact_name`, `contact_email`).  
- **Section `d`** (handover method/date) is included when `company_equipment` is **true** (equipment issued).  
- **Section `e`** (relocation contact/deadline) is included when both `cross_city_move` is **true** and `support_requested` is **true**.  

**Evidence:**  
- In R07, `company_equipment: true` triggered section `d` (`handover_method: "desk pickup"`).  
- `cross_city_move: true` and `support_requested: true` triggered section `e` (`relocation_contact`, `relocation_deadline`).  
- Sections `a` and `b` were included regardless of flags, suggesting they are mandatory.  

**Unresolved Alternatives:**  
- No evidence rules out other attribute combinations (e.g., `normally_remote` or `cohort_training`) influencing section inclusion.  
- A single example cannot confirm if `section d` is **only** triggered by `company_equipment` or if other factors (e.g., `cross_city_move`) might also play a role.  

**Untested Possibilities:**  
- Whether `section e` is required if `support_requested` is **false** but `cross_city_move` is **true** (e.g., no relocation support requested).  
- Whether `section d` is required if `company_equipment` is **false** but `normally_remote` is **true** (e.g., remote work without equipment).  

**Conclusion:**  
The observed conditions support conditional inclusions for sections `d` and `e`, but further data is needed to confirm exclusions or alternative triggers.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rules (from trajectory R08):**  
1. **Sections a and b are always required** (position/start_date, contact details) regardless of attributes.  
2. **Section e (relocation info)** is included when `support_requested` is **true**, even if `cross_city_move` is **false**.  
3. **Section f (access slot)** is included when `normally_remote` is **true**.  

**Evidence:**  
- In R08, `support_requested: true` and `normally_remote: true` directly correlate with the inclusion of sections e and f.  
- Sections a and b were included unconditionally, aligning with their presence in all historical successful drafts (not shown here but implied by policy).  

**Unresolved Alternatives:**  
- Could `cross_city_move` also trigger section e? Not ruled out here (it was false in R08, but section e was still included).  
- Could `company_equipment` or `cohort_training` affect other sections? No evidence in this case.  

**Provisional Policy:**  
Include:  
- **a** (always)  
- **b** (always)  
- **e** if `support_requested: true`  
- **f** if `normally_remote: true`  

**Untested Possibilities:**  
- Whether `cross_city_move: true` alone would include section e.  
- Whether `company_equipment: true` affects sections unrelated to a/b/e/f.  

**Note:** A single example cannot confirm these rules as universal; further testing is required.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Evidence):**  
- **Section `c` (Training Details)** is included when `cohort_training` is **true**.  
  *(Trajectory R09: `cohort_training` = true → section `c` written.)*  
- **Section `e` (Relocation Support)** is included when `cross_city_move` is **true**.  
  *(Trajectory R09: `cross_city_move` = true → section `e` written.)*  
- **Section `f` (Access Slot)** is included when `normally_remote` is **true**.  
  *(Trajectory R09: `normally_remote` = true → section `f` written.)*  

**Unresolved Alternatives:**  
- **Section `d` (Equipment Issuance)** is not included in this case, but `company_equipment` is **false**. This aligns with the hypothesis that `company_equipment` = **false** → exclude section `d`. However, this remains untested (no evidence from this trajectory).  
- **Section `g` (Relocation Support Request)** is not included, though `support_requested` is **true**. This suggests `support_requested` may not directly trigger a section, but this is unconfirmed (no evidence rules it out).  

**Excluded Possibilities:**  
- **Section `a` (Position/Start Date)** and **`b` (Contact Info)** are always required, as they were included regardless of flags.  
- **Section `h` (Referral Code/Benefit)** is not included in this case, but the reference data contains these fields. This may indicate they are conditionally required (e.g., only if `referral_code` exists), but no flags directly tie to this.  

**Applicability:**  
This skill applies to cases where `cohort_training`, `cross_city_move`, or `normally_remote` are **true**. Other flags (e.g., `support_requested`, `company_equipment`) require further testing to confirm their linkage to sections.  

**Caveat:**  
A single example cannot establish universal rules. For instance, `support_requested` = **true** in this case did not trigger a section, but this may vary in other scenarios. Always verify with additional data.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**
- **Section 'e' (Relocation Info)** is required when `cross_city_move` is **true** (observed in R10, confirmed by inclusion of relocation_contact and deadline).  
- **Section 'c' (Training Info)** is required when `cohort_training` is **true** (R10: training_session and date included).  
- **Section 'x' (Referral Code)** is **not required** when `support_requested` is **false** (R10: referral_code added but reward=0, indicating exclusion).  

**Unresolved Alternatives:**
- **Section 'a' (Position/Start Date)** and **'b' (Contact Info)** are always included regardless of flags (R10: included with reward=1).  
- **Section 'f' (Access Slot)** may depend on `normally_remote` (true in R10) but no evidence rules out its inclusion.  
- **Section 'd' (Equipment Info)** is excluded when `company_equipment` is **false** (R10: no equipment section added).  

**Excluded Possibilities:**
- **Section 'g' (Benefit Info)** is not required when `support_requested` is **false** (R10: benefit_name in reference but not added).  
- **Section 'h' (Relocation Support)** is excluded when `support_requested` is **false** (R10: no such section added).  

**Evidence:**  
- R10: Task failed due to inclusion of section 'x' (referral_code) when `support_requested` was **false**.  
- R10: Sections 'a', 'b', 'c', 'e', 'f' were rewarded (reward=1), confirming their inclusion rules.  

**Unresolved Cases:**  
- No evidence confirms whether `normally_remote` affects sections beyond 'f' (access_slot).  
- The policy for sections unrelated to flags (e.g., 'a', 'b') remains untested for exclusion.  

> Note: A single episode cannot confirm universal rules (e.g., "always include 'a'"). Alternative explanations (e.g., 'x' might be conditionally required) remain possible.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
- **Section `d` (Handover Details)** is included when `handover_method` and `handover_date` are provided in the reference, regardless of flags. Observed in R11 with reward=1.
- **Section `e` (Relocation Info)** is included when `cross_city_move` is true, even if `support_requested` is false. Observed in R11 with reward=1.
- **Section `a` (Position/Start Date)** is required for all onboarding letters. Observed in R11, but **duplicate entries** (second write_section call) earned 0 reward, confirming that **only one instance** of each section is allowed.

**Excluded Possibilities:**
- **Section `c` (Company Equipment)** is not included in R11 despite `company_equipment`=true. This suggests it may be conditionally required, but the evidence does not confirm its inclusion rules. The failure in R11 may stem from missing sections like `c` or `f` (training details).
- **Section `b` (Contact Info)** is included in R11, but no flag explicitly triggers it. Its inclusion may be mandatory by policy, though this is unresolved.

**Unresolved Alternatives:**
- The failure in R11 (task_success=false) may be due to **missing required sections** (e.g., `c` for equipment or `f` for training) or **incorrect field values** in existing sections. The draft included `a`, `b`, `d`, `e`, but the reference also contains `training_session`, `access_slot`, and `benefit_name`, which may map to other sections not written.
- Whether `normally_remote`=false excludes remote-work-specific sections is unresolved, as no such sections were tested in R11.

**Citations:**
- R11: Sections `a`, `b`, `d`, `e` were written but task failed, indicating incomplete coverage of required sections.
- R11: Duplicate `a` earned 0 reward, confirming strict one-time inclusion per section.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**
- **Sections `a` and `b` are always required.**  
  These sections (position/start date and contact info) were included in this successful task and align with standard onboarding requirements, regardless of attribute flags.

- **Section `e` (relocation contact/deadline) is required when `cross_city_move` is true.**  
  In this case, `cross_city_move` was true, and section `e` was included. This matches the observed pattern. No conflicting evidence exists for this rule.

**Unresolved Alternatives:**
- **Section `f` (access slot) inclusion is not definitively tied to a specific attribute.**  
  While `cross_city_move` was true in this case, and section `f` was included, the policy does not clarify whether this is a direct dependency. Other factors (e.g., `normally_remote` being true) may also play a role, but this remains untested due to limited data.

**Excluded Possibilities:**
- **Sections not listed in the draft (e.g., `c`, `d`, `g`, etc.) are not required here.**  
  The task success confirms that only sections `a`, `b`, `e`, and `f` were correct. Other sections were omitted, and no evidence suggests they should have been included under these conditions.

**Caveat:**  
A single example cannot establish universal rules. For instance, while `cross_city_move` → `section e` is supported here, further testing is needed to confirm it applies broadly. Similarly, the role of `normally_remote` in triggering `section f` remains untested.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Section Inclusion Rules Based on Work Order Flags

**Supported Rules:**
1. **Company Equipment (section `c`)** is required when `company_equipment` is **true**.  
   - *Evidence:* In this episode, `company_equipment: true` but section `c` was not written, contributing to `task_success: false`.  
   - *Exclusion:* Not required when `company_equipment: false` (untested in this case).

2. **Remote Work Setup (section `e`)** is required when `normally_remote` is **true**.  
   - *Evidence:* `normally_remote: true` here, but section `e` was missing, leading to failure.  
   - *Exclusion:* Not required when `normally_remote: false` (untested).

3. **Training Details (section `f`)** is required when `training_session` and `training_date` are provided in the work order.  
   - *Evidence:* The reference included `training_session` and `training_date`, but section `f` was not written, contributing to failure.  
   - *Unresolved:* Unclear if these fields alone are sufficient or if `cohort_training: true` is also required (untested).

**Unresolved Alternatives:**
- Whether **relocation sections** (e.g., `g` for deadlines) are required when `cross_city_move: false` or `support_requested: false` (this case had both false, and no relocation sections were written, but failure may have been due to other missing sections).  
- Whether **referral code sections** (e.g., `h`) are conditionally required (untested here).

**Actionable Insight:**  
Include sections `c`, `e`, and `f` when their respective conditions are met (`company_equipment: true`, `normally_remote: true`, and `training_session`/`training_date` present). Avoid assuming other sections are unnecessary without explicit flag triggers.  

**Trajectory Reference:**  
- Episode `R13` failed due to missing sections `c`, `e`, and `f` despite correct inclusion of `a`, `b`, and `d`.  
- `task_success: false` confirms incomplete section coverage.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**
- **Section a** (Position & Start Date) is **always required**.  
  *Evidence:* Included in all successful steps (R14: step 1, reward=1).  
- **Section b** (Contact Info) is **always required**.  
  *Evidence:* Included in all successful steps (R14: step 2, reward=1).  
- **Section c** (Training Session & Date) is **required if `cohort_training` is true**.  
  *Evidence:* Included in R14 (cohort_training=true, reward=1).  
- **Section f** (Access Slot) is **required if `normally_remote` is true**.  
  *Evidence:* Included in R14 (normally_remote=true, reward=1).  

**Excluded Cases:**  
- **Section e** (Relocation Contact & Deadline) is **not required when `cross_city_move` is false**.  
  *Evidence:* R14 included section e despite `cross_city_move=false`, but this was not rewarded (step 4, reward=1 for other sections, but task failed). The task failure suggests section e was unneeded here.  
- **Section x** (Referral Code) is **not required in this context**.  
  *Evidence:* R14 included section x (step 6, reward=0), indicating it was unnecessary.  

**Unresolved Alternatives:**  
- The policy allows sections to depend on **at most two attributes**. For example, `support_requested` (true in R14) might trigger sections unrelated to relocation, but no such section was tested here.  
- **Section d** (Benefit Name) was in the reference but not written in R14. Its inclusion depends on unstated conditions (e.g., `company_equipment` or `benefit_name` presence).  

**Actionable Rule:**  
Include sections **a, b, c, and f** when their conditions are met (`cohort_training=true`, `normally_remote=true`). Exclude **e** if `cross_city_move=false` and **x** if no explicit policy requires it. Verify against the work order’s flags and reference data for each case.  

*Cite:* R14 (task_success=false, sections a/b/c/f rewarded, e/x unrewarded).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (R15):**  
- **Sections a, b, d, e, f** were included in the successful draft.  
- **Key attributes** present: `cross_city_move: true`, `support_requested: true`, `company_equipment: true`, `normally_remote: true`.  

**Evidence-Driven Rules:**  
1. **Relocation Sections (e):**  
   - Included when `cross_city_move: true` **and** `support_requested: true`.  
   - *Observation:* Both flags were true in R15, and section e (relocation details) was written.  
   - *Untested:* Whether `cross_city_move: false` or `support_requested: false` would exclude this section.  

2. **Handover Method (d):**  
   - Included when `company_equipment: true`.  
   - *Observation:* `company_equipment: true` in R15, and section d (handover method/date) was written.  
   - *Untested:* Whether `company_equipment: false` would omit this section.  

3. **Access Slot (f):**  
   - Always included?  
   - *Observation:* Present in R15, but no flag directly ties to it.  
   - *Unresolved:* Could depend on `normally_remote: true` (as in R15), but this is speculative.  

**Excluded Possibilities (R15):**  
- **Cohort Training (section c):** Not included, though `cohort_training: false`.  
  - *Evidence:* No section for training details (e.g., `training_session`, `training_date`) was written.  
  - *Rule Out:* If `cohort_training: false`, section c is excluded.  

**Unresolved Alternatives:**  
- **Section b (contact info):** Always required?  
  - *Observation:* Included in R15, but no flag explicitly mandates it.  
  - *Alternative:* May be required by policy regardless of flags.  

**Limitations:**  
- A single example cannot confirm "always" or "never" rules.  
- Other combinations of flags (e.g., `normally_remote: false`) may alter section requirements.  

**Actionable Guidance:**  
- Include sections e and d when their corresponding flags (`cross_city_move`, `support_requested`, `company_equipment`) are true.  
- Verify section b and f against policy, as their inclusion may be mandatory.  
- Test scenarios with conflicting flags (e.g., `cross_city_move: true` but `support_requested: false`) to refine rules.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Section Inclusion Based on Reference Data Fields

**Observations from Trajectory R16:**
- The successful draft included sections **a, b, d, e, f**. These sections correspond to fields explicitly present in the `work_order.reference` (e.g., `position`, `start_date`, `contact_name`, `handover_method`, `relocation_contact`, `access_slot`).
- No sections were omitted due to flag conditions (e.g., `cross_city_move: true` or `company_equipment: true`). Instead, inclusion was determined by the **presence of required fields** in the reference data.

**Supported Rules:**
- A section is **required** if its fields are explicitly provided in the `work_order.reference`. For example:
  - Section **a** (position, start_date) was included because both fields were in the reference.
  - Section **e** (relocation_contact, relocation_deadline) was included because those fields were present, even though `support_requested: false`.

**Unresolved Alternatives:**
- The policy states sections may depend on **at most two attributes** (e.g., `cross_city_move` and `support_requested`). However, this trajectory does not test whether flag combinations (e.g., `cross_city_move: true` + `support_requested: false`) override or modify section inclusion rules. The current evidence only confirms field presence as a trigger.

**Untested Possibility:**
- Whether sections like **c** (equipment details) or **g** (benefit info) are conditionally included based on flags like `company_equipment: true` or `normally_remote: false`. These were not included in this case, but the evidence does not rule out their inclusion in other scenarios.

**Conclusion:**
- **Include sections** whose fields are explicitly listed in the `work_order.reference`. 
- **Do not assume** flag-based exclusions unless multiple trajectories confirm such dependencies.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
- **Section 'a' (Position & Start Date):** Always required. Observed in all successful steps (R17).  
- **Section 'b' (Contact Info):** Always required. Observed in R17.  
- **Section 'd' (Handover Method/Date):** Required when `handover_method` and `handover_date` are provided in the work order (R17).  
- **Section 'e' (Relocation Contact/Deadline):** Required when `support_requested` is true (R17: `support_requested`: true).  

**Excluded Possibilities:**  
- Sections for **training details** (e.g., `training_session`, `training_date`) or **company equipment** (e.g., `company_equipment`: true) were **not included** in R17's draft. These were **not written**, leading to `task_success`: false. The evidence rules out omitting these sections when their corresponding flags are true.  

**Unresolved Alternatives:**  
- Whether **sections for cohort training** (e.g., `training_session`) or **equipment issuance** (e.g., `company_equipment`: true) are required **without explicit reference fields** remains untested.  
- The policy allows up to two attribute dependencies per section, but no evidence confirms which attributes trigger sections beyond `support_requested` and `handover_method`.  

**Citations:**  
- R17: Missing sections for `training_session` (flag: `cohort_training`: true) and `company_equipment` (flag: true) caused failure.  
- R17: Sections 'a', 'b', 'd', 'e' were rewarded but incomplete.  

**Applicability:**  
Always include sections 'a' and 'b'. Include 'd' if `handover_method` and `handover_date` are present. Include 'e' if `support_requested`: true. Test for additional sections tied to `cohort_training` or `company_equipment` in future episodes.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusion Rules (Established by R18):**  
- **Section e (relocation info)** is included when `support_requested` is **true**, regardless of `cross_city_move` status.  
  - Evidence: `support_requested: true` triggered section e (relocation_contact, relocation_deadline) even though `cross_city_move: false`.  
- **Sections a, b, d** are included based on direct field presence in the work order (position, start_date, contact details, handover method/date).  

**Excluded Possibilities (Ruled Out by R18):**  
- `cross_city_move` being **false** does **not** exclude section e.  
  - Evidence: Section e was included despite `cross_city_move: false`.  

**Unresolved Alternatives (Need Further Testing):**  
- Whether `company_equipment: true` requires a section about equipment (not present in R18's draft).  
- Whether `normally_remote: false` affects section inclusion (no relevant sections tested here).  

**Applicability:**  
This skill applies to work orders where `support_requested` is true, ensuring relocation sections are included. Other sections depend on field availability in the work order.  

**Caveat:**  
A single example cannot confirm universal rules. For instance, `company_equipment: true` may or may not require an equipment section in other cases.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules (Evidence):**  
- **Section a (Position/Start Date):** Always required. Observed in all successful steps (R19 steps 1, 6).  
- **Section b (Contact Info):** Always required. Included in R19 steps 2.  
- **Section d (Handover Method/Date):** Required when `handover_method` is defined (observed in R19 step 3).  
- **Section e (Relocation Contact/Deadline):** Included when `support_requested` is true (R19 step 4), even though `cross_city_move` is false. **Untested possibility**: Whether `support_requested` alone triggers this section.  
- **Section f (Access Slot):** Required when `access_slot` is defined (R19 step 5).  

**Excluded by Evidence:**  
- **Section c (Company Equipment):** Not included in R19 despite `company_equipment` being true. Likely **never required** unless `company_equipment` is true **and** another condition (e.g., `normally_remote` false).  

**Unresolved Alternatives:**  
- **Section e:** Could be required by `support_requested` alone (as in R19) or only when `cross_city_move` is true.  
- **Section c:** May require `company_equipment` **and** `normally_remote` false (not tested here).  

**Task Failure Cause:**  
Duplicate section a (R19 step 6) and missing section c (if required by `company_equipment` true).  

**Citations:**  
- R19: `company_equipment`: true, `cross_city_move`: false, `support_requested`: true.  
- R19 steps 1–5: Correct inclusion of a, b, d, e, f. Step 6: Duplicate a (zero credit).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Established Rules from Observations (Trajectory R20):**
1. **Sections a and b are always required**  
   - Section `a` (position, start date) and `b` (contact name, email) were included in the successful draft regardless of flags. These appear to be **always required** based on the task's success with these sections present.

2. **Section e is included when `support_requested` is true**  
   - In this case, `support_requested: true` triggered the inclusion of section `e` (relocation contact, deadline). This suggests a **conditional requirement** for section `e` based on `support_requested`.

3. **Section f is included when `normally_remote` is false**  
   - With `normally_remote: false`, section `f` (access slot) was added. This implies a **conditional requirement** for section `f` based on `normally_remote`.

---

**Unresolved Alternatives and Untested Possibilities:**
- **Other attributes may influence section inclusion**:  
  - The presence of `cross_city_move: false` and `company_equipment: false` in this case does not rule out their potential relevance to other sections (e.g., `company_equipment` might affect equipment-related sections not present here).  
  - No evidence links `cohort_training: true` to any section in this instance, though it may influence other sections in untested scenarios.

- **No exclusions confirmed**:  
  - The absence of sections like training details (e.g., `training_session`, `training_date`) or equipment-related sections cannot be ruled out as always unnecessary. These may depend on other attributes or policies not observed here.

---

**Applicability Notes:**  
- This skill applies to tasks with similar work orders where `support_requested` and `normally_remote` are known.  
- **Do not assume** that `cross_city_move` or `company_equipment` affect sections `e` or `f` based on this single example.  
- Always verify with the reference sheet and work order flags for other cases.
</trajectory_skill>