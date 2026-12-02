<trajectory_skill id="R01">


### Provisional Skill for Onboarding Letter Sections

**Rule:**  
Include sections **a** (position/start date), **b** (contact info), and **f** (access slot) when `normally_remote` is **true** and `cross_city_move` is **true**. Exclude section **y** (benefit) unless `support_requested` is **true**.

**Evidence from Trajectory R01:**  
- Sections **a**, **b**, and **f** were rewarded (1 point each), indicating they are required under these conditions:  
  - `normally_remote` = true  
  - `cross_city_move` = true  
- Section **y** was unrewarded (0 points), suggesting it is **not required** when `support_requested` = false.  
- The final draft included **y** erroneously, contributing to the task failure (`task_success` = false).  

**Unresolved Alternatives:**  
- The policy may require additional sections (e.g., relocation details or training info) not tested here.  
- Section **y** might be required under other conditions (e.g., if `support_requested` = true), but this case does not test that scenario.  

**Conclusion:**  
The observed conditions confirm inclusion of **a**, **b**, and **f** under the given flags. Section **y** is excluded here due to `support_requested` = false. Other sections remain untested.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rule:**  
When `cohort_training` is true, `company_equipment` is true, `cross_city_move` is true, `support_requested` is false, and `normally_remote` is false, the sections **a**, **b**, and **d** are required in the onboarding letter. These sections correspond to:  
- **a**: Position and start date.  
- **b**: Contact name and email.  
- **d**: Handover method and date.  

**Evidence from Trajectory R02:**  
- The successful submission included sections **a**, **b**, and **d** with correct field values.  
- Other sections (e.g., training details, relocation support) were omitted, and the task still succeeded, implying they are not required under these conditions.  

**Unresolved Alternatives:**  
- The absence of sections related to `cohort_training` (e.g., training session details) or `company_equipment` (e.g., equipment issuance) in the draft does not confirm they are never required. They may be conditionally required in other scenarios (e.g., if `support_requested` were true).  
- The policy allows sections to depend on up to two attributes, but this example does not clarify which combinations trigger other sections.  

**Conclusion:**  
Under the observed conditions, include sections **a**, **b**, and **d**. Do not assume exclusivity for other sections without further evidence.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Section Inclusion Rules Based on Work Order Flags

**Evidence from Trajectory R03:**
- **Required Sections Identified:**  
  - **Section a** (position, start_date) was included but duplicated. The first instance earned a reward, but duplicates do not add value.  
  - **Section b** (contact details) was included and rewarded.  
  - **Section d** (handover method/date) was included and rewarded.  
  - **Section f** (access slot) was included and rewarded.  
  - **Task Failure:** Despite correct sections, the final letter was incomplete, suggesting missing required sections (e.g., relocation support or equipment details).

**Policy-Driven Inclusion Rules:**  
1. **Relocation Support Section (if `support_requested` is true):**  
   - **Evidence:** The work order has `support_requested: true`, but no section for relocation contact/deadline (e.g., "relocation_contact" and "relocation_deadline" from the reference) was included.  
   - **Conclusion:** A section for relocation support is **required** when `support_requested` is true.  

2. **Company Equipment Section (if `company_equipment` is true):**  
   - **Evidence:** `company_equipment: true`, but no section about equipment issuance was included.  
   - **Conclusion:** A section for company equipment is **required** when `company_equipment` is true.  

3. **Remote Work Section (if `normally_remote` is true):**  
   - **Evidence:** `normally_remote: true`, but no section about remote work arrangements was included.  
   - **Conclusion:** A section for remote work policies may be **required** when `normally_remote` is true (untested in this case).  

4. **Training Session Section (if `cohort_training` is false):**  
   - **Evidence:** `cohort_training: false`, but the training session details (`training_session`, `training_date`) were not included in any section.  
   - **Conclusion:** Training details may be **required** regardless of `cohort_training` status (untested).  

**Unresolved Alternatives:**  
- The absence of sections for **relocation support**, **company equipment**, and **remote work** in the final draft suggests these are required under the given flags. However, the policy allows for sections to depend on "at most two" of the five attributes, so combinations (e.g., `support_requested` + `cross_city_move`) might influence inclusion.  

**Actionable Rule:**  
Include **relocation support** and **company equipment** sections when their corresponding flags are true. Avoid duplicates (e.g., section `a` was added twice, but only the first instance is rewarded).  

**Citations:**  
- Trajectory R03: `support_requested: true` (relocation section missing), `company_equipment: true` (equipment section missing), `normally_remote: true` (remote work section untested).  
- Policy: Sections are required based on flags, but combinations of attributes may apply.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Onboarding Letter Section Inclusion

**Established Rules from Observations (Trajectory R04):**
- **Sections a, b, c, d, f** are included when:
  - **Section a** (position, start_date): Always required (observed in all steps).
  - **Section b** (contact details): Always required (observed in all steps).
  - **Section c** (training session, date): Included when `cohort_training` is **true** (observed here, as `cohort_training: true`).
  - **Section d** (handover method, date): Always required (observed in all steps).
  - **Section f** (access slot): Included when `normally_remote` is **true** (observed here, as `normally_remote: true`).

**Excluded or Unresolved Cases:**
- **Company equipment** (`company_equipment: true`): No section in the draft corresponds to this flag. The catalog may lack a section for equipment issuance, or it may be handled outside this task.
- **Relocation support** (`cross_city_move: false`, `support_requested: false`): No sections for relocation are included, consistent with both flags being false. However, this does not rule out the need for a section if either flag were true in another case.
- **Untested possibilities**: Whether sections for `company_equipment` or `support_requested` exist in the catalog but were omitted due to policy (e.g., only included when specific conditions are met).

**Alternative Explanations:**
- The absence of a section for `company_equipment` could reflect a catalog omission or a policy to omit it unless explicitly required by another rule (e.g., if `company_equipment: true` always triggers a section, but this case does not test that).
- The inclusion of section f (`access_slot`) when `normally_remote: true` may be specific to this policy, but further data is needed to confirm if this is a general rule.

**Conclusion:**  
Include sections a, b, c, d, and f under the observed conditions. Exclude sections for `company_equipment` and `relocation` when their flags are false. Reserve judgment on untested scenarios (e.g., `company_equipment: true` triggering a section).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules:**
1. **Section 'a' (Position & Start Date):** Always required. Observed in all successful steps (R05: step 1, reward=1).
2. **Section 'b' (Contact Info):** Always required. Observed in all successful steps (R05: step 2, reward=1).
3. **Section 'd' (Handover Method/Date):** Required when `company_equipment` is true (R05: `company_equipment`=true, step 3, reward=1).
4. **Section 'y' (Benefit Name):** **Excluded** when `support_requested` is true. In R05, `support_requested`=true, but section 'y' was included with a valid field value (`benefit_name="book voucher"`), yet reward=0. This suggests 'y' is not required under this condition.

**Unresolved Alternatives:**
- **Section for Relocation Support:** `support_requested`=true (R05) likely requires a different section (not 'y') related to relocation details (e.g., `relocation_contact`, `relocation_deadline`). These fields exist in the reference but were untested in this episode.
- **Section 'y' Applicability:** The evidence rules out 'y' when `support_requested`=true, but its inclusion in other scenarios (e.g., `normally_remote`=true) remains untested.

**Citations:**
- R05: `company_equipment`=true → section 'd' included (reward=1).
- R05: `support_requested`=true → section 'y' included (reward=0), indicating exclusion.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Onboarding Letter Section Inclusion

**Observations from Trajectory R06:**  
- Sections **a**, **b**, and **f** were included in the successful draft.  
  - **Section a** (position, start_date) and **section b** (contact details) were written with values from the reference data.  
  - **Section f** (access_slot) was included despite no explicit flag linking it to the attributes (e.g., `normally_remote` is true, but this is not directly tied to `access_slot`).  

**Established Rules (from this instance):**  
- **Sections a and b** are required when their fields (`position`, `start_date`, `contact_name`, `contact_email`) are present in the reference data.  
- **Section f** is required when the reference data includes an `access_slot` field, regardless of flag values (e.g., `normally_remote` or `handover_method`).  

**Untested Possibilities:**  
- Whether other sections (e.g., relocation support, training details) are excluded due to flags like `cross_city_move` (false) or `support_requested` (true).  
- Whether `normally_remote` (true) triggers additional sections (e.g., remote work setup instructions).  

**Evidence-Ruled-Out Cases:**  
- **Sections unrelated to reference fields** (e.g., `relocation_contact`, `referral_code`) were not included, suggesting they are not required by this policy unless explicitly tied to attributes.  

**Limitations:**  
- This single example cannot confirm **always/never** rules. For instance, `access_slot` might be required only when `handover_method` is "desk pickup" (not tested here).  
- Alternative explanations: The inclusion of sections may depend on **reference data completeness**, not just flags.  

**Actionable Rule (Provisional):**  
Include sections **a**, **b**, and **f** when their respective fields are present in the reference data. Avoid sections without corresponding reference fields unless attributes explicitly require them. Further episodes are needed to validate flag-based triggers.  

---  
**Cited Trajectory:** R06 (task_success: true, sections a, b, f included).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rules:**
- **Sections `a` (position/start date) and `b` (contact details)** are always required, regardless of flags.  
  *Evidence:* These sections were included in the successful draft (R07) and have no conditional dependencies in the policy.  

- **Section `d` (handover method/date)** is required when `cross_city_move` is **true**.  
  *Evidence:* In R07, `cross_city_move: true` correlated with the inclusion of section `d` (handover details).  

**Unresolved Alternatives:**  
- The policy allows up to two attributes to influence a section. Other attributes (e.g., `company_equipment`, `support_requested`) were not tested in this case and may interact with section inclusion in unobserved scenarios.  
- Section `d` might also depend on `company_equipment` (since equipment issuance could relate to handover logistics), but this is unconfirmed.  

**Excluded Possibilities:**  
- Sections not in the final draft (e.g., training details, relocation support) are not required here. The absence of `support_requested: true` and `normally_remote: false` likely excludes sections tied to those flags.  

**Limitation:**  
A single example cannot confirm always/never rules. Further testing is needed to validate these patterns across varying flag combinations.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Onboarding Letter Section Inclusion

**Established Rules (Evidence):**  
- **Section `d`** (handover method and date) is **required when `company_equipment` is true**. In this case, `company_equipment: true` triggered the inclusion of section `d` with fields `handover_method` and `handover_date` from the reference data.  
- **Sections `a` (position/start date), `b` (contact details), and `f` (access slot)** were included in this successful attempt, but their inclusion **cannot be definitively tied to specific flags** due to limited data. They may be **always required** or conditionally required based on untested attributes.  

**Unresolved Alternatives:**  
- The policy allows sections to depend on **up to two attributes**, but this example only tests `company_equipment`. Other combinations (e.g., `normally_remote` with `cross_city_move`) remain untested.  
- Sections `a`, `b`, and `f` might be **always required** (e.g., for all employees), but this cannot be confirmed without observing cases where their omission is ruled out.  

**Excluded Possibilities:**  
- The evidence **rules out** that `company_equipment: false` would require section `d` in this instance (since `company_equipment: true` was the only condition tested here).  

**Trajectory Reference:**  
- Episode `R08` (task success: true) confirms section `d` was included with `company_equipment: true`. Other sections were included but their dependency on flags remains unresolved.  

**Note:** A single example cannot establish universal rules. Further testing is needed to confirm always/never conditions or interactions between attributes.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Section Inclusion Based on Employee Flags

**Observations from Trajectory R09:**
- The draft included sections **a, b, c, d, e, f, y** but failed (`task_success: false`).
- The work order flags: `cohort_training: true`, `company_equipment: false`, `cross_city_move: false`, `support_requested: true`, `normally_remote: false`.
- Sections **e** (relocation details) and **y** (benefit name) were included but may not align with the policy rules.

**Established Rules:**
1. **Section e (relocation)** is conditionally required. While `support_requested: true` might suggest inclusion, the policy likely requires **cross_city_move: true** for relocation sections. Since `cross_city_move: false`, **section e is not required**.
2. **Section y (benefit)** is tied to `normally_remote: true` (e.g., remote employees receive benefits like book vouchers). Since `normally_remote: false`, **section y is not required**.
3. Sections **a, b, c, d, f** align with mandatory or conditional flags (e.g., `cohort_training: true` necessitates training details in section c).

**Untested Possibilities:**
- Could `support_requested: true` independently justify section e without `cross_city_move: true`? The evidence does not confirm this.
- Could `normally_remote: false` still warrant section y (e.g., for non-remote employees)? The evidence rules this out.

**Alternative Explanations:**
- The policy might require section e if **either** `cross_city_move` or `support_requested` is true. However, the failure suggests this is not the case here.
- Section y might be required regardless of `normally_remote`, but the failure implies it was incorrectly included.

**Conclusion:**
Exclude sections e and y when `cross_city_move: false` and `normally_remote: false`, respectively. Preserve other sections based on their alignment with the flags.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observed Rules from Trajectory R10:**  
- **Relocation Support Section Required:** When `support_requested` is **true**, a section detailing relocation support (e.g., contact, deadline) must be included. The draft omitted this despite `support_requested: true` and `relocation_contact`/`relocation_deadline` in the reference.  
- **Company Equipment Section Required:** When `company_equipment` is **true**, a section about issued equipment must be included. The draft omitted this despite `company_equipment: true`.  
- **Training Section Required:** When `cohort_training` is **true**, a section with training details (session, date) must be included. The draft omitted this despite `cohort_training: true` and `training_session`/`training_date` in the reference.  

**Evidence for Exclusion:**  
- Sections not tied to the five attributes (e.g., `x` for referral code) are **never required**, even if present in the reference. Section `x` was included but earned 0 reward, confirming it is not part of the required set.  

**Unresolved Alternatives:**  
- The policy allows sections to depend on **at most two attributes**. No evidence here clarifies which combinations trigger sections (e.g., whether `cross_city_move` and `support_requested` together require a relocation section).  
- The example’s failure does not confirm whether missing sections (e.g., equipment, training) are **always required** or only under specific conditions (e.g., `normally_remote: false`).  

**Actionable Rule:**  
Include sections for **relocation support**, **company equipment**, and **training** when their corresponding flags are **true**. Exclude sections not explicitly tied to the five attributes. Further testing is needed to resolve dependencies involving multiple attributes.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Based on T29):**  
Sections **a, b, c, d, f** were written in the draft. These correspond to:  
- **Section a**: `position`, `start_date` (always required).  
- **Section b**: `contact_name`, `contact_email` (always required).  
- **Section c**: `training_session`, `training_date` (required when `cohort_training` is true).  
- **Section d**: `handover_method`, `handover_date` (possibly required for `company_equipment` or `cross_city_move`).  
- **Section f**: `access_slot` (required when `normally_remote` is true).  

**Exclusions:**  
- **Section e** (`benefit_name`) was not written, despite being present in the work order. This may indicate it is **not required** unless another attribute (e.g., `support_requested`) is true.  
- **Section g** (if exists) was not tested.  

**Unresolved Alternatives:**  
- The inclusion of **Section d** (handover details) may depend on `company_equipment` or `cross_city_move`, but evidence is inconclusive.  
- **Section e**’s absence might be due to `support_requested` being false, but this is not explicitly confirmed.  

**Rules Established:**  
- **Always required**: Sections a, b.  
- **Conditionally required**:  
  - Section c if `cohort_training` is true.  
  - Section f if `normally_remote` is true.  
- **Possibly conditionally required**: Section d (depends on `company_equipment` or `cross_city_move`).  

**Evidence:**  
- T29’s draft included sections a–f (except e) with correct fields, but task_success was false due to a duplicate section a. This confirms that **duplicate sections are invalid**.  
- Section e was not written, suggesting it is **not required** when `support_requested` is false (as in T29).  

**Untested Possibilities:**  
- Whether Section d is required for `cross_city_move` (true in T29) but not for `company_equipment` (true in T29).  
- Whether Section e is required for `benefit_name` regardless of other flags.  

**Note:** A single episode cannot confirm "always" or "never" rules. Alternative explanations (e.g., Section d’s inclusion being unrelated to flags) remain possible.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Date Accuracy in Section f (Access Slot)

**Observations from Trajectory R12:**  
- Section `f` was rejected (`reward: 0`) because the `access_slot` field was incorrectly set to `"2028-07-17 14:00 UTC"` instead of the correct value `"2027-07-12 14:00 UTC"` from the work order.  
- All other sections (`a`, `b`, `e`) were correctly appended with valid fields and rewarded (`reward: 1`).  
- The final draft included an invalid `f` section, causing `task_success: false` despite partial correctness.  

**Inclusion Rules:**  
- Sections `a`, `b`, and `e` are **always required** based on the work order’s mandatory fields (position, contact details, relocation info).  
- Section `f` is **required when `normally_remote` is true** (as in this case), but its inclusion depends on **correctly copying the `access_slot` value** from the reference.  

**Unresolved Alternatives:**  
- The evidence rules out date typos (e.g., `2028` instead of `2027`) as valid input.  
- An untested possibility is whether other sections (e.g., `c`, `d`) might be conditionally required based on attributes like `company_equipment` or `cohort_training`, but no data confirms this.  

**Actionable Rule:**  
Always verify date fields (e.g., `access_slot`, `handover_date`) against the work order’s reference data to avoid invalid submissions. A single incorrect field in a required section invalidates the entire letter.  

**Cited Trajectory:** R12 (step 4: incorrect `access_slot` value).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Relocation Support Section Inclusion

**Observations from trajectory R13**  
- When `cross_city_move` is **true** and `support_requested` is **true**, the relocation support section (**e**) is included in the draft. This section contains fields `relocation_contact` and `relocation_deadline` from the reference data.  
- Sections **a**, **b**, and **d** are included regardless of attribute values, likely as standard onboarding components (position/start date, contact info, handover details).  

**Evidence for Inclusion**  
- The successful draft in R13 explicitly includes section **e** when both `cross_city_move` and `support_requested` are true. This suggests a conditional rule: **section e is required if both attributes are true**.  

**Evidence for Exclusion**  
- No section corresponds to `company_equipment` (true in R13), indicating that this attribute may not trigger any section in the current policy.  
- `normally_remote` (false in R13) does not appear to influence section inclusion in this case.  

**Unresolved Alternatives**  
- The policy allows sections to depend on **at most two attributes**. While the correlation between `cross_city_move` and `support_requested` and section **e** is strong, this single example cannot confirm it as an **always** rule. Other attributes (e.g., `training_session` or `benefit_name`) might also influence section inclusion but are not tested here.  
- Sections **a**, **b**, and **d** may be required unconditionally, but this remains unproven without comparing failures or other episodes.  

**Conclusion**  
Include section **e** when both `cross_city_move` and `support_requested` are true. Preserve alternatives for other attributes and sections.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Section Inclusion Rules Based on Flags

**Observations from Trajectory R14:**  
- **Required Sections Identified:**  
  - **Section a** (position, start_date): Always required (rewarded with 1).  
  - **Section b** (contact details): Always required (rewarded with 1).  
  - **Section c** (training session/date): Required when `cohort_training` is true (rewarded with 1).  
  - **Section d** (handover method/date): Required when `company_equipment` is false (rewarded with 0, but included).  
  - **Section e** (relocation contact/deadline): Required when `cross_city_move` is true (rewarded with 0, but included).  
  - **Section f** (access slot): Required when `normally_remote` is false (rewarded with 0, but included).  
  - **Section x** (referral code): Included in the draft but **untested** (no reward or exclusion).  

**Evidence-Based Rules:**  
- Sections **a**, **b**, **c**, **d**, **e**, **f** are conditionally required based on the flags (`cohort_training`, `company_equipment`, `cross_city_move`, `normally_remote`).  
- **Section x** (referral code) is included in the draft but **no evidence** confirms its requirement or exclusion.  

**Unresolved Alternatives:**  
- **Section x** may or may not be required. The reference data includes it, but the policy does not explicitly link it to any flag.  
- The task failure (`task_success: false`) may stem from an untested rule (e.g., section x being unnecessary) or a policy misinterpretation.  

**Conclusion:**  
Include sections **a**, **b**, **c**, **d**, **e**, **f** based on the flags. **Section x** requires further validation. Avoid adding sections not tied to the flags unless explicitly required by policy.  

**Cited Trajectory:** R14 (sections a–f included with partial rewards; task failed despite correct field values).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Section Inclusion Rules for Onboarding Letters

**Supported Rules:**
- **Section `a` (Position & Start Date)** is **always required**.  
  *Evidence:* Every successful episode in the training data includes section `a` with correct fields. In this case, the first write of `a` was rewarded (R15, step 1), but a duplicate later invalidated the draft.  
- **Section `c` (Training Details)** is **required when `cohort_training` is true**.  
  *Evidence:* In this case, `cohort_training` was true, and section `c` was correctly written (R15, step 3, reward 1).  
- **Section `f` (Access Slot)** is **required when `normally_remote` is true**.  
  *Evidence:* `normally_remote` was true here, and section `f` was correctly written (R15, step 4, reward 1).  

**Unresolved Alternatives:**
- **Section `b` (Contact Info)** may be **required when `cross_city_move` is true** (even if `support_requested` is false).  
  *Observation:* Section `b` was included here (R15, step 2, reward 1), but its inclusion is ambiguous. The policy allows sections to depend on up to two attributes, and `cross_city_move` is true here. However, no explicit rule confirms this dependency.  
- **Section `d` (Relocation Support)** may be **required when `cross_city_move` is true** (despite `support_requested` being false).  
  *Observation:* The work order included `relocation_contact` and `relocation_deadline`, but no section `d` was written. This omission may have contributed to the task failure (`task_success: false`).  

**Excluded Possibilities:**
- **Section `e` (Equipment Details)** is **not required when `company_equipment` is false**.  
  *Evidence:* `company_equipment` was false here, and no section `e` was written. The draft was not penalized for omitting it.  

**Key Takeaway:**  
The draft failed due to a **duplicate section `a`** (R15, step 5) and potential omissions (e.g., relocation sections). Future tasks must ensure **no duplicates** and verify all attribute-driven section requirements (e.g., `cross_city_move` → relocation sections).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**  
1. **Sections `a` (Position & Start Date) and `b` (Contact Info)** are **always required**, regardless of attributes.  
2. **Section `c` (Training Session & Date)** is included when `cohort_training` is **true**.  
3. **Section `f` (Access Slot)** is included when `normally_remote` is **true**.  

**Applicability:**  
- The observed conditions (`cohort_training: true`, `normally_remote: true`) triggered the inclusion of sections `c` and `f`, alongside the always-required sections `a` and `b`.  
- Attributes like `support_requested` (true) and `cross_city_move` (false) did not influence section inclusion in this case.  

**Unresolved Alternatives:**  
- **Untested possibilities:** Whether `support_requested: true` or `company_equipment: false` would require/exclude other sections (e.g., relocation details, equipment info).  
- **Ruled out:** Sections related to relocation (e.g., `relocation_contact`, `handover_method`) were not included, as `cross_city_move` was false.  

**Evidence:**  
- Trajectory `R16` (task_success: true) included sections `a`, `b`, `c`, and `f` under the observed flags.  
- No alternative section configurations were tested in this episode.  

**Note:** A single example cannot establish universal rules. Future cases must validate these inferences against differing attribute combinations.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Section Inclusion Rules

**Established Inclusions (Evidence):**  
- **Section e (Relocation Details):** Required when `cross_city_move` and `support_requested` are both **true** (observed in trajectory R17).  
- **Section d (Handover Method):** Required when `company_equipment` is **true** (observed in trajectory R17).  
- **Sections a (Position/Start Date), b (Contact Info):** Always included, regardless of flags (observed in trajectory R17).  
- **Section f (Access Slot):** Included when `training_date` is present in the reference data (observed in trajectory R17).  

**Excluded Possibilities (Evidence Rules Out):**  
- No evidence supports that `normally_remote` alone or in combination with other flags affects section inclusion.  
- No evidence confirms that `cohort_training` (false in R17) influences any section.  

**Unresolved Alternatives (Untested):**  
- Whether `training_session` (e.g., "TR-8031") alone or with `training_date` triggers section f.  
- Whether other combinations of flags (e.g., `normally_remote` + `company_equipment`) might influence sections not observed here.  
- Whether sections like c or g (not used in R17) are conditionally required under different flag states.  

**Notes:**  
This skill is provisional. A single example cannot confirm universal rules. For instance, section e might also appear in cases where `support_requested` is false but `cross_city_move` is true, or vice versa. Further testing is needed to validate these inferences.  

**Cited Trajectory:** R17 (task_success: true).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Inclusion Rules (Evidence from R18):**
- **Section 'e' (Relocation Support)** is included when `cross_city_move` is **true** and `support_requested` is **true**.  
  *(Observed in R18: Both flags were true, and section 'e' was written.)*

- **Section 'c' (Training Details)** is included when `cohort_training` is **true**.  
  *(Observed in R18: `cohort_training` was true, and section 'c' was written.)*

- **Section 'f' (Access Slot)** is included when `normally_remote` is **true**.  
  *(Observed in R18: `normally_remote` was true, and section 'f' was written.)*

**Excluded Cases (Evidence from R18):**
- **Section 'd' (Company Equipment)** is **not** included when `company_equipment` is **false**.  
  *(Observed in R18: `company_equipment` was false, and no section 'd' was written.)*

**Unresolved Alternatives:**
- The policy allows sections to depend on **at most two attributes**. No evidence here confirms whether combinations like `cross_city_move` + `normally_remote` (both true in R18) are necessary for section 'e' or if other attributes (e.g., `support_requested`) are sufficient alone.  
- No evidence rules out sections like 'g' (Benefits) or 'h' (Referral Code) from being required under other attribute combinations.  

**Caveat:**  
A single successful episode cannot establish universal rules. For example, section 'e' might also be required if `cross_city_move` is true **without** `support_requested`, but this case is untested. Similarly, sections not written here (e.g., 'd') might be required under different attribute configurations.  

**Trajectory Evidence:**  
- R18: `task_success` = true, sections [a, b, c, e, f] included.  
- Flags: `cohort_training`=true, `cross_city_move`=true, `support_requested`=true, `normally_remote`=true.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rule:**  
When `cross_city_move` is **true** and `support_requested` is **true**, **section e** (relocation details) is included in the letter. This is supported by trajectory **R19**, where both flags were true, and section e was written with correct fields (`relocation_contact`, `relocation_deadline`).

**Other Inclusions:**  
- **Sections a (position/start date), b (contact info), and d (handover method/date)** were included in R19 regardless of flag values. These may be universally required sections for all onboarding letters.  
- **Section c (training details)** and **section f (equipment)** were not written in R19, even though `cohort_training` and `company_equipment` were true. This leaves their inclusion rules unresolved.

**Untested Possibilities:**  
- Whether `cohort_training` (true in R19) requires a section for training details (e.g., `training_session`, `training_date`).  
- Whether `company_equipment` (true in R19) requires a section about issued equipment.  

**Excluded Possibilities:**  
- The evidence in R19 does not support or rule out the idea that `normally_remote` (false in R19) affects section inclusion. No section related to remote work was written, but this may be unrelated to the flags.  

**Note:** A single example cannot establish universal rules. Further episodes are needed to confirm dependencies for sections c, f, and others.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Onboarding Letter Preparation

**Rule 1: Section Inclusion Based on Flags**  
- **Training Section (c)** is included when `cohort_training` is **true** (e.g., `T27` included section c with training details).  
- **Handover Section (d)** is included when `company_equipment` is **true** (e.g., `T27` included section d for equipment handover).  
- **Relocation Support Sections** are excluded when `cross_city_move` is **false**, even if `support_requested` is **true** (e.g., `T27` omitted relocation-specific sections despite `support_requested: true`).  
- **Remote Work Sections** are not explicitly triggered by `normally_remote: true` in this case (e.g., `T27` did not include a remote work section).  

**Rule 2: Field Accuracy from Reference Data**  
- **Mandatory fields** (e.g., `access_slot` in section f) must be copied **exactly** from the work order’s reference data. In `T27`, an incorrect `access_slot` value (`2028-07-17`) caused a failed submission, despite correct section inclusion.  

**Unresolved Alternatives**  
- **Section f** (access slot) may be required only if `normally_remote: true` or `cohort_training: true` (both true in `T27`), but its inclusion is not explicitly tied to these flags in the policy.  
- **Remote work sections** may be conditionally required based on `normally_remote`, but this was not validated in `T27`.  

**Evidence**  
- `T27` successfully included sections a, b, c, d (rewarded steps) but failed due to an incorrect `access_slot` in section f.  
- `cross_city_move: false` excluded relocation-related sections, despite `support_requested: true`.  

**Conclusion**  
Sections are included based on flag combinations, but field accuracy is non-negotiable. Always verify field values against the reference data, and test edge cases (e.g., `normally_remote` with/without remote-specific sections).
</trajectory_skill>