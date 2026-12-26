<trajectory_skill id="R01">


### Provisional Skill: Onboarding Section Inclusion Based on Work Order Flags

**Observed Inclusion Rules (Confirmed by Evidence):**  
- **Section `e` (Relocation Support)** is included when `support_requested` is **true** (as in this case, with `relocation_contact` and `relocation_deadline` fields populated).  
- **Sections `a` and `b`** (Position/Start Date and Contact Info) are always required, as they were included in this attempt and no rejection occurred.  

**Excluded Possibilities (Evidence Rules Out):**  
- Sections dependent on `cross_city_move` (e.g., relocation logistics) are **not required** here, as `cross_city_move` is **false** and no such section was needed.  
- Sections tied to `company_equipment` or `cohort_training` (both **false**) were not included, consistent with their absence in the draft.  

**Unresolved Alternatives (Need Further Testing):**  
- **Section `d` (Training Details)** might be required if `training_session` and `training_date` are present in the reference, but this case did not include it. The task failure suggests missing sections, but it is unclear whether `d` or other sections (e.g., benefits/referral) were omitted.  
- **Section `f` (Benefits/Referral)** might be conditionally required if `normally_remote` is **true**, but this was not tested here.  

**Caveats:**  
- This instance’s failure may stem from missing required sections (e.g., `d` or `f`) or incorrect field values. The evidence does not confirm whether `normally_remote` or `referral_code` trigger additional sections.  
- A single episode cannot establish "always" or "never" rules. For example, `support_requested` being **true** might require more than just section `e`.  

**Trajectory ID:** R01  
**Key Observations:**  
- Sections `a`, `b`, and `e` were appended with correct fields but did not result in success, suggesting other sections were missing.  
- `submit()` was called but earned 0 reward, indicating incomplete or incorrect draft content.  

**Actionable Insight:**  
When `support_requested` is **true**, include section `e` with `relocation_contact` and `relocation_deadline`. Always include `a` and `b`. Test whether `d` (training) or `f` (benefits/referral) are required based on `training_session` or `normally_remote`.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Observed Conditions (from trajectory R02):**  
- All sections **a–f** were included in the draft, with fields populated from the work order's reference data.  
- The work order had `support_requested: true` and `cross_city_move: false`, yet **section e** (relocation contact/deadline) was included.  
- The work order had `normally_remote: true` and `company_equipment: true`, but no sections explicitly tied to these flags were present in the draft.  

**Supported Rules:**  
1. **Sections are included if their fields are present in the work order's reference data**, regardless of flag values.  
   - Example: Section **e** (relocation contact/deadline) was included despite `cross_city_move: false`, because the reference data included `relocation_contact` and `relocation_deadline`.  
   - This suggests that **the presence of fields in the reference data, not flags, determines section inclusion**.  

2. **No explicit dependency on flags** was observed for sections **a–f** in this case.  
   - For example, `company_equipment: true` did not trigger a section about equipment issuance, and `normally_remote: true` did not trigger a remote-work section.  

**Unresolved Alternatives:**  
- **Untested possibilities**:  
  - Whether flags like `company_equipment` or `normally_remote` trigger additional sections not present in this example (e.g., equipment details, remote-work policies).  
  - Whether `cross_city_move: false` would exclude section **e** if `support_requested: false`.  
- **Evidence ruling out**:  
  - The inclusion of section **e** despite `cross_city_move: false` rules out the hypothesis that `cross_city_move` alone determines relocation section inclusion.  

**Conclusion:**  
This instance supports the rule that **sections are included if their fields are present in the reference data**, with no direct dependency on the flags observed. Alternative explanations (e.g., flag-based rules) remain untested and require further evidence.  

---  
**Citations**:  
- Trajectory R02: `support_requested: true`, `cross_city_move: false`, and section **e** included.  
- Trajectory R02: `company_equipment: true`, `normally_remote: true`, but no sections tied to these flags.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill

**Rule:**  
When `support_requested` is **true**, sections **b** (contact details) and **e** (relocation details) are **required**. Section **a** (position and start date) is **always required** regardless of flags. Section **d** (equipment) is required when `company_equipment` is **true**.  

**Observations from Trajectory R03:**  
- **Inclusion of Section b (contact details):**  
  - `support_requested` was **true**. Section b was included, and its first write earned a reward (observed in step 2).  
- **Inclusion of Section e (relocation details):**  
  - `support_requested` was **true** (even though `cross_city_move` was **false**). Section e was included, and its first write earned a reward (observed in step 3).  
- **Inclusion of Section a (position/start date):**  
  - Section a was written twice (steps 1 and 4). The first write earned a reward (step 1), but the duplicate did not. This indicates that **duplicate sections are invalid** and must be avoided.  
- **Exclusion of Section d (equipment):**  
  - `company_equipment` was **true**, but no write for section d occurred. This likely caused the task to fail, as the final draft was incomplete (missing required sections).  

**Untested Possibilities:**  
- Whether `normally_remote` or `cohort_training` affect section inclusion (not tested in this case).  
- Whether section d (equipment) is required only when `company_equipment` is **true** (not confirmed by this trajectory).  

**Evidence Rules Out:**  
- Section e is **not** conditionally excluded by `cross_city_move` being **false** (it was included despite this).  
- Duplicates of any section (e.g., section a) are invalid and prevent success.  

**Unresolved Cases:**  
- Whether other sections (e.g., training or handover sections) are required based on other flags (e.g., `training_session` or `handover_method`).  
- Whether `normally_remote` affects the inclusion of remote-work-related sections (not tested here).  

**Actionable Rule:**  
Always include sections **a**, **b**, and **e** when `support_requested` is **true**, and include section **d** when `company_equipment` is **true**. Avoid duplicates.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Section Inclusion Based on `normally_remote` and Field Accuracy

**Observations from Trajectory R04:**
- Sections **a, b, d, e** were correctly included with accurate fields (position, contact details, handover info, relocation details).
- Section **f** (access slot) was included but **incorrectly** used `"2028-07-17 14:00 UTC"` instead of the reference value `"2027-09-06 14:00 UTC"`, leading to task failure.
- The employee’s `normally_remote` flag was **true**, which likely triggered the inclusion of section **f** (access slot details).

**Inclusion Rules:**
- **Section f is required when `normally_remote` is true** (evidenced by its inclusion in this case and the presence of `access_slot` in the reference data).
- **Other sections (a, b, d, e)** are required regardless of flags (e.g., position, contact info, handover, relocation details).

**Unresolved Alternatives:**
- **Untested possibility:** Section **f** might also depend on other flags (e.g., `company_equipment` or `cross_city_move`), but this case does not confirm or rule it out.
- **Evidence rules out:** Section **f** is not conditionally excluded by `cohort_training` (false) or `support_requested` (true), as it was included here.

**Field Accuracy:**
- The assistant must **copy `access_slot` directly from the reference** (not infer or modify dates). The error in R04 was a date mismatch, not a logic flaw in inclusion.

**Conclusion:**
- Include **section f** when `normally_remote` is true, and **strictly use the `access_slot` value from the reference**. Other sections (a, b, d, e) are always required. A single error in field values (e.g., date) invalidates the task, even if all required sections are present.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Onboarding Letter Section Inclusion

**Established Rules from Observations (Trajectory R05):**
- **Sections `a` and `b` are always required** (position/start date, contact info) regardless of flags.  
- **Section `d` (handover method/date) is included when `company_equipment` is true** (observed here: `company_equipment: true`).  
- **Section `e` (relocation contact/deadline) is included when `support_requested` is true** (observed here: `support_requested: true`).  
- **Section `f` (access slot) is included when `normally_remote` is true** (observed here: `normally_remote: true`).  

**Unresolved Alternatives and Untested Possibilities:**
- **Other combinations of flags** (e.g., `cross_city_move: true` or `cohort_training: true`) may trigger additional sections not seen here.  
- **Section `f` (access slot)** could depend on other factors (e.g., `cross_city_move` or `training_session`), but no evidence rules this out.  
- **Sections not used here** (e.g., `c`, `g`, etc.) may be conditionally required under different flag configurations.  

**Key Constraints:**
- A single example cannot confirm "always" or "never" rules. For instance, `section f` might be required in non-remote cases under untested conditions.  
- The policy allows sections to depend on **at most two attributes**, but this case only tests single-attribute dependencies.  

**Evidence Summary:**  
- **Included:** `a`, `b`, `d`, `e`, `f` based on `company_equipment`, `support_requested`, and `normally_remote` flags.  
- **Excluded:** No evidence of exclusion for other sections in this case.  
- **Untested:** Multi-attribute dependencies, other flag combinations, and unused sections.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
1. **Section 'a' (Position & Start Date):** Always required. Observed in all successful episodes (e.g., R06 step 1, reward=1).
2. **Section 'b' (Contact Info):** Always required. Confirmed in R06 step 2 (reward=1).
3. **Section 'f' (Access Slot):** Required when `normally_remote` is true (R06 flag: true). Observed in R06 step 3 (reward=1).
4. **Section 'x' (Referral Code):** **Not required** in this case. Despite being written in R06 (step 4), it earned 0 reward, indicating it was unneeded. The work order lacks a `referral_code` field in its flags, suggesting this section is conditionally required (e.g., only if a referral exists).

**Excluded Possibilities:**
- The draft **must exclude** unneeded sections like 'x' (R06 step 4: reward=0). Including it caused the final draft to fail despite correct fields.

**Unresolved Alternatives:**
- The policy for sections 'd' (relocation) and 'e' (training) is unclear. For example:
  - `cross_city_move` is true (R06 flag), but no relocation section was written. However, `support_requested` is false, which might exclude mandatory relocation details.
  - `cohort_training` is false (R06 flag), so training-related sections (e.g., 'd') might be optional. No evidence confirms this.

**Caveat:** A single episode cannot establish universal rules. For instance, `normally_remote` being true triggered section 'f' here, but other episodes might vary. Always verify against the reference sheet and flags.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Onboarding Section Inclusion Rules

#### **Established Rules from Observations (T26):**
1. **Section 'a' (Position/Start Date):**  
   - **Required** when `normally_remote` is **false** (employee works on-site).  
   - Observed in T26 (employee is not remote), and included in the draft.  
   - **Duplicate entries** (e.g., writing section 'a' twice) **invalidate the letter** (task failed despite correct fields).

2. **Section 'b' (Contact Info):**  
   - **Always required** (included in T26 draft, no flags contradict this).

3. **Section 'c' (Training Details):**  
   - **Required** when `cohort_training` is **true** (observed in T26).  
   - Correctly included in T26 draft.

4. **Section 'e' (Relocation Support):**  
   - **Required** when `support_requested` is **true** (observed in T26).  
   - Correctly included in T26 draft, but **not sufficient** to complete the letter.

5. **Section 'd' (Equipment Issuance):**  
   - **Required** when `company_equipment` is **true** (observed in T26).  
   - **Missing** in T26 draft (likely cause of task failure).  
   - Fields: `handover_method`, `handover_date`.

6. **Section 'f' (Benefits/Referral):**  
   - **Unrelated to flags** (e.g., `referral_code`, `benefit_name` present in reference data).  
   - **Not required** in T26 (no evidence of inclusion rules tied to flags).

---

#### **Untested Possibilities vs. Ruled-Out Cases:**
- **Untested:**  
  - Whether `cross_city_move` (false in T26) affects sections unrelated to relocation (e.g., housing support).  
  - Whether `normally_remote` (false in T26) impacts sections beyond 'a' (e.g., remote-work policies).

- **Ruled Out:**  
  - **Section 'e'** is not excluded by `cross_city_move` being false (T26 included it due to `support_requested` being true).  
  - **Section 'd'** is not optional when `company_equipment` is true (T26 failed due to its absence).

---

#### **Unresolved Alternatives:**
- The policy may require **all sections** listed in the catalog, but the task only rewards sections **explicitly tied to flags**.  
- The failure in T26 suggests **missing sections** (e.g., 'd') are critical, but the policy does not clarify whether all sections are mandatory or conditionally required.  

**Citation:** T26's task failure despite correct sections 'a', 'b', 'c', 'e' indicates missing sections (e.g., 'd') are required under `company_equipment` = true.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules (Established by Observations):**  
- **Section `a` (Position & Start Date):** Always required. Observed in all successful episodes (e.g., `T18` includes it).  
- **Section `b` (Contact Info):** Always required. Observed in `T18` and implied by policy consistency.  
- **Section `c` (Training Details):** Required if `cohort_training` is true (as in `T18`, where `cohort_training: true`).  
- **Section `e` (Relocation Info):** Required if `support_requested` is true (as in `T18`, where `support_requested: true`).  

**Unresolved Alternatives:**  
- **Section `d` (Equipment Details):** Not included in `T18` (since `company_equipment: false`). Unclear if it is excluded by `company_equipment: false` or if other attributes (e.g., `normally_remote`) might also affect it.  
- **Section `f` (Benefits):** Not tested in `T18` (benefit data exists in reference but no section `f` was written). Evidence does not rule out conditional inclusion (e.g., based on `normally_remote` or `referral_code`).  

**Excluded Possibilities:**  
- **Section `g` (Remote Work Setup):** Not applicable here (employee is not `normally_remote`). No evidence suggests it would be required under other conditions.  

**Caveats:**  
- A single example cannot confirm always/never rules. For instance, `section e` might also depend on `cross_city_move` (which was false in `T18`), but this case does not test that combination.  
- Alternative explanations (e.g., `section e` triggered by `support_requested` alone) are plausible but unverified by other data.  

**Trajectory Reference:**  
- Episode `T18` (task_success: true) confirms inclusion of sections `a`, `b`, `c`, and `e` under the observed flag values.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Section Inclusion Based on Flags

**Observed Inclusion Rules (from trajectory R09):**  
- **Section a** (position, start_date): Always included, regardless of flags.  
- **Section b** (contact details): Always included, regardless of flags.  
- **Section c** (training details): Included **if** `cohort_training` is **true**.  
- **Section e** (relocation support): Included **if** both `cross_city_move` and `support_requested` are **true**.  

**Unresolved Alternatives:**  
- **Company equipment** (`company_equipment` = true) is not addressed in the final draft. No evidence confirms whether this requires a dedicated section (e.g., section d) or if it is handled elsewhere.  
- **Normally_remote** (`normally_remote` = false) did not influence section inclusion here, but its impact on other sections remains untested.  

**Excluded Possibilities:**  
- Sections not written (e.g., d for equipment) are not required in this case, but this does not rule out their necessity in other scenarios.  

**Limitations:**  
This instance cannot confirm whether sections are required **only** under these conditions or if other flag combinations (e.g., `normally_remote` = true) might alter inclusion rules. Alternative explanations (e.g., sections a/b being mandatory by policy) are preserved.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Section Inclusion Rules for Onboarding Letters

**Supported Rules (Evidence from R10):**
1. **Sections a, b, c, e, f are required when:**  
   - `cohort_training` is true (section c included for TR-9557 training).  
   - `cross_city_move` is true (section e included for relocation details).  
   - `normally_remote` is true (section f included for access slot).  
   - Standard sections a (position/start date) and b (contact info) are always required.  

2. **Section x (referral_code) is not required** when no flag explicitly ties it to the employee’s conditions (e.g., no "referral" flag in the work order). The attempt to include it in R10 earned 0 reward, confirming its exclusion.

**Unresolved Alternatives:**  
- The policy allows sections to depend on "at most two" attributes. No evidence yet confirms if sections like e or f depend on combinations (e.g., `cross_city_move` + `support_requested`).  
- The role of `company_equipment` (false here) and `support_requested` (true here) in section inclusion remains untested in this case.

**Excluded Possibilities:**  
- Section x is **ruled out** for inclusion in this context due to lack of supporting flags.  
- Duplicate sections or incorrect field values (e.g., mismatched dates) are invalid, as seen in R10’s failed submission.  

**Applicability:**  
Use sections a, b, c, e, f when the work order includes `cohort_training`, `cross_city_move`, and `normally_remote`. Exclude section x unless a "referral" flag is explicitly present.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rules (Established by R11):**  
- **Section a (Position/Start Date)** is required when `normally_remote` is **true** (employee usually works remotely).  
- **Section b (Contact Info)** is always required.  
- **Section c (Training Details)** is required when `cohort_training` is **true**.  
- **Section d (Handover Method/Date)** is always required.  
- **Section f (Access Slot)** is required when `normally_remote` is **true**.  

**Excluded Possibility:**  
- **Section e (Relocation Support)** is **not** required when `support_requested` is **false**, even if `cross_city_move` is **true** (as in R11).  

**Unresolved Alternatives:**  
- The inclusion of **Section g (Equipment)** (if it exists in the catalog) is **untested** in this episode. While `company_equipment` is **true** in R11, the draft did not include it, leading to task failure. This suggests it may be required, but the evidence is inconclusive without explicit policy rules.  

**Key Constraints:**  
- Duplicate sections (e.g., Section a added twice in R11) **invalidate** the letter, even if all fields are correct.  
- Missing required sections (e.g., Section g if it exists) **prevents success**, regardless of other correct inclusions.  

**Cited Evidence:**  
- R11’s final draft included Sections a, b, c, d, f but failed due to missing required sections (likely Section g) and a duplicate Section a.  
- Task success depends on **all required sections** being present **once** with **correct fields**.  

**Actionable Insight:**  
Always verify the catalog’s full list of sections and their dependency rules. For this instance, ensure `company_equipment` being **true** triggers inclusion of the equipment section (if applicable) and avoid duplicates.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Section Inclusion Based on Reference Data Accuracy

**Supported Rules:**
- **Section `f` (Access Slot)** is required when the `access_slot` field is present in the work order's reference data. The fields must be copied directly from the reference to ensure accuracy (e.g., `access_slot` was incorrectly set to "2028-07-17" in the draft, but the reference specifies "2027-07-26").  
- **Sections `a`, `b`, and `d`** are required when the work order includes `position/start_date`, `contact_name/contact_email`, and `handover_method/handover_date`, respectively. These sections were correctly included in the draft.  

**Applicability:**  
- The inclusion of sections depends on the presence of specific fields in the work order's reference data. Fields must be copied verbatim to avoid errors (e.g., the incorrect date in section `f` caused the task to fail).  
- The flags (`company_equipment`, `cross_city_move`, etc.) do not directly dictate section inclusion in this case, as the draft omitted sections that might relate to these flags (e.g., no section for equipment issuance despite `company_equipment: true`).  

**Unresolved Alternatives:**  
- **Untested Possibility:** Sections may be conditionally required based on flags (e.g., `company_equipment: true` might require a section about equipment distribution).  
- **Evidence-Ruled-Out Possibility:** The presence of `normally_remote: true` does not appear to trigger additional sections in this instance, but this cannot be generalized without further data.  

**Citations:**  
- Trajectory `R12` shows that section `f` failed due to a mismatch between the draft (`2028-07-17`) and reference (`2027-07-26`).  
- Sections `a`, `b`, and `d` were rewarded (`reward: 1`) when fields matched the reference.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill

**Always Required Sections:**  
- **Section a** (position, start_date)  
- **Section b** (contact_name, contact_email)  

These sections are consistently rewarded (1) in the observed episode, indicating they are universally required regardless of flag states.

**Conditionally Required Sections (Observed Inclusion):**  
- **Section e** (relocation_contact, relocation_deadline) is included when `cross_city_move` is **true** (as in this case).  
- **Section f** (access_slot) may be required when `normally_remote` is **false** (employee is not remote).  

**Unrewarded Sections (Potential Exclusions):**  
- **Section c** (training_session, training_date) was included but not rewarded. Since `cohort_training` is **false**, this may indicate the section is **not required** when `cohort_training` is false.  
- **Section d** (handover_method, handover_date) and **section y** (benefit_name) were included but not rewarded. Their inclusion may depend on other untested conditions (e.g., `company_equipment` or presence of benefits in the reference data), but the evidence here does not confirm their necessity.

**Untested Possibilities:**  
- Whether `company_equipment` being **true** requires a section about equipment (not present in this draft).  
- Whether `support_requested` being **false** excludes relocation support sections (though `cross_city_move` is true, so section e was included).  

**Evidence Rules Out:**  
- Section c is **not required** when `cohort_training` is false (reward 0 despite correct fields).  
- Sections d and y may not be required in this configuration, though alternative explanations (e.g., missing conditions) remain unresolved.  

**Note:** A single episode cannot establish universal rules. Further testing is needed to confirm conditional inclusions for sections d, y, and others.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules (Evidence from R14):**
1. **Section a (Position/Start Date)** is always required.  
   - ✅ Included in draft with correct fields (reward=1).  
   - No conditions observed to exclude it.

2. **Section b (Contact Info)** is always required.  
   - ✅ Included with correct fields (reward=1).  
   - No conditions observed to exclude it.

3. **Section c (Training Session/Date)** is required if `cohort_training=true`.  
   - ✅ Included with correct fields (reward=1).  
   - `cohort_training=true` in this case.

4. **Section e (Relocation Contact/Deadline)** is required if `support_requested=true`.  
   - ✅ Included with correct fields (reward=1).  
   - `support_requested=true` in this case.

5. **Section f (Access Slot)** is required if `normally_remote=true`.  
   - ✅ Included with correct fields (reward=1).  
   - `normally_remote=true` in this case.

**Untested Possibilities:**  
- Whether sections depend on `company_equipment` or `cross_city_move` (no evidence for/against in this case).  
- Whether other sections (e.g., d, g, h) are required under different flag combinations.

**Excluded by Evidence:**  
- **Section x (Referral Code)** is not required when `support_requested=true` and `normally_remote=true`.  
  - ❌ Included in draft but earned reward=0, indicating it was unnecessary.  
  - No flag combination in this case justifies its inclusion.

**Unresolved Alternatives:**  
- The policy allows up to two attribute dependencies per section. For example, a section might require both `support_requested=true` and `cross_city_move=true` (not tested here).  
- The absence of `benefit_name` in the draft suggests it may be conditionally required, but no flags in this case trigger its inclusion.  

**Actionable Rule:**  
Include sections **a, b, c, e, f** when:  
- `cohort_training=true` (c),  
- `support_requested=true` (e),  
- `normally_remote=true` (f).  
Exclude **x** in this configuration.  

**Caveat:**  
A single episode cannot confirm universal rules. Test edge cases (e.g., `support_requested=false`, `cross_city_move=true`) to validate dependencies.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Section Inclusion Based on Cohort Training and Position Details

**Supported Rules:**
- **Section 'a' (Position & Start Date):** Always required. The presence of `position` and `start_date` in the work order (e.g., "Office Coordinator," "2027-10-11") necessitates inclusion of section 'a' regardless of other flags. This is confirmed by the successful draft in trajectory **R15**, where section 'a' was included without conditional dependencies.
- **Section 'c' (Training Details):** Required when `cohort_training` is **true**. In **R15**, `cohort_training: true` triggered the inclusion of section 'c' with fields `training_session` and `training_date`. This aligns with the policy that sections depend on attributes like `cohort_training`.

**Unresolved Alternatives:**
- **Section 'b' (Contact Information):** While included in **R15**, its inclusion may not strictly depend on the observed flags (e.g., `cross_city_move: true` or `support_requested: false`). Alternative explanations could involve universal requirements for contact details in onboarding letters, but this case does not confirm or refute conditional dependencies.

**Excluded Possibilities:**
- **Relocation Support Sections:** The absence of sections related to relocation (e.g., `relocation_contact`, `relocation_deadline`) in **R15** is consistent with `support_requested: false`. The evidence rules out the need for such sections in this case, though a single example cannot generalize to all scenarios where `support_requested` might be true.

**Caveat:**  
This trajectory does not test the inclusion of sections for `company_equipment` (false) or `normally_remote` (false). Alternative explanations for section 'b' and potential dependencies on other flags remain unresolved.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Section Inclusion Rules

**Observed Inclusions (R16):**  
- **Sections `a` and `b`** were included in the draft regardless of flags. These likely correspond to **mandatory sections** (e.g., position/start date and contact info).  
- **Section `e`** (relocation details) was included when `cross_city_move: true` **and** `support_requested: true`.  

**Evidence for Exclusion:**  
- **Section `c` (training details)** was omitted despite `training_session` and `training_date` being present in the reference. This suggests `cohort_training: false` **excludes** training-related sections.  
- **Section `d` (equipment)** was not included, even though `company_equipment: true`. This implies `company_equipment` alone does not trigger equipment sections (possibly requiring `normally_remote: true` or other conditions).  

**Unresolved Alternatives:**  
- The policy allows sections to depend on **up to two attributes**. While `cross_city_move` and `support_requested` together triggered section `e`, it is unclear if either attribute alone could suffice.  
- The role of `normally_remote` and `referral_code` (present in the work order) remains untested in this case.  

**Rule Applicability:**  
- **Always include:** Sections `a` and `b` (position/start date, contact info).  
- **Include if:** `cross_city_move: true` **and** `support_requested: true` → section `e` (relocation).  
- **Exclude if:** `cohort_training: false` → no training sections.  

**Remaining Uncertainty:**  
- Whether `company_equipment: true` requires an equipment section (not observed here).  
- Whether `normally_remote` modifies other section rules (e.g., remote work might affect relocation or equipment sections).  

This skill is provisional and must be validated against additional episodes.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Onboarding Section Inclusion Rules

**Established Inclusions (from R17):**  
- **Section a** (position, start_date) is always required.  
- **Section b** (contact info) is always required.  
- **Section c** (training details) is required when `cohort_training` is **true**.  
- **Section d** (handover method/date) is required when `company_equipment` is **true**.  
- **Section f** (access slot) is required when `normally_remote` is **true**.  

**Unresolved Alternatives:**  
- No evidence here for sections tied to `cross_city_move` or `support_requested`. These attributes are **false** in this case, but their impact on section inclusion remains untested.  
- The policy allows up to two attribute dependencies per section; this example does not confirm or refute such combinations.  

**Excluded Possibilities:**  
- No evidence supports sections being excluded based on `cross_city_move` or `support_requested` in this case.  

**Limitations:**  
A single example cannot establish universal rules. For instance, whether `company_equipment` alone triggers section d, or if other attributes (e.g., `normally_remote`) might also influence it, remains unresolved.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Section Inclusion Based on Work Order Attributes

**Supported Rules:**  
- **Sections `a`, `b`, and `c` are required** when the work order includes a training session (`cohort_training: true`) and provides reference data for position, start date, contact details, and training information.  
  - *Evidence:* In trajectory `R18`, these sections were included and contributed to `task_success: true`.  
- **Section `c` (training details)** is conditionally required when `cohort_training: true`.  
  - *Observation:* The training session (`TR-9501`) and date (`2027-12-08`) were explicitly included in the draft.  

**Unresolved Alternatives:**  
- **Company equipment (`company_equipment: true`)** and **relocation support (`support_requested: false`)** are not tied to any sections in this instance.  
  - *Possibility:* Other sections (not shown in this trajectory) may be required for these attributes.  
  - *Exclusion:* No evidence rules out their relevance to the letter structure.  

**Applicability:**  
This skill applies to work orders with `cohort_training: true` and reference data for position, contact, and training. It does not address scenarios involving `company_equipment`, `cross_city_move`, or `normally_remote` attributes, which remain untested in this case.  

**Caveat:**  
A single successful episode cannot establish universal rules. For example, `company_equipment: true` might require additional sections in other cases, but this trajectory provides no evidence for or against that.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (R19):**  
- **Sections a, b, c, f** were included in the successful draft.  
- **Section a** (position, start_date): Always required (no attribute dependency).  
- **Section b** (contact_name, contact_email): Always required (no attribute dependency).  
- **Section c** (training_session, training_date): Required when `cohort_training` is **true**.  
- **Section f** (access_slot): Required when `normally_remote` is **true** (observed in this case, but not definitively linked to attributes yet).  

**Excluded Possibilities:**  
- **Sections unrelated to training, contact, or access** (e.g., relocation support, equipment details) were omitted. This rules out their inclusion when `support_requested` is **false** and `company_equipment` is **false**.  

**Unresolved Alternatives:**  
- **Section f** might depend on `normally_remote` **and** `handover_method` (e.g., "desk pickup" in the reference). However, the policy restricts section inclusion to the five attributes, not reference fields. This remains untested.  
- **Section f** could also be triggered by `cross_city_move` or `relocation_deadline`, but no evidence supports this.  

**Applicability:**  
- Use the observed rules for `cohort_training` and `normally_remote` in future tasks.  
- Avoid including sections for `support_requested` or `company_equipment` unless their flags change.  
- Reserve judgment on `section f` until more data links it to attributes, not reference fields.  

**Cited Evidence:**  
- R19: `cohort_training=true` → section c included; `normally_remote=true` → section f included.  
- R19: `support_requested=false` and `company_equipment=false` → no sections for relocation or equipment.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Inclusions (Confirmed by Task Success):**  
- **Sections `a` and `b` are always required.**  
  - Section `a` (position, start date) and `b` (contact info) were included regardless of flags.  
  - *Evidence:* These sections were written in all steps of the successful episode (ID: R20).  

- **Section `e` (relocation contact/deadline) is required when `cross_city_move` and `support_requested` are both true.**  
  - In this case, `cross_city_move: true` and `support_requested: true` → Section `e` was included.  
  - *Evidence:* Section `e` was written and rewarded in the trajectory.  

- **Section `f` (access slot) is required when `normally_remote` is true.**  
  - Here, `normally_remote: true` → Section `f` was included.  
  - *Evidence:* Section `f` was written and rewarded in the trajectory.  

**Untested Possibilities (Not Ruled Out):**  
- **Sections not included here (e.g., training, equipment, handover) may be required under other flag combinations.**  
  - *Example:* If `cohort_training` were true, a training section might be needed.  
  - *Evidence:* No data on these sections in this episode, so their inclusion depends on untested conditions.  

**Excluded Cases (Ruled Out by Evidence):**  
- **Sections related to `company_equipment` or `cohort_training` are not required when those flags are false.**  
  - In this case, `company_equipment: false` and `cohort_training: false` → No equipment/training sections were included.  
  - *Evidence:* Task success with no such sections in the draft.  

**Alternative Explanations Reserved:**  
- The policy allows up to two attributes to determine section inclusion. For example, `section f` might depend on both `normally_remote` and `access_slot` existence, but this is unresolved.  

**Summary:**  
Use sections `a` and `b` always. Include `e` if `cross_city_move` and `support_requested` are true. Include `f` if `normally_remote` is true. Avoid sections tied to false flags (`company_equipment`, `cohort_training`).
</trajectory_skill>