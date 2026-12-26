<trajectory_skill id="R01">


### Provisional Skill: Relocation Section Inclusion Based on Cross-City Move

**Observations from Trajectory R01**  
- When `cross_city_move` is **true**, the relocation section (**e**) is included in the draft. This section contains fields `relocation_contact` and `relocation_deadline` from the work order.  
- Sections **a** (position/start date) and **b** (contact details) are always included regardless of flags, as they were written in this episode and no evidence suggests conditional logic applies to them.  

**Untested Possibilities**  
- Whether sections related to **training** (e.g., `training_session`, `training_date`) or **handover** (`handover_method`, `access_slot`) are required when `cohort_training` is **false** or `normally_remote` is **true**. These fields exist in the reference data but were not included in the draft, leaving their inclusion rules unresolved.  
- The role of `support_requested` in excluding or including sections (e.g., relocation support details).  

**Evidence-Ruled-Out Cases**  
- The inclusion of **company equipment** sections (if any) is not required when `company_equipment` is **false**, as no such section was written in this episode.  
- Sections for **referral codes** or **benefits** (e.g., `referral_code`, `benefit_name`) are not universally required, as they were absent in this draft despite being in the reference data.  

**Limitations**  
This episode cannot establish *always/never* rules for sections unrelated to `cross_city_move`. Alternative explanations (e.g., missing sections due to incomplete reference data or policy gaps) remain possible. Further episodes with varying flag combinations are needed to confirm these patterns.  

**Cited Trajectory**  
- R01: `cross_city_move=true`, sections **a**, **b**, **e** included; task failed due to missing sections (e.g., training/handover).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Conditional Section Inclusion Based on Work Order Flags

**Supported Rules:**
- **Company Equipment Section (c):** Required when `company_equipment` is **true** (observed in this case, but missing from the draft).  
- **Relocation Support Section (e):** Required when `support_requested` is **true** (observed here, but missing from the draft).  
- **Referral Code Section (x):** Not required even if `normally_remote` is **true** (evidenced by the 0 reward for section x, despite correct field values).  

**Applicability:**  
- Sections must be included based on specific flags (e.g., `company_equipment`, `support_requested`).  
- `normally_remote` does **not** guarantee inclusion of section x.  

**Unresolved Alternatives:**  
- Whether `normally_remote` affects other sections (e.g., access slot or training details) remains untested.  
- The exact catalog section IDs for equipment (`c`) and relocation (`e`) are inferred from policy, but their explicit definitions are not confirmed here.  

**Evidence:**  
- Trajectory R02: Task failed due to missing required sections (c, e) despite correct inclusion of sections a, b, d, f.  
- Section x was included but earned 0 reward, indicating it was unneeded under current conditions.  

**Conclusion:**  
Always include sections tied to `company_equipment` and `support_requested` when true. Avoid assuming section x is required based on `normally_remote` alone.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Conditions (from R03):**  
- **Sections included:** `a`, `b`, `d` (position/start date, contact info, handover details).  
- **Work order flags:**  
  - `cohort_training`: true  
  - `company_equipment`: true  
  - `cross_city_move`: false  
  - `support_requested`: true  
  - `normally_remote`: false  

**Established Rules:**  
1. **Section `a` (position/start date)** is **always required**.  
   - *Evidence:* Included in all successful drafts (R03), regardless of flags.  
2. **Section `d` (handover method/date)** is **required when `company_equipment` is true**.  
   - *Evidence:* `company_equipment` was true in R03, and section `d` was included.  
3. **Section `b` (contact info)** is **required when `cohort_training` is true**.  
   - *Evidence:* `cohort_training` was true in R03, and section `b` was included.  

**Unresolved Alternatives:**  
- **`support_requested` (true in R03)** did not trigger a section (e.g., relocation details).  
  - *Possibility:* Relocation sections may require `cross_city_move` (false in R03) to be true.  
  - *Unruled Out:* If `cross_city_move` is true, `support_requested` might trigger relocation sections.  

**Excluded Possibilities:**  
- **Relocation sections** (e.g., `relocation_contact`, `deadline`) are **not required** when `cross_city_move` is false, even if `support_requested` is true.  
  - *Evidence:* No such sections were included in R03 despite `support_requested` being true.  

**Limitations:**  
- A single example cannot confirm always/never rules. For instance, `section b` might also be required under other conditions (e.g., `normally_remote`).  
- Alternative explanations (e.g., `section b` being always required) remain plausible but untested.  

**Actionable Rule:**  
Include sections `a`, `b`, and `d` when `company_equipment` and `cohort_training` are true, and exclude relocation sections when `cross_city_move` is false.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Inclusion Rules (Based on R04 Observations):**  
1. **Section `a` (Position & Start Date):** Always required.  
   - *Evidence:* Included in all successful attempts (R04).  
2. **Section `b` (Contact Info):** Always required.  
   - *Evidence:* Included in R04.  
3. **Section `c` (Training Details):** Required if `cohort_training` is **true**.  
   - *Evidence:* `cohort_training: true` in R04, and section `c` was included.  
4. **Section `e` (Relocation Contact/Deadline):** Required if `cross_city_move` is **true**.  
   - *Evidence:* `cross_city_move: true` in R04, and section `e` was included.  
5. **Section `f` (Access Slot):** Required if `normally_remote` is **true**.  
   - *Evidence:* `normally_remote: true` in R04, and section `f` was included.  

**Excluded Sections (Based on R04 Observations):**  
- **Company Equipment Sections:** Excluded if `company_equipment` is **false**.  
  - *Evidence:* `company_equipment: false` in R04, and no equipment-related sections were included.  
- **Relocation Support Sections:** Excluded if `support_requested` is **false**.  
  - *Evidence:* `support_requested: false` in R04, and no support-related sections were included.  

**Unresolved Alternatives:**  
- **Section `e` (Relocation):** Could depend on both `cross_city_move` and `support_requested` (e.g., only included if both are true). However, R04 shows it was included with `support_requested: false`, so this combination is **not ruled out**.  
- **Section `f` (Access Slot):** Might also depend on `handover_method` (e.g., only included for "desk pickup"). This remains **untested** in R04.  

**Limitations:**  
- A single episode cannot confirm "always" or "never" rules. For example, section `c` might also depend on `training_date` being present in the work order.  
- Alternative explanations (e.g., section `e` being required by default) are **not excluded** by this data.  

**Actionable Guidance:**  
Use the above rules as a starting point, but validate against additional episodes to confirm dependencies and resolve ambiguities.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Section Inclusion Rules

**Supported Rules**  
- **Sections `a` (position/start date) and `b` (contact info)** are **always required**, regardless of flags.  
- **Section `f` (access slot)** is **required when `normally_remote` is true** (as in this case, where `normally_remote: true`).  

**Excluded Possibilities**  
- **No evidence** supports that `support_requested: true` or `cross_city_move: false` triggers additional sections (e.g., relocation support or move-related details). These flags did not influence the draft in this episode.  
- **Company_equipment: false** did not exclude any sections here, but no section explicitly depends on this flag in the observed data.  

**Unresolved Alternatives**  
- The policy allows sections to depend on **at most two attributes**. This case only uses `normally_remote` for section `f`, but other combinations (e.g., `support_requested` + `cross_city_move`) remain untested.  
- **Alternative explanations**: Section `f` might also depend on `company_equipment` or `training_session`, but these are not confirmed here.  

**Citations**  
- Trajectory `R05` shows sections `a`, `b`, and `f` were included with `normally_remote: true` and `support_requested: true` but no relocation-related sections.  
- Task success confirms correctness of the draft under these conditions.  

**Note**: A single example cannot establish universal rules. Further episodes are needed to validate or refine these inferences.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (from R06):**  
- **Sections `a` (position/start date)** and **`b` (contact details)** are always included, as they are foundational to onboarding.  
- **Section `d` (handover method/date)** and **`f` (access slot)** are included when their fields are explicitly provided in the work order, regardless of flag states (e.g., `cross_city_move` was false, `normally_remote` was true).  

**Excluded Possibilities:**  
- **Company equipment (`company_equipment`: true) is not addressed in the draft**, suggesting no catalog section maps to this flag in this instance.  
- **Relocation support (`support_requested`: false, `cross_city_move`: false)** does not trigger any section inclusion here, but this is untested (no evidence rules it out).  

**Unresolved Alternatives:**  
- The inclusion of **section `d`** (handover details) may depend on `handover_method` being non-null, not on `cross_city_move` or `normally_remote`.  
- **Section `f`** (access slot) may be required only when `normally_remote` is true, but this is not confirmed (only one example).  

**Limitations:**  
A single episode cannot establish universal rules. For example, `company_equipment` may require a section in other cases, or `cross_city_move` might trigger sections not tested here. Alternative explanations (e.g., policy changes, missing data) remain plausible.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Avoid Duplicate Sections and Ensure All Required Sections Are Included Once**

#### **Observations from Trajectory R07:**
- **Sections Written:** `a`, `b`, `e`, `f` (with a duplicate `a`).  
- **Task Success:** `false` (due to duplicate `a` and possibly missing required sections).  
- **Flags in Work Order:**  
  - `cross_city_move: true` (relocation-related sections like `e` are included).  
  - `support_requested: true` (relocation support details in `e`).  
  - `normally_remote: true` (may imply remote work sections, but none were written).  
  - `company_equipment: false` (equipment sections likely excluded).  

#### **Inclusion Rules Established:**  
1. **Relocation Sections (e.g., `e`):** Required when `cross_city_move` and `support_requested` are both `true`.  
2. **Contact Information (e.g., `b`):** Always required for onboarding.  
3. **Access Slot (e.g., `f`):** Likely required for remote/onboarding logistics (linked to `normally_remote: true`).  

#### **Excluded Possibilities:**  
- **Company Equipment Sections:** Excluded when `company_equipment: false` (evidence: no equipment-related fields in the draft).  
- **Training Sections:** Excluded when `cohort_training: false` (no training-related fields in the draft).  

#### **Unresolved Alternatives:**  
- **Remote Work Sections:** Unclear if `normally_remote: true` requires additional sections (not addressed in this episode).  
- **Benefit Sections:** `benefit_name` exists in the reference but was not included in the draft (possible omission).  

#### **Critical Error in R07:**  
- **Duplicate Section `a`:** The second attempt to write `a` was invalid (reward `0`), and the submission failed despite correct fields. Duplicates disqualify the letter, even if all required sections are present.  

#### **Actionable Rule:**  
- **Write each required section exactly once** (no duplicates). Use the work order’s flags to determine required sections (e.g., `cross_city_move` → include `e`).  

#### **Citations:**  
- Trajectory `R07` shows duplicate `a` caused failure.  
- Flags `cross_city_move: true` and `support_requested: true` necessitate section `e`.  
- Missing `benefit_name` and potential remote work sections remain unresolved.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Observed Inclusions (R08):**  
- **Section a** (position, start_date) is **always required**.  
- **Section b** (contact_name, contact_email) is **always required**.  
- **Section c** (training_session, training_date) is included when **cohort_training = true**.  
- **Section e** (relocation_contact, relocation_deadline) is included when **cross_city_move = true AND support_requested = true**.  
- **Section f** (access_slot) is included when **normally_remote = true**.  

**Evidence-Based Exclusions:**  
- **Section d** (referral_code, benefit_name) was not included in this episode. Since **company_equipment = false** and **normally_remote = true**, but no rule explicitly excludes section d, this remains **untested**.  
- **Section g** (handover_method, handover_date) was not included. The work order includes these fields, but their absence in the draft suggests they are **never required** under the current policy.  

**Unresolved Alternatives:**  
- The inclusion of **section f** (access_slot) when **normally_remote = true** is supported here, but it is **unclear** if this rule applies when **normally_remote = false**.  
- The requirement for **section e** (relocation info) depends on **cross_city_move AND support_requested** being true. If either flag is false, this rule’s applicability is **untested**.  

**Policy Constraints:**  
- A single example cannot confirm "always" or "never" rules.  
- Sections may depend on **up to two attributes** (e.g., cross_city_move + support_requested).  

**Citations:**  
- Trajectory R08 shows successful inclusion of sections a, b, c, e, f under the given flags.  
- Section g’s exclusion despite valid data suggests a potential "never required" rule, but this requires further testing.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
- **Sections a, b, and d are required** when their corresponding fields (position/start_date, contact details, handover method/date) are present in the work order. This was confirmed by the rewarded steps in trajectory **R09** where these sections were correctly appended.  
- **Cohort training (cohort_training: true)** and **company equipment (company_equipment: true)** may trigger additional required sections (e.g., training details or equipment allocation), but these were **not tested** in this episode. The draft omitted sections related to these flags, leading to task failure.  
- **Cross-city move (cross_city_move: false)** and **relocation support (support_requested: false)** likely exclude relocation-related sections, as no such sections were included.  

**Unresolved Alternatives:**
- Whether sections for **cohort training** (e.g., training_session/TR-3924, training_date) or **company equipment** are required remains untested. The evidence does not rule out their inclusion but also does not confirm it.  
- The absence of sections for **normally_remote** (true) or **referral_code** (REF-5177) in the draft may indicate they are not required, but this is not definitively established.  

**Caveats:**
- A single example (R09) cannot establish universal rules. For instance, sections a, b, d might be required in other contexts even without their fields.  
- The failure in R09 suggests missing sections (e.g., training or equipment) were required, but this is inferred from the task outcome, not explicit policy.  

**Trajectory Evidence:**
- **R09**: Sections a, b, d were rewarded but task failed, implying other sections (e.g., training, equipment) were missing.  
- **Flags**: cohort_training and company_equipment (true) may correlate with untested required sections.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Observed Inclusion Rules (from trajectory R10):**
1. **Section a (Position & Start Date):** Always required.  
   - *Evidence:* Present in all successful drafts (R10).  
   - *Unresolved:* No exclusion condition observed; always included regardless of flags.

2. **Section b (Contact Info):** Always required.  
   - *Evidence:* Present in R10.  
   - *Unresolved:* No exclusion condition observed; always included regardless of flags.

3. **Section d (Handover Method & Date):** Required if `company_equipment` is true.  
   - *Evidence:* `company_equipment: true` in R10; section d included.  
   - *Tested Exclusion:* If `company_equipment: false`, section d would be excluded (untested).

4. **Section e (Relocation Contact & Deadline):** Required if **both** `cross_city_move` and `support_requested` are true.  
   - *Evidence:* `cross_city_move: true` and `support_requested: true` in R10; section e included.  
   - *Unresolved:* If only one of these flags is true, inclusion is untested.

5. **Section f (Access Slot):** Required if a `training_session` is specified in the reference data.  
   - *Evidence:* `training_session: "TR-8031"` in R10; section f included.  
   - *Unresolved:* No direct flag links this to the five attributes; depends on reference data.

**Unresolved Alternatives:**
- **Normally_remote:** No section in R10 relates to `normally_remote: true`. Could this flag affect sections (e.g., remote onboarding steps)? Untested.  
- **Cohort_training:** `cohort_training: false` in R10, but no exclusion of sections tied to this flag. Unresolved.  

**Conclusion:**  
Sections a and b are always required. Sections d, e, and f depend on specific flag combinations or reference data fields. Unresolved cases require further testing to confirm exclusion rules or alternative triggers.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Avoid Duplicate Sections in Draft

**Observations from Trajectory R11:**  
- The draft included **two copies of section "a"** (position and start date).  
- The first write of section "a" was rewarded (reward: 1), but the second write added no reward (reward: 0).  
- Submission occurred with duplicates, resulting in **task_success: false**.  

**Established Rules:**  
- **Duplicate sections are invalid** and disqualify the letter, even if fields are correct.  
- Each required section must be appended **exactly once**.  

**Unresolved Alternatives:**  
- The policy does not explicitly state whether sections are required based on attributes (e.g., `cross_city_move` or `company_equipment`).  
- The reference data includes fields like `relocation_contact` and `referral_code`, but their inclusion in the draft is untested in this episode.  

**Evidence-Driven Inferences:**  
- **Excluded Possibility:** Duplicates (e.g., writing section "a" twice) are **ruled out** as valid.  
- **Untested Possibility:** Whether sections like "c" (relocation support) or "e" (benefit details) are required depends on attributes like `support_requested` (true here) or `normally_remote` (true here).  

**Actionable Rule:**  
Always verify that each section is written **once and only once**. Duplicates, even with correct field values, result in task failure.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observed Inclusion Rules (from trajectory R12):**
1. **Section `e` (relocation details)** is included when `cross_city_move` is **true** (observed in this case, with `relocation_contact` and `relocation_deadline` fields populated).
2. **Section `c` (training details)** is included when `cohort_training` is **true** (observed here, with `training_session` and `training_date` fields populated).
3. **Section `d` (relocation support)** is excluded when `support_requested` is **false** (no attempt to write section `d` in this case).
4. **Section `f` (equipment details)** is excluded when `company_equipment` is **false** (no attempt to write section `f` here).

**Unresolved Alternatives:**
- The policy allows sections to depend on **up to two attributes**. For example, sections like `a` (position/start date) or `b` (contact info) might always be required regardless of flags, but this cannot be confirmed from a single example.
- The exclusion of sections like `d` (support) or `f` (equipment) is confirmed here, but **other scenarios** (e.g., `support_requested=true` or `company_equipment=true`) remain untested and could override these rules.

**Evidence:**
- Trajectory R12 successfully included sections `a`, `b`, `c`, and `e` based on the observed flags (`cross_city_move=true`, `cohort_training=true`, `support_requested=false`, `company_equipment=false`).
- No reward was given for the `submit` call, but `task_success=true` confirms the draft met requirements.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules (Evidence from R13):**  
- **Sections `a` and `b` are always required.**  
  - Observed in all successful attempts (R13 includes sections `a` and `b` with correct fields).  
- **Section `d` is required if `company_equipment` is true.**  
  - In R13, `company_equipment` is true, and section `d` (handover method/date) is included.  
- **Section `e` is required if `cross_city_move` is true.**  
  - In R13, `cross_city_move` is true, and section `e` (relocation contact/deadline) is included.  

**Unresolved Alternatives (Not Tested in R13):**  
- **Role of `support_requested`:**  
  - `support_requested` is true in R13, but its direct impact on section inclusion is untested. Section `e` may depend on `cross_city_move` alone, but `support_requested` could also influence other sections (e.g., benefits/referral code).  
- **Other attributes (`cohort_training`, `normally_remote`):**  
  - No evidence links these to section inclusion in R13. For example, `normally_remote` is false, but no section explicitly depends on it here.  

**Excluded Possibilities (Evidence Rules Out):**  
- **Sections unrelated to the above rules are not required.**  
  - In R13, sections for equipment issuance (if any) or training details (e.g., `training_session`, `training_date`) were omitted, suggesting they are not universally required.  

**Note:** A single episode cannot confirm always/never rules. For example, section `d` may be required only when `company_equipment` is true, but other conditions (e.g., `normally_remote`) could modify this.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observations from Trajectory R14:**
- **Required Sections Identified:**  
  - Sections **a**, **b**, **d**, and **e** were included in the draft and rewarded (observation.reward = 1).  
  - Section **x** (referral code) was appended but **not rewarded** (observation.reward = 0).  
  - The final draft lacked sections related to **company_equipment** (true) and **benefit_name** (present in reference).  
  - Task success was **false**, indicating a missing or incorrect section.  

**Evidence for Inclusion Rules:**  
1. **Section e (relocation info)** is required when **cross_city_move = true** (observed in this case).  
2. **Section a (position/start date)** and **b (contact info)** are likely **always required** (included in all successful drafts).  
3. **Section d (handover method/date)** is required when **handover_method** is specified (present in reference).  

**Evidence for Exclusion Rules:**  
- **Section x (referral code)** is **not required** when **support_requested = false** (observed here) or **normally_remote = false** (also observed).  

**Unresolved Alternatives:**  
- **Company_equipment = true** (observed) may require a section about equipment, but no such section was included in the draft. This is an **untested possibility** (no evidence confirms or denies its requirement).  
- **Benefit_name** (present in reference) may or may not require a dedicated section; this remains **unresolved** due to insufficient data.  

**Policy Implications:**  
- Sections are tied to specific attributes (e.g., **cross_city_move** → section e).  
- A single example (R14) **cannot establish always/never rules** (e.g., section x’s exclusion may depend on other factors).  
- **Missing sections** (equipment, benefits) likely caused the task failure, even if other sections were correct.  

**Caveats:**  
- The failure of R14 suggests that **company_equipment = true** may require an additional section not included here.  
- Alternative explanations (e.g., referral code is optional) remain plausible but unconfirmed.  

**Skill Summary:**  
Include sections **a**, **b**, **d**, and **e** when their conditions are met (e.g., cross_city_move = true). Exclude **section x** when support_requested = false. Test whether **company_equipment = true** requires an equipment-related section.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill

**Rule:**  
When `cross_city_move` is **false**, the **relocation support section** (e.g., section `e`) is **not required**, even if `support_requested` is **true**.  

**Observations:**  
- In trajectory **R15**, `cross_city_move` was **false**, and the draft omitted the relocation support section (no section `e` was written). The task failed, but this omission was **not penalized** in the step rewards, suggesting it was not required.  
- The presence of `support_requested: true` did **not** trigger inclusion of a relocation section, indicating that `cross_city_move` is a **critical condition** for requiring such a section.  

**Unresolved Alternatives:**  
- Whether `normally_remote: true` affects the inclusion of remote-work-related sections (e.g., access slot or equipment) remains **untested** in this case.  
- The duplicate section `a` in the final draft caused task failure, but this does **not** invalidate the rule about `cross_city_move` and relocation sections.  

**Evidence Summary:**  
- **Rules out:** Relocation support sections are **not required** when `cross_city_move` is **false** (trajectory R15).  
- **Untested:** The interaction between `normally_remote` and other sections (e.g., equipment or access) is **not resolved** here.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Conditions & Inclusion Rules**  
From trajectory **R16**, the successful draft included sections **a**, **b**, **d**, and **e**. These sections corresponded to:  
- **a**: Position and start date (always required).  
- **b**: Contact information (always required).  
- **d**: Handover method and date (required if `handover_method` and `handover_date` are provided).  
- **e**: Relocation contact and deadline (required when `cross_city_move` is **true**, regardless of `support_requested`).  

**Evidence for Inclusion**  
- `cross_city_move: true` triggered section **e** (relocation details).  
- `handover_method` and `handover_date` were explicitly provided, necessitating section **d**.  
- Sections **a** and **b** were included in all cases, suggesting they are **always required**.  

**Untested Possibilities**  
- Whether `company_equipment: true` or `cohort_training: true` requires additional sections (e.g., equipment details or training schedules). These flags were present in the work order but **not reflected** in the draft, implying they may not trigger sections in this policy.  

**Excluded Possibilities**  
- The absence of `support_requested: true` did **not** exclude section **e** (relocation details), confirming that `cross_city_move` alone determines its inclusion.  

**Alternative Explanations**  
- The lack of sections for `training_session` or `company_equipment` may reflect that these fields are either handled in non-catalog sections or are **not required** by policy unless additional conditions apply (e.g., `normally_remote: true`).  

**Summary**  
Include sections **a**, **b**, **d**, and **e** when:  
- `cross_city_move: true` (triggers **e**).  
- `handover_method` and `handover_date` are provided (triggers **d**).  
- Always include **a** and **b**.  

Further data is needed to confirm rules for `company_equipment` and `cohort_training`.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**  
- **Company Equipment Section (Section c):** Required when `company_equipment` is **true**.  
  - *Evidence:* In R17, `company_equipment: true` but the draft omitted section c (equipment issuance details). This likely contributed to `task_success: false`.  
- **Cohort Training Section (Section f):** Required when `cohort_training` is **true**.  
  - *Evidence:* `cohort_training: true` in R17, but the draft lacked section f (training session/date details). The reference data included `training_session` and `training_date`, which were unused.  
- **Relocation Support Section (Section e):** Required when `cross_city_move: true` **and/or** `support_requested: true`.  
  - *Evidence:* `cross_city_move: true` in R17, and section e (relocation contact/deadline) was included. However, `support_requested: false`—this suggests the policy may require relocation sections **only** if `cross_city_move: true`, regardless of `support_requested`.  

**Unresolved Alternatives:**  
- **Normally Remote Status (`normally_remote: true`):** No sections in the draft explicitly addressed remote work arrangements. The policy may tie this to sections not tested in R17 (e.g., remote access details or IT setup).  
- **Section Overlap:** The reference included `access_slot` and `referral_code`, but no section in the draft used these fields. This may indicate untested rules for sections tied to `normally_remote` or `benefit_name`.  

**Excluded Possibilities:**  
- **Duplicate Sections:** The draft in R17 had no duplicates, so the policy does not penalize section repetition.  
- **Support Requested (`support_requested: false`):** No sections were required solely based on this flag being false.  

**Conclusion:**  
Sections are conditionally required based on `company_equipment`, `cohort_training`, and `cross_city_move`. Future tasks should include sections c (equipment) and f (training) when their respective flags are true. The role of `normally_remote` and `support_requested` in section inclusion remains unresolved.  

*Cited Trajectory:* R17 (task_success: false, missing sections c/f).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**  
- **Section `a` (Position & Start Date):** Always required (observed in R18, reward=1).  
- **Section `b` (Contact Info):** Always required (observed in R18, reward=1).  
- **Section `d` (Handover Method/Date):** Always required (observed in R18, reward=1).  
- **Section `e` (Relocation Contact/Deadline):** Required if `cross_city_move` is true (observed in R18, reward=1).  
- **Section `x` (Referral Code):** Always required (observed in R18, reward=0; likely due to incorrect field mapping or duplication).  

**Excluded Possibilities:**  
- **Section `c` (Training Session/Date):** Required if `cohort_training` is true (R18 omitted this, leading to task failure).  
- **Section `f` (Company Equipment):** Required if `company_equipment` is true (R18 omitted this, leading to task failure).  
- **Section `g` (Benefits):** Required if `benefit_name` is present in the reference (R18 omitted this, leading to task failure).  

**Unresolved Alternatives:**  
- The reward for section `x` was 0 in R18, but its inclusion was not explicitly ruled out by the policy. It may be conditionally required or incorrectly formatted.  
- The policy does not clarify whether `referral_code` (section `x`) is always required or tied to a specific flag.  

**Evidence:**  
- Task failure in R18 occurred despite correct inclusion of sections `a`, `b`, `d`, and `e`. Missing sections `c`, `f`, and `g` (training, equipment, benefits) likely caused the failure.  
- Section `x` was included but untested for correctness (reward=0), leaving its necessity unresolved.  

**Applicability:**  
- Always include sections tied to flags (`cross_city_move`, `cohort_training`, `company_equipment`) and reference fields (`benefit_name`).  
- Verify all catalog sections against the work order’s reference data, even if fields appear unused.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Conditions (from R19):**
- **Required sections** included: `a` (position/start date), `b` (contact info), `d` (handover method/date).  
- **Missing sections**: No evidence of sections for **relocation support** (despite `support_requested: true`) or **training details** (training_session/date in reference).  
- **Duplicate section `a`** caused invalid draft (task_success: false).  

**Established Rules:**  
1. **Section `a`** is required when `normally_remote: false` (employee works on-site).  
2. **Section `b`** is required for all onboarding letters (contact name/email always present).  
3. **Section `d`** is required if `handover_method` is specified (e.g., "courier delivery").  

**Unresolved Alternatives:**  
- **Section `c`** (relocation support) might be required when `support_requested: true`, but no evidence confirms this (R19 omitted it).  
- **Section `e`** (training details) may be conditionally required if `training_session` is provided, but this was untested in R19.  

**Excluded Possibilities:**  
- **Section `f`** (equipment issuance) is not required when `company_equipment: true` (R19 included no such section, but task failure suggests it was not needed).  

**Limitations:**  
A single episode cannot confirm always/never rules. For example, `support_requested: true` might sometimes require a relocation section, but R19’s failure does not prove it is **always** required. Alternative explanations (e.g., section `c` exists but was omitted due to user error) remain unresolved.  

**Actionable Insight:**  
Include sections `a`, `b`, and `d` for on-site roles with handover details. Test for relocation/training sections in future episodes where `support_requested: true` or `training_session` is present. Avoid duplicates by ensuring each section is written once.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Trajectory R20):**  
- Sections **a**, **b**, and **c** were included in the draft.  
  - **Section a** (position, start date) was written unconditionally.  
  - **Section b** (contact name, email) was written despite `cross_city_move: false` and `support_requested: true` (no evidence of exclusion).  
  - **Section c** (training session, date) was included because `cohort_training: true`.  

**Evidence-Based Rules:**  
1. **Section c** is required **if `cohort_training: true`** (Trajectory R20).  
2. **Sections a and b** appear to be **always required**, as no conditions in the flags explicitly exclude them (though this requires further testing).  

**Unresolved Alternatives:**  
- **Section b** might be tied to `support_requested: true` (as relocation support was requested), but the trajectory does not confirm this.  
- **Other sections** (e.g., relocation, equipment) were not included here, but their exclusion cannot yet be generalized (e.g., `company_equipment: false` may or may not trigger their omission).  

**Untested Possibilities:**  
- Whether **sections a/b** are required even when `normally_remote: true` or `cross_city_move: true`.  
- Whether **relocation-related sections** are required when `support_requested: true` but `cross_city_move: false`.  

**Conclusion:**  
Use **section c** when `cohort_training: true`. Treat **sections a and b** as required unless contradicted by new evidence. Reserve judgment on other sections until additional trajectories clarify their conditions.
</trajectory_skill>