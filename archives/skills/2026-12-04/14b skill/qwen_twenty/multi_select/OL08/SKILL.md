<trajectory_skill id="R01">


### Provisional Skill: Onboarding Section Inclusion Rules

**Established Inclusions**  
- **Section `e`** (relocation details) is required when `cross_city_move` is **true** (observed in trajectory R01). This aligns with the presence of `relocation_contact` and `relocation_deadline` in the work order.  
- **Sections `a` and `b`** (position/start date, contact info) were included in this case, but their inclusion cannot be confirmed as universal or conditional on the observed attributes (no counterexamples provided).  

**Excluded Possibilities**  
- The `company_equipment` flag being **true** does not trigger any section inclusion in this case (no section references equipment issuance).  
- The `support_requested` flag being **false** does not exclude sections related to relocation support (e.g., no evidence of a "relocation support" section being omitted here).  

**Unresolved Alternatives**  
- Sections `a` and `b` may be **always required** (as in this case), but this cannot be confirmed without additional examples where they might be omitted.  
- Other attributes (e.g., `normally_remote`, `cohort_training`) may influence section inclusion but are not tested here.  

**Caveat**  
A single successful episode (R01) cannot establish universal rules. For example, sections `a` and `b` might be required only under specific conditions not observed here. Further data is needed to confirm these patterns.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules:**
- **Sections `a` (position/start date), `b` (contact info), `e` (relocation details), and `f` (access slot)** are required when:
  - `cross_city_move` is **true** (employee relocating)
  - `support_requested` is **true** (relocation support requested)
  - `normally_remote` is **true** (remote work usual)
- **Section `x` (referral code)** is **not required** under these conditions (observed as incorrect in this case).

**Evidence:**
- Trajectory `R02` included sections `a`, `b`, `e`, `f`, and `x`. The task failed (`task_success: false`), but the reward for `x` was `0`, indicating it was **unneeded**. Correct sections (`a`, `b`, `e`, `f`) had rewards of `1`.
- Flags: `cross_city_move: true`, `support_requested: true`, `normally_remote: true` align with the inclusion of relocation (`e`) and remote-work-related (`f`) sections.

**Unresolved Alternatives:**
- The policy allows **at most two attributes** to determine section inclusion. This case uses three (`cross_city_move`, `support_requested`, `normally_remote`), but no conflicting data exists to rule out this combination.
- **Section `x`** might be conditionally required in other scenarios (e.g., if `referral_code` is non-null), but this example cannot confirm or refute that.

**Excluded Possibilities:**
- Sections for `cohort_training` or `company_equipment` (flags: `false`) were not included, consistent with their absence in the draft.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (from trajectory R03):**  
- **Sections `a` and `b`** were included regardless of flag states. These likely correspond to **mandatory baseline sections** (e.g., position/start date and contact details).  
- **Section `e`** (relocation support details) was included because `support_requested` was **true**.  

**Policy Alignment:**  
- **Always required:** Sections `a` and `b` (basic employee info).  
- **Conditionally required:** Section `e` when `support_requested` is **true**.  

**Unresolved Alternatives:**  
- The absence of sections for `company_equipment` (true) or `cross_city_move` (false) suggests these flags may not directly trigger section inclusion in this policy. However, this case does not test whether other flags (e.g., `company_equipment`) might require additional sections.  
- No evidence confirms whether `normally_remote` or `cohort_training` affect section inclusion.  

**Evidence-Based Rules:**  
- ✅ **Include `e`** if `support_requested` is **true** (observed in R03).  
- ❌ **Exclude `e`** if `support_requested` is **false** (not tested here).  
- ⚠️ **Do not assume** other flags (e.g., `company_equipment`) require sections; this case does not confirm or refute such links.  

**Limitations:**  
This single example cannot establish **always/never** rules for other flags. Alternative explanations (e.g., `cross_city_move` influencing `e`) remain possible but untested.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules (Evidence-Based):**  
1. **Section a (Position & Start Date):** Always required.  
   - *Evidence:* Included in all successful steps (R04, step 1).  

2. **Section b (Contact Info):** Always required.  
   - *Evidence:* Included in all successful steps (R04, step 2).  

3. **Section c (Training Details):** Required if `cohort_training` is true.  
   - *Evidence:* Included in R04 (cohort_training = true).  

4. **Section e (Relocation Support):** Required if `support_requested` is true.  
   - *Evidence:* Included in R04 (support_requested = true).  

**Unresolved Cases:**  
- **Section f (Access Slot):** Inclusion depends on `normally_remote` (false in R04). However, the field value was incorrect (date mismatch), causing task failure.  
  - *Observation:* Section f was included in R04, but the error was a data entry mistake, not a policy violation.  
  - *Unresolved:* Is section f required only when `normally_remote` is false? No evidence rules this out, but the error suggests strict field accuracy is critical.  

**Excluded Possibilities:**  
- **Section d (Equipment Issuance):** Not included in R04 (company_equipment = false).  
  - *Evidence:* No attempt to write section d, aligning with company_equipment = false.  

**Key Takeaway:**  
Sections a, b, c, and e are reliably included based on attribute flags. Section f requires careful field validation, as its inclusion may depend on `normally_remote`, but incorrect data (e.g., date errors) will fail the task even if the section is correctly added.  

**Trajectory Cited:** R04 (task_success = false due to section f's incorrect access_slot).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Section Inclusion Based on Flags

**Evidence from Trajectory R05:**
- **Sections a (position/start date), b (contact info), c (training details), d (handover), and e (relocation)** were included in the draft.  
- **Flags** present: `cohort_training=true`, `company_equipment=true`, `cross_city_move=true`, `support_requested=false`, `normally_remote=true`.  
- **Observations**:  
  - Section **c** (training) was included when `cohort_training=true`.  
  - Section **e** (relocation) was included when `cross_city_move=true` (though `support_requested=false` might suggest exclusion, but this was not enforced here).  
  - Section **d** (handover) was included when `company_equipment=true`.  
  - Sections **a** and **b** were included unconditionally (always required).  

**Unresolved Alternatives:**  
- **Untested Possibility**: Sections related to `normally_remote=true` (e.g., remote setup instructions) or `benefit_name`/`referral_code` (e.g., benefits section) might be required but were not included in this draft.  
- **Evidence-Ruled Out**: Sections unrelated to the flags (e.g., relocation support) were excluded when `support_requested=false`.  

**Applicability:**  
- Sections are included if at least one of their associated flags is true.  
- Always-required sections (a, b) are mandatory regardless of flags.  

**Limitation:**  
- A single example (R05) cannot confirm or refute rules about other sections (e.g., benefits, remote setup). Alternative explanations for task failure (e.g., missing sections) remain unresolved.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Onboarding Section Inclusion Based on Mandatory Fields

**Supported Rules:**  
- Sections **a**, **b**, **d**, and **f** are **always required** in the onboarding letter when the work order includes fields like `position`, `start_date`, `contact_name`, `contact_email`, `handover_method`, `handover_date`, and `access_slot`.  
  - *Evidence:* In trajectory **R06**, these sections were included and rewarded (`reward: 1` for each), leading to a successful submission (`task_success: true`).  

**Applicability:**  
- These sections are **not conditional** on flags like `company_equipment`, `cross_city_move`, or `normally_remote` in this instance.  
  - *Observation:* Despite `company_equipment: true` and `normally_remote: true`, no additional sections were required beyond **a**, **b**, **d**, and **f**.  

**Unresolved Alternatives:**  
- **Untested possibilities:** Other sections (e.g., `c`, `e`, or `g`) may be required in different scenarios (e.g., if `support_requested: true` or `cohort_training: true`).  
- **Excluded possibilities:** The evidence does not rule out that sections **a**, **b**, **d**, or **f** might be optional in cases where their corresponding fields are absent from the work order.  

**Caveat:** A single successful episode cannot confirm universal rules. Future cases must validate whether these sections are consistently required across varying flags and reference data.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (from trajectory R07):**  
- **Sections a (position/start_date)** and **b (contact details)** are **always required**, regardless of flags.  
- **Section e (relocation contact/deadline)** is included when **support_requested = true** (employee requested relocation support).  
- **Section f (access slot)** is included when **normally_remote = true** (employee usually works remotely).  

**Exclusions (evidence rules out):**  
- Sections related to **cohort training** (e.g., training_session/training_date) are **not required** when **cohort_training = false**.  
- Sections related to **company equipment** are **not required** when **company_equipment = false**.  
- **Cross_city_move = false** does not trigger relocation sections (e.g., section e is included due to *support_requested*, not *cross_city_move*).  

**Unresolved Alternatives (not tested in this case):**  
- Could **section f** (access slot) be required for other reasons (e.g., *cross_city_move* or *company_equipment*)?  
- Are there other attributes (e.g., *referral_code* or *benefit_name*) that might conditionally include sections?  

**Applicability:**  
This skill applies to work orders where **support_requested** and **normally_remote** flags are explicitly set. Other flags (e.g., *cohort_training*, *company_equipment*) do not trigger sections in this instance.  

**Citations:**  
- Trajectory R07: Task success with sections a, b, e, f included.  
- Flags: `support_requested = true`, `normally_remote = true`, others false.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Conditions and Section Inclusion:**
- **Sections `a` (position, start_date)** and **`b` (contact_name, contact_email)** were included in all cases observed (this episode). These sections likely represent **always-required** information (basic employee details).
- **Section `d` (handover_method, handover_date)** was included when `company_equipment` was true (equipment issued) and `cross_city_move` was true (employee relocating). This suggests a possible **conditional requirement** for `d` when both flags are true.
- **Section `e` (relocation_contact, relocation_deadline)** was included when `cross_city_move` was true and `support_requested` was true. This implies a **conditional requirement** for `e` when both flags are true.
- **Section `f` (access_slot)** was included when `normally_remote` was true (employee works remotely). This hints at a **conditional requirement** for `f` when `normally_remote` is true.

**Unresolved Alternatives:**
- The evidence does not confirm whether sections `d`, `e`, or `f` are required under other combinations of flags (e.g., `company_equipment` true but `cross_city_move` false, or `normally_remote` false). These remain **untested possibilities**.
- The policy allows sections to depend on **at most two attributes**, but no explicit rules were observed in this episode. Further testing is needed to validate or refute these provisional patterns.

**Cited Evidence:**
- Trajectory `R08` (task_success: true) included sections `a`, `b`, `d`, `e`, `f` with the following flags:  
  `company_equipment`: true, `cross_city_move`: true, `support_requested`: true, `normally_remote`: true.  
- All written sections matched the work_order's reference data, confirming correctness for this case.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Relocation Section Inclusion

**Observations Establish:**  
When `cross_city_move` is **true**, the section containing *relocation_contact* and *relocation_deadline* (section `e`) is included in the draft. This is supported by trajectory **R09**, where `cross_city_move: true` correlated with the correct inclusion of section `e` with fields from the work order.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** Sections unrelated to relocation (e.g., training details, equipment issuance) are **not** required when `cohort_training: false` and `company_equipment: false`, as seen in this case. The draft omitted sections for training or equipment, which aligns with these flags being false.  
- **Untested:** Whether other attributes (e.g., `normally_remote: true`) trigger additional sections (e.g., remote work guidelines) remains unresolved. The draft in **R09** did not include such sections, but this could reflect incomplete logic rather than a definitive exclusion.

**Alternative Explanations Reserved:**  
The failure of **R09** may stem from missing sections tied to other attributes (e.g., `handover_method` or `referral_code`). The current evidence does not confirm whether these fields map to required sections, leaving their inclusion as unresolved.  

**Applicability:**  
In future tasks, if `cross_city_move` is true, prioritize section `e` with *relocation_contact* and *relocation_deadline*. For other attributes, verify catalog rules explicitly before adding or omitting sections.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Section Inclusion Rules Based on Attributes

**Observed Inclusions/Exclusions:**  
- **Section e (Relocation Contact/Deadline)** was included in the draft despite `cross_city_move: false`. This contradicts the policy, as relocation details are likely required only when `cross_city_move` is true.  
- **Section x (Referral Code)** was included but earned 0 reward, indicating it is **not required** under the current conditions (e.g., no explicit flag ties it to `support_requested` or other attributes).  
- **Company Equipment (unmentioned in draft)**: `company_equipment: true` suggests a section about equipment issuance should be included, but no such section was written.  

**Untested Possibilities:**  
- Whether `support_requested: true` alone triggers a section about relocation support (e.g., even without `cross_city_move`).  
- Whether `normally_remote: false` (on-site role) affects inclusion of remote-work-related sections.  

**Evidence-Ruled-Out Cases:**  
- **Section e** is **excluded** when `cross_city_move: false`.  
- **Section x** is **excluded** when no referral-related flag is active.  

**Alternative Explanations:**  
- The policy might tie `support_requested` to a separate section (not `e`) that was omitted.  
- `company_equipment: true` may map to a section not yet identified in the catalog.  

**Trajectory ID:** R10  
**Key Observations:**  
- Incorrect inclusion of `e` and `x` when their conditions are unmet.  
- Missing sections tied to `company_equipment: true`.  

**Applicability:**  
- Always exclude `e` if `cross_city_move: false`.  
- Exclude `x` unless a referral-specific flag is true.  
- Investigate required sections for `company_equipment: true`.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules:**
1. **Always Required Sections**  
   - **Section a** (position, start_date): Included regardless of flags.  
   - **Section b** (contact_name, contact_email): Included regardless of flags.  
   - **Section f** (access_slot): Included regardless of flags (e.g., "2027-10-11 14:00 UTC" was present in reference data).  

2. **Conditionally Required Sections**  
   - **Section c** (training_session, training_date): Included **only if** `cohort_training` is **true** (observed in R11: `cohort_training: true`).  
   - **Section e** (relocation_contact, relocation_deadline): Included **only if** `cross_city_move` is **true** (observed in R11: `cross_city_move: true`).  

**Excluded Possibilities:**  
- **Company equipment** (`company_equipment: false`) and **relocation support** (`support_requested: false`) did not trigger any sections in this case. No evidence suggests these flags influence section inclusion here.  
- **Normally_remote** (`normally_remote: false`) did not affect section inclusion, as no remote-work-related section was present.  

**Unresolved Alternatives:**  
- The policy does not clarify if sections like `d` (equipment) or `g` (benefits) are conditionally included based on `company_equipment` or `benefit_name`. These remain untested in this instance.  
- The role of `referral_code` or `handover_method` in section inclusion is unspecified.  

**Citations:**  
- Trajectory R11 (task_success: true) confirms inclusion of sections a, b, c, e, f under the observed flags.  
- No conflicting evidence found in this episode.  

**Note:** A single example cannot establish universal rules. Alternative explanations (e.g., `access_slot` being mandatory for all hires) remain plausible.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Section Inclusion Based on Attributes

**Observed Inclusion Rules (Confirmed by Trajectory R12):**
- **Section a (Position & Start Date):** Always required, regardless of attributes.
- **Section b (Contact Info):** Always required, regardless of attributes.
- **Section c (Training Details):** Required when `cohort_training` is **true**.
- **Section e (Relocation Info):** Required when `cross_city_move` is **true**.
- **Section f (Access Slot):** Required when `normally_remote` is **false** (as in this case, `normally_remote` is false, and the section was included).

**Unresolved Alternatives:**
- **Section d (Company Equipment):** Not included in R12, though `company_equipment` is **true**. This suggests either:
  - The section is **not conditionally required** (e.g., always optional), or
  - The section's inclusion depends on **other attributes** (e.g., `support_requested` or `relocation_deadline`), which were not tested here.

**Evidence-Ruled-Out Possibilities:**
- **Section f (Access Slot) is not required when `normally_remote` is true.** This is supported by the inclusion of section f in R12 when `normally_remote` is false. However, this does **not** confirm that section f is **always** required when `normally_remote` is false (only that it was included in this case).

**Untested Possibilities:**
- Whether sections like **d (Company Equipment)** are required when `company_equipment` is true. The absence of section d in R12 (despite `company_equipment` being true) leaves this unresolved. No evidence confirms or denies its inclusion in such cases.

**Key Constraint:**
- A single example (R12) cannot establish **always/never** rules. For instance, while section c was included when `cohort_training` was true, this does not confirm it is **always** required in such cases. Alternative explanations (e.g., conditional on other attributes) remain possible.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observed Rules (Confirmed by R13):**  
1. **Section `a` (Position/Start Date)** is required when `start_date` is provided in the work order (always included here).  
2. **Section `b` (Contact Info)** is required when `contact_name` and `contact_email` are present (always included here).  
3. **Section `c` (Training Details)** is required if `training_session` and `training_date` are specified (always included here).  
4. **Section `e` (Relocation Info)** is required when `cross_city_move` is **true** (confirmed in R13: `cross_city_move: true` and section `e` was included).  

**Unresolved Alternatives:**  
- **Section `d` (Equipment Details)**: The work order has `company_equipment: true`, but section `d` was **not** included in the draft. This may indicate a missing rule (e.g., `company_equipment: true` → include `d`), but this case is untested.  
- **Section `f` (Relocation Support)**: The work order has `support_requested: true`, but section `f` was **not** included. This may imply a dependency on `support_requested`, but this is unconfirmed.  

**Excluded Possibilities:**  
- **Section `g` (Remote Work Policy)**: Not required here, as `normally_remote: false` (no evidence of inclusion when `normally_remote: true`).  

**Limitations:**  
- A single episode cannot confirm always/never rules. For example, `cross_city_move: true` → `section e` is **likely** required, but other cases may vary.  
- Missing sections (`d`, `f`) in R13 caused task failure, but their inclusion rules remain untested.  

**Actionable Rule (Provisional):**  
Include sections `a`, `b`, `c`, and `e` when their corresponding fields are present in the work order. Test section inclusion for `d` (equipment) and `f` (relocation support) based on `company_equipment` and `support_requested` flags in future episodes.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Section Inclusion Based on Company Equipment

**Observations:**  
In trajectory **R14**, the work order had `company_equipment: false`. The draft included **section x** (referral code), but its first write received **reward: 0**, and the final letter failed (`task_success: false`). This suggests **section x is not required when `company_equipment` is false**.

**Established Rules:**  
- **Section x** (referral code) is **excluded** when `company_equipment: false`.  
- Other sections (a, b, c, e, f) were rewarded (1) and likely required regardless of `company_equipment`.

**Untested Possibility:**  
Whether **section x** is required when `company_equipment: true` remains untested in this instance. The evidence only rules out its inclusion when `company_equipment: false`.

**Alternative Explanations:**  
- The failure might stem from other missing sections, but the reward breakdown indicates **section x** was the sole invalid addition.  
- No explicit policy rules were provided for section x, so this conclusion relies on the observed reward and task failure.  

**Caveat:** A single example cannot confirm an "always" or "never" rule. Further testing with `company_equipment: true` is needed to validate section x's inclusion logic.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Section Inclusion and Duplication Rules

**Observed Rules from Trajectory R15:**
- **Section Duplication Prohibited:** Writing duplicate sections (e.g., section `a` twice) results in task failure. The first write of section `a` earned a reward, but the second write did not, and the final draft included the duplicate, which likely invalidated the task.  
  *Evidence:* The duplicate section `a` was appended after a valid first copy, and the final draft contained it, leading to `task_success: false` despite correct field values.

- **Relocation Section (`e`) Inclusion:** Section `e` (relocation details) was included when `support_requested: true` and `cross_city_move: false`. While this contradicts the intuitive expectation that relocation support might require a move, the evidence here shows it was included. However, this is **not a definitive rule** due to the single-episode limitation.  
  *Evidence:* Section `e` was written with `relocation_contact` and `relocation_deadline` fields, even though `cross_city_move: false`.

**Unresolved Alternatives:**
- **Company Equipment Section:** The `company_equipment: true` flag was not directly reflected in the draft. The absence of a section explicitly addressing equipment (e.g., a section for issued equipment details) remains untested.  
  *Unresolved:* No section in the draft explicitly references `company_equipment`, but the policy might require a section only under specific conditions (e.g., if equipment handover is part of `handover_method` in section `d`).

- **Remote Work Section:** The `normally_remote: true` flag was not directly tied to any section in the draft. Whether a remote setup section is required remains untested.  
  *Unresolved:* Section `f` (access slot) might relate to remote access, but its inclusion was not explicitly tied to `normally_remote` in the evidence.

**Conclusion:**  
Avoid duplicate sections and ensure each required section is written exactly once. The inclusion of section `e` under `support_requested: true` and `cross_city_move: false` is observed but not confirmed as a universal rule. Further episodes are needed to validate or refute these conditions.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rules (Established by R16):**  
1. **Section e (Relocation Details)** is included when `support_requested` is **true** (observed in R16 with `support_requested: true`).  
2. **Section c (Training Details)** is included when `cohort_training` is **true** (observed in R16 with `cohort_training: true`).  
3. **Sections a (Position/Start Date), b (Contact Info), and f (Access Slot)** are always included, regardless of flags (observed in R16 with no conditional dependencies).  

**Untested Possibilities:**  
- Whether `company_equipment: false` excludes sections about equipment (no such section was written in R16, but this cannot be confirmed as a rule from this data alone).  
- Whether `cross_city_move: false` excludes relocation-related sections (e.g., section e might be included even if `cross_city_move` is false, as seen in R16).  

**Excluded Cases (Evidence Rules Out):**  
- Sections unrelated to the written fields (e.g., no evidence of sections for `normally_remote` or `referral_code` being required).  

**Reservations:**  
- A single episode cannot confirm if `support_requested: true` **always** requires section e or if other factors (e.g., `cross_city_move`) might override this.  
- The absence of `company_equipment: true` does not definitively rule out equipment-related sections; further data is needed.  

**Actionable Guidance:**  
Include sections a, b, c, and f **always**. Include section e **if** `support_requested: true`. Do not assume other sections are required unless explicitly indicated by flags or reference data.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Onboarding Letter Section Inclusion

**Established Rules from Observations (R17):**  
- **Section c (Training Details)** is included when `cohort_training` is **true** (observed in this case).  
- **Section d (Handover Method/Date)** is included when `company_equipment` is **true** (observed here).  
- **Sections a (Position/Start Date), b (Contact Info), and f (Access Slot)** are included regardless of the flags, suggesting they are **always required**.  

**Unresolved Alternatives:**  
- The absence of sections related to `cross_city_move` or `support_requested` (both **false** here) does not confirm they are **never required**—other episodes might require them under different flag combinations.  
- The role of `normally_remote` (true here) in section inclusion remains untested, as no evidence links it to any section in this case.  

**Evidence-Based Inclusion/Exclusion:**  
- **Included:** Sections a, b, c, d, f (all fields matched reference data).  
- **Excluded:** No sections related to relocation support or cross-city move (flags false here).  
- **Untested Possibilities:** Sections for remote work setup or relocation support may be required in episodes where `normally_remote` or `support_requested` are **true**.  

**Note:** A single episode cannot confirm universal rules. For example, section c might be required only when `cohort_training` is true, but this must be validated across other episodes.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Inclusion Rules (from trajectory R18):**  
- **Section a** (position, start_date) is **always required**.  
- **Section b** (contact details) is **always required**.  
- **Section d** (handover method/date) is **always required** when `handover_method` and `handover_date` are present in the reference data.  
- **Section e** (relocation contact/deadline) is **required if `support_requested` is true**, regardless of `cross_city_move`.  
- **Section f** (access slot) is **always required** when `access_slot` is present in the reference data.  

**Evidence from R18:**  
- `support_requested`: true → Section e included.  
- `company_equipment`: true (but no equipment-related section added; unresolved).  
- `normally_remote`: true (access slot included, but no direct link to this flag).  

**Untested Possibilities:**  
- Whether `cross_city_move` affects sections (e.g., relocation details).  
- Whether `normally_remote` or `cohort_training` influence other sections (e.g., training-related sections).  

**Excluded Alternatives:**  
- Sections not referenced in the work order (e.g., equipment, referral code, benefit name) are **not required** in this case.  

**Limitations:**  
A single example cannot confirm universal rules. For instance, `company_equipment` being true might trigger a section in other cases, but this trajectory does not test that.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Section Inclusion Based on Flags and Uniqueness

**Supported Rules:**
1. **Section 'a' (Position & Start Date):** Always required. Observed in all successful steps (R19: step 1, reward=1). Duplicate entries (R19: step 4) earn 0 reward, confirming uniqueness is mandatory.
2. **Section 'b' (Contact Info):** Always required. Present in R19 (step 2, reward=1) and aligns with policy requirements for employee onboarding.
3. **Section 'e' (Relocation Details):** Required when `cross_city_move` is true **and** `support_requested` is true. Both flags are true in R19, so section 'e' is included (R19: step 3, reward=1). If either flag were false, this section would be excluded.

**Unresolved Alternatives:**
- **Section 'd' (Equipment Issuance):** `company_equipment` is true in R19, but no evidence confirms whether this triggers section 'd'. The draft lacks it, but task failure may stem from duplication, not omission. Requires testing with a work order where `company_equipment` is true and no duplicate sections exist.
- **Section 'c' (Training Details):** `cohort_training` is false in R19, but `training_session` and `training_date` are in the reference. Policy may require section 'c' only when `cohort_training` is true. This remains untested.

**Excluded Possibilities:**
- **Section 'f' (Remote Work):** `normally_remote` is false in R19, and no section 'f' is written. Evidence rules out its inclusion here, but policy may require it when `normally_remote` is true (untested).

**Caveat:** A single episode cannot establish "always" or "never" rules. For example, section 'e' may also depend on other attributes (e.g., `relocation_contact` presence), but R19 only tests `cross_city_move` and `support_requested`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Onboarding Section Inclusion Rules (Instance R20)

**Supported Rules:**  
1. **Section `a` (Position/Start Date)** is required when `normally_remote` is **true** (observed in T21 with `normally_remote: true` and `section a` included).  
2. **Section `b` (Contact Info)** is always required (included in T21 regardless of flags).  
3. **Section `c` (Training Details)** is required when `cohort_training` is **true** (T21: `cohort_training: true` and `section c` included).  
4. **Section `e` (Relocation Contact/Deadline)** is required when `cross_city_move` is **true** (T21: `cross_city_move: true` and `section e` included).  
5. **Section `f` (Access Slot)** is required when `handover_method` is "desk pickup" (T21: `handover_method: "desk pickup"` and `section f` included).  

**Unresolved Alternatives:**  
- **Company Equipment (`company_equipment`)**: No section was included for equipment issuance (`company_equipment: false` in T21). Unclear if this attribute directly maps to a section or if other factors (e.g., `normally_remote`) override it.  
- **Relocation Support (`support_requested`)**: `support_requested: false` in T21, but `section e` was still included. Evidence does not rule out that `section e` might be required regardless of `support_requested`.  

**Excluded Possibilities:**  
- **Section `d` (Benefits)**: Not included in T21 despite `benefit_name` being present in the reference. The evidence rules out that `benefit_name` alone triggers section `d` (no other episodes confirm this).  
- **Section `g` (Referral Code)**: Not included in T21 despite `referral_code` being present. The evidence rules out that `referral_code` alone triggers section `g` (no other episodes confirm this).  

**Caveat:**  
A single episode (T21) cannot establish universal rules. For example, `section e` might be required for all `cross_city_move: true` cases, but this requires testing with other episodes where `cross_city_move: true` and `support_requested: true` to confirm.
</trajectory_skill>