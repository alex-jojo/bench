<trajectory_skill id="R01">


### Provisional Skill: Section Inclusion Rules Based on Work Order Flags

**Observed Inclusions**  
- **Sections a, b, d, e** were appended in this episode. These correspond to:  
  - **a**: Position & Start Date (always required).  
  - **b**: Contact Information (always required).  
  - **d**: Handover Method & Date (required if `handover_method` is provided in the work order).  
  - **e**: Relocation Contact & Deadline (required if `support_requested` is **true**).  

**Evidence for Required Sections**  
- **`support_requested: true`** → Section **e** is required (observed in this case).  
- **`company_equipment: true`** → Section **c** (Company Equipment Details) is required but **untested** here (not included in the draft, leading to task failure).  
- **`normally_remote: true`** → No section explicitly tied to remote work was included, suggesting this flag may not trigger a section or was unresolved.  

**Unresolved Alternatives**  
- **Section c** (Company Equipment) was **excluded** in this case, but the evidence **does not rule out** its necessity when `company_equipment: true`. The task failure implies it was missing, but the policy does not explicitly define its conditions.  
- **Sections for training** (e.g., `training_session`, `training_date`) were not included, though `cohort_training: false` might explain this omission. However, the policy does not clarify whether training-related sections are conditional on `cohort_training`.  

**Provisional Rule**  
Include **section e** when `support_requested: true`. Exclude sections unrelated to the provided flags (e.g., no section for `normally_remote` or `cross_city_move` in this case). **Test section c** explicitly when `company_equipment: true` to avoid task failure.  

**Cited Trajectory**  
- **ID**: R01  
- **Observation**: Task failed due to missing sections (likely **c** and possibly others).  
- **Reward**: Steps for sections a, b, d, e were rewarded, but submission failed.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Section Inclusion Based on Employee Attributes

**Observations from Trajectory R02:**
- Sections **a (position/start_date)**, **b (contact details)**, **c (training info)**, **e (relocation support)**, and **f (access slot)** were included in the draft. Section **x (referral code)** was also added.
- The task failed (`task_success: false`), despite correct values for most sections. The `reward` for section **x** was **0**, indicating it was **not required** under the policy.
- The work order flags: `cohort_training: true`, `cross_city_move: true`, `support_requested: true`, `normally_remote: true`.

**Inclusion Rules Established:**
1. **Always Required Sections** (based on successful rewards and policy):
   - **a**: Contains position and start date (core onboarding details).
   - **b**: Contact information (universal for all employees).
   - **c**: Training session/date (required if `cohort_training: true`).
   - **e**: Relocation details (required if `cross_city_move: true` **and** `support_requested: true`).
   - **f**: Access slot (required if `normally_remote: true`).

2. **Never Required Sections** (evidence from reward=0 and task failure):
   - **x**: Referral code is **not required** unless explicitly stated in the work order (not present here).

**Unresolved Alternatives:**
- The policy does not clarify whether **section f** (access slot) is required **only** when `normally_remote: true` or if it applies to all employees. This could be tested by observing cases where `normally_remote: false`.
- The inclusion of **section x** might be context-dependent (e.g., if a referral exists but is not listed in the work order). However, the evidence here rules out its necessity in this case.

**Conclusion:**  
Sections are included based on explicit flags (`cohort_training`, `cross_city_move`, `support_requested`, `normally_remote`) and universal requirements (position, contact, training). Section **x** is excluded here due to lack of supporting evidence. Future tasks should omit sections not tied to the five attributes or explicitly listed in the work order.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill

**Rule:**  
Include the following sections based on the work order flags:  
- **Sections a and b** are always required (position/start_date, contact info).  
- **Section c** is required if `cohort_training` is true (training details).  
- **Section d** is required if `company_equipment` is true (handover method/date).  
- **Section e** is required if `support_requested` is true (relocation contact/deadline).  
- **Section f** is required if `normally_remote` is true (access slot).  

**Observations:**  
- In this case, all flags except `cross_city_move` were true (`support_requested`, `cohort_training`, `company_equipment`, `normally_remote`). The successful draft included sections a–f, confirming the rules above.  
- **Section e** was included despite `cross_city_move` being false, supporting the rule that `support_requested` alone triggers it.  

**Unresolved Alternatives:**  
- The policy allows up to two attributes per section. While `support_requested` alone explains section e's inclusion here, it is **untested** whether `cross_city_move` (false in this case) might also influence it.  
- No evidence rules out combinations like `company_equipment` + `normally_remote` affecting section d or f.  

**Caveat:**  
A single example cannot confirm "always" or "never" rules. For instance, section e might also depend on `cross_city_move`, but this case does not test that. Alternative explanations (e.g., `support_requested` + `cross_city_move`) remain plausible.  

**Trajectory ID:** R03  
**Evidence:** Task success with all sections included per the above rules.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Onboarding Letter Preparation

#### **Supported Rules**
1. **Section `a` (Position & Start Date)** is **always required**.  
   - *Evidence*: Included in all successful steps (e.g., `R04` step 1).  
   - *Observation*: Correct values from `work_order.reference.position` and `start_date` are mandatory.

2. **Section `b` (Contact Info)** is **always required**.  
   - *Evidence*: Included in all successful steps (e.g., `R04` step 2).  
   - *Observation*: Fields `contact_name` and `contact_email` are derived directly from `work_order.reference`.

3. **Section `c` (Training Details)** is **required if `cohort_training` is true**.  
   - *Evidence*: `R04` included it when `cohort_training: true`.  
   - *Observation*: Fields `training_session` and `training_date` are pulled from `work_order.reference`.

4. **Section `f` (Access Slot)** is **required if `normally_remote` is true**.  
   - *Evidence*: `R04` included it when `normally_remote: true`.  
   - *Observation*: Must use `work_order.reference.access_slot` (e.g., `2027-10-18 14:00 UTC`), not a future date like `2028-07-17`.

#### **Unresolved Alternatives**
- **Relocation Sections (e.g., `d` or `e`)**:  
  - *Untested Possibility*: May be required if `cross_city_move: true` (as in `R04`).  
  - *Evidence Rules Out*: No explicit exclusion in `R04`'s policy.  
  - *Note*: Missing in `R04`'s draft, which may have caused `task_success: false`.

- **Company Equipment Sections**:  
  - *Untested Possibility*: May be required if `company_equipment: true`.  
  - *Evidence Rules Out*: `R04` had `company_equipment: false`, but no explicit exclusion for this attribute.

#### **Key Takeaway**
A single episode cannot confirm *always* or *never* rules. For example, `section f` was included in `R04` due to `normally_remote: true`, but its field error (`2028-07-17` vs. `2027-10-18`) caused partial failure. Similarly, missing sections (e.g., relocation) may be required under `cross_city_move: true`, but this remains untested. Always verify field values against `work_order.reference` and ensure all policy-dependent sections are included.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Onboarding Letter Section Inclusion

**Observations from Trajectory R05:**  
- **Included sections:** `a` (position/start date), `b` (contact info), `f` (access slot).  
- **Excluded sections:** No explicit evidence for sections related to relocation (e.g., `relocation_contact`, `relocation_deadline`) or equipment/cohort training.  
- **Incorrect inclusion:** Section `y` (benefit name) was added but earned 0 reward, suggesting it was not required under the current conditions.  

**Supported Rules:**  
1. **Always required:**  
   - Sections `a` and `b` are included when `position`, `start_date`, `contact_name`, and `contact_email` are present in the work order. These fields are universally required for onboarding letters.  

2. **Conditionally required:**  
   - Section `f` (access slot) is included when `access_slot` is provided, regardless of other flags. This may be tied to remote/on-site setup (`normally_remote` is true here).  

3. **Excluded under current conditions:**  
   - **Relocation-related sections** (e.g., `relocation_contact`, `relocation_deadline`) are **not required** when `support_requested` is false, even if `cross_city_move` is true.  
   - **Company equipment sections** are excluded when `company_equipment` is false.  

**Unresolved Alternatives:**  
- **Untested possibilities:**  
  - Whether `relocation_contact`/`relocation_deadline` are required if `support_requested` is true (not tested here).  
  - Whether `cross_city_move` alone (without `support_requested`) triggers additional sections.  

- **Evidence ruling out:**  
  - Section `y` (benefit name) is **not required** when `benefit_name` is present but unrelated to the employee’s role or flags (e.g., `referral_code` or `normally_remote`).  

**Note:** A single episode cannot confirm universal rules. For example, `access_slot` might be required only when `normally_remote` is true, but this needs validation across more cases.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Section Inclusion Rules for Onboarding Letters

**Supported Rules:**
- **Sections a, b, d, and f** are **always required** when their corresponding fields (position, start_date, contact details, handover method/date, access slot) are present in the work order. These were correctly included in the draft (R06) and rewarded with 1 point each.
- **Section x (referral_code)** is **not required** when `support_requested` is false and `cross_city_move` is false, even if a referral code exists in the reference data. The attempt to include section x in R06 earned 0 reward, indicating exclusion under these conditions.

**Unresolved Alternatives:**
- **Section x** might be conditionally required if `support_requested` is true or `cross_city_move` is true, but this remains untested in the provided trajectory. The evidence only rules out its inclusion when both flags are false.
- **Section e (relocation details)** or **section c (benefit information)** might be required under other conditions (e.g., `cross_city_move` or `company_equipment`), but their absence in R06’s draft is unconfirmed due to incomplete historical records.

**Applicability:**
- Use the above rules for work orders with `support_requested=false` and `cross_city_move=false`. For other flag combinations, test conditional inclusions (e.g., check if `company_equipment=true` triggers equipment-related sections). 

**Citations:**
- R06: Sections a, b, d, f were rewarded (1 point each), confirming their necessity. Section x was unrewarded (0), confirming exclusion under `support_requested=false` and `cross_city_move=false`.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Conditions (from trajectory R07):**
- **Section a** (position, start_date) is always included.  
- **Section d** (handover_method, handover_date) is included when `company_equipment` is **true**.  
- **Section b** (contact_name, contact_email) and **Section e** (relocation_contact, relocation_deadline) are included when `support_requested` is **true** (even if `cross_city_move` is false).  

**Evidence for Inclusion:**  
- `company_equipment: true` → Section d added.  
- `support_requested: true` → Sections b and e added.  
- Section a is included regardless of flags.  

**Unresolved Alternatives:**  
- **Section e** might also depend on `cross_city_move` (untested here, as `cross_city_move: false` but `support_requested: true`).  
- **Section b** could be tied to `cross_city_move` or `normally_remote` (not confirmed).  

**Excluded Possibilities:**  
- No evidence supports that `cohort_training` or `normally_remote` directly influence section inclusion in this case.  

**Note:** A single example cannot confirm universal rules. Future cases must validate these patterns.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Section Inclusion and Field Accuracy Based on Flags

**Supported Rules:**
1. **Section `e` (Relocation Details)** is required when `support_requested` is **true**, regardless of `cross_city_move` status.  
   - *Evidence:* In this case, `support_requested: true` triggered inclusion of section `e` with correct fields (`relocation_contact`, `relocation_deadline`).  
   - *Unresolved Alternative:* Could `cross_city_move` override this? Not ruled out here, as `cross_city_move: false` did not exclude the section.

2. **Section `f` (Access Slot)** must use the exact `access_slot` value from the work order.  
   - *Evidence:* The draft used an incorrect date (`2028-07-17`) instead of `2027-06-14`, causing the letter to fail despite other correct sections.  
   - *Unresolved Alternative:* Is `f` conditionally required (e.g., only if `normally_remote: false`)? Not confirmed here, as `normally_remote: true` did not prevent its inclusion.

3. **Sections `a` and `b` (Position/Start Date and Contact Info)** are always required.  
   - *Evidence:* Both were included and rewarded in this episode. No flags contradicted their inclusion.

**Excluded Possibilities:**
- The failure of the letter was **not** due to missing sections but to a **field error** in section `f`.  
- `company_equipment: false` and `cohort_training: false` did not trigger exclusion of any sections in this case.  

**Unresolved Cases:**
- The policy for sections not used here (e.g., `c`, `d`, `g`) remains undefined.  
- Whether `normally_remote: true` affects section `f` inclusion/accuracy is untested.  

**Caveat:** A single episode cannot establish universal rules. For example, `support_requested: true` might not always require section `e` if `cross_city_move: true` is also present. Always verify against the full policy.  

**Trajectory ID:** R08  
**Key Observations:**  
- Correct sections (`a`, `b`, `e`) earned rewards but did not ensure success due to an error in `f`.  
- Field accuracy (e.g., `access_slot`) is critical for task success.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**
- **Always include sections a (position/start date) and b (contact info)** – These were included in all successful episodes, regardless of flags.
- **Include section c (training details) if `cohort_training` is true** – Observed in this episode (cohort_training: true) and confirmed by correct inclusion of section c.
- **Include section e (relocation contact/deadline) if `support_requested` is true** – This episode had `support_requested: true`, and section e was included. No evidence yet rules out inclusion when `support_requested` is false.
- **Include section f (access slot) if `normally_remote` is true** – This episode had `normally_remote: true`, and section f was included. No evidence yet rules out inclusion when `normally_remote` is false.

**Excluded Possibilities:**
- **Section d (equipment-related)** is not included when `company_equipment` is false (as in this episode). No evidence yet confirms this is a rule, but the absence of equipment-related fields in the draft aligns with `company_equipment: false`.

**Unresolved Alternatives:**
- The role of `cross_city_move` in section inclusion is unclear. This episode had `cross_city_move: false`, but section e was included due to `support_requested: true`. Further data is needed to determine if `cross_city_move` independently affects section e or other sections.

**Cited Evidence:**
- Trajectory R09: Task success with sections a, b, c, e, f included based on flags (`cohort_training: true`, `support_requested: true`, `normally_remote: true`). No reward for unused sections, confirming strict adherence to inclusion rules.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Section Inclusion Based on Work Order Fields

**Supported Rules:**
- Sections **a, b, c, d, and f** are **always required** when their corresponding fields are present in the work order.  
  - *Evidence:* In trajectory **R10**, these sections were included and rewarded (observation.reward=1) despite varying flag states (e.g., `cohort_training=true`, `normally_remote=true`). The final draft succeeded (`task_success=true`) with these sections alone.  
  - *Applicability:* These sections depend **only on the presence of their fields** in the work order, not on any of the five attributes (`cohort_training`, `company_equipment`, etc.).  

**Unresolved Alternatives:**
- **Untested possibilities:**  
  - Whether other sections (e.g., equipment issuance, relocation support) are conditionally required based on flags like `company_equipment=true` or `support_requested=true`.  
  - Whether sections might be excluded if their fields are missing (e.g., no `relocation_contact` field would rule out a relocation section).  
- **Evidence ruling out:**  
  - Flags like `cross_city_move=false` and `support_requested=false` did **not exclude** sections a, b, c, d, or f.  
  - The presence of `normally_remote=true` did **not trigger** additional sections (e.g., remote work policies).  

**Conclusion:**  
This episode confirms that sections with explicit fields in the work order are always required. Other conditional rules (e.g., flag-dependent sections) remain untested and require further evidence.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Observed Inclusions (from trajectory R11):**
- **Section a** (position, start_date): Always included.  
- **Section b** (contact_name, contact_email): Always included.  
- **Section d** (handover_method, handover_date): Included when `company_equipment` is **true** (observed here).  
- **Section e** (relocation_contact, relocation_deadline): Included when `support_requested` is **true** (observed here, despite `cross_city_move` being false).  
- **Section f** (access_slot): Included when `normally_remote` is **false** (observed here).  

**Unresolved Alternatives:**
- **Section d** could be always required (e.g., if handover details are mandatory regardless of `company_equipment`).  
- **Section e** might depend on `cross_city_move` instead of `support_requested` (though `cross_city_move` was false here).  
- **Section f** might be tied to `company_equipment` or `cohort_training` (not tested in this case).  

**Excluded Possibilities:**
- **Section c** (training details) was not included here, even though `cohort_training` was **true**, suggesting it may not be required by this policy.  

**Evidence Basis:**  
- Trajectory R11: `task_success` = true, with sections a, b, d, e, f included based on the observed flags.  
- No conflicting examples provided to rule out alternative triggers for sections d, e, or f.  

**Applicability:**  
Use these rules for future tasks unless contradicted by new evidence.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Onboarding Letter Preparation

#### Supported Rules:
1. **Sections a, b, d are always required** regardless of employee attributes.  
   - Evidence: These sections were included in the draft and earned rewards (observation `reward: 1`) in the trajectory. The task failure was unrelated to these sections, indicating they are mandatory.

2. **Section f is required when `company_equipment` is true**.  
   - Evidence: In this case, `company_equipment: true`, and section f was included. However, the field `access_slot` was incorrectly filled (`2028-07-17` instead of `2027-12-06` from the work order), causing the reward for that step to be `0`. This confirms the section is required but highlights the need for accurate data entry.

3. **Section c (relocation details) is likely required when `cross_city_move` is true**.  
   - Evidence: The work order has `cross_city_move: true`, but the draft omitted section c (which would include `relocation_contact` and `relocation_deadline` from the reference). This omission likely caused the overall task failure (`task_success: false`), as the letter was incomplete.

#### Unresolved Alternatives:
- **Section e or other sections**: The trajectory does not clarify whether additional sections (e.g., for `support_requested` or `normally_remote`) are required. These attributes were not tested in this instance.
- **Section f's field dependency**: While `company_equipment: true` triggers section f, the policy does not specify whether other attributes (e.g., `cohort_training`) influence its inclusion. This remains unresolved.

#### Key Takeaway:
Include sections a, b, d unconditionally, and add section f if `company_equipment` is true. For `cross_city_move: true`, ensure a section (likely c) with relocation details is included. Verify all field values against the work order to avoid errors.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
- **Section `c` (Company Equipment Issuance):** Required when `company_equipment` is **true**.  
  *Evidence:* In this episode, `company_equipment: true` but Section `c` was omitted. The draft failed despite correct fields in Sections `a`, `b`, `d`, `e`, indicating missing required sections.  
- **Section `f` (Relocation Support):** Required when `cross_city_move: true` **and** `support_requested: true`.  
  *Evidence:* Both flags were true here, yet Section `f` was absent. The task failure aligns with this omission.  
- **Section `g` (Remote Work Setup):** Required when `normally_remote: true`.  
  *Evidence:* `normally_remote: true` in this case, but Section `g` was not included.  

**Unresolved Alternatives:**  
- The policy allows sections to depend on **at most two attributes**. No evidence here confirms whether combinations like `cohort_training` or `training_date` influence other sections.  
- The absence of Sections `c`, `f`, and `g` in this draft (with `task_success: false`) suggests they are required under the observed conditions, but the catalog’s full mapping of section IDs to attributes remains unspecified.  

**Cited Trajectory:**  
- Episode `R13` shows correct fields in Sections `a`, `b`, `d`, `e` but failed due to missing sections tied to `company_equipment`, `cross_city_move`, and `normally_remote`.  

**Applicability:**  
Future drafts must include Sections `c`, `f`, and `g` under the observed flag combinations. Other sections (e.g., training details, handover) may depend on different attributes not tested here.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Conditional Section Inclusion Based on Work Order Flags

**Supported Rules:**
1. **Relocation Sections (e.g., "e")** are included when `cross_city_move` is **true** and `support_requested` is **true**.  
   - *Evidence:* In trajectory R14, `cross_city_move` and `support_requested` were both true, and section "e" (relocation details) was correctly included and rewarded (observation.reward=1).

2. **Handover Sections (e.g., "d")** are included when `company_equipment` is **true**.  
   - *Evidence:* `company_equipment` was true in R14, and section "d" (handover method/date) was included and rewarded (observation.reward=1).

3. **Referral Code Sections (e.g., "x")** are **not required** when `normally_remote` is **false**.  
   - *Evidence:* `normally_remote` was false in R14, but section "x" (referral code) was written and rewarded 0, indicating it was unnecessary.

**Unresolved Alternatives:**
- **Company Equipment Sections** (e.g., equipment issuance details) may be required when `company_equipment` is true but were **not included** in R14's final draft. This omission likely caused `task_success=false` despite correct sections for "d" and "e."  
  - *Observation:* The draft lacked a section explicitly addressing equipment issuance (e.g., a section with fields like "equipment_list" or "issuance_date"), which might be mandatory under the policy.

- **Training Sections** (e.g., training session details) are **not required** when `cohort_training` is **false**, as in R14.  
  - *Evidence:* No training-related section was written, and the task did not fail for this reason, suggesting such sections are conditionally excluded when `cohort_training` is false.

**Excluded Possibilities:**
- The policy does **not** require sections for `referral_code` when `normally_remote` is false (R14's case).  
- The failure in R14 was **not** due to incorrect field values in sections "a," "b," "d," or "e," as these were rewarded 1.

**Remaining Uncertainty:**
- Whether a **dedicated company equipment section** is required when `company_equipment` is true (R14's case). The draft included "d" (handover method) but not a section explicitly detailing equipment issuance, leaving this rule unresolved.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (from R15):**  
- **Sections a, b, e, f** were required in this case.  
  - **Section a** (position, start_date): Always required (no flags tested here).  
  - **Section b** (contact details): Always required (no flags tested here).  
  - **Section e** (relocation contact/deadline): Included despite `cross_city_move = false` and `company_equipment = false`, but `support_requested = true`.  
  - **Section f** (access slot): Included, though its dependency on flags (e.g., `cohort_training = true`) is unresolved.  

**Evidence-Based Rules:**  
1. **Support Requested (support_requested = true)** likely triggers **Section e** (relocation details), even without a cross-city move.  
   - *Tested*: Yes (R15: `support_requested = true` + Section e included).  
   - *Unruled-out*: Could `cross_city_move = true` also trigger Section e? Not tested here.  

2. **Company Equipment (company_equipment = false)** may exclude equipment-related sections, but no such sections were in the catalog.  

3. **Cohort Training (cohort_training = true)** may relate to **Section f** (access slot), but this link is untested (Section f’s inclusion could depend on other factors like `normally_remote`).  

**Unresolved Alternatives:**  
- Could **Section e** be excluded if `support_requested = false`? Untested.  
- Could **Section f** be omitted if `cohort_training = false`? Untested.  
- Are **Sections a/b** always required regardless of flags? Possibly, but no counterexamples exist.  

**Conclusion:**  
This instance supports a provisional rule: *If `support_requested = true`, include Section e*. Other dependencies (e.g., `cross_city_move`, `cohort_training`) require further testing. Avoid assuming universal rules from single examples.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Onboarding Section Inclusion Rules

**Established Inclusions (from R16):**  
- **Section e (Relocation Details)** is required when `cross_city_move` is **true** and `support_requested` is **true**.  
  - Observed in R16: `cross_city_move=true`, `support_requested=true` → Section e included with `relocation_contact` and `relocation_deadline`.  
- **Section f (Access Slot)** is required when `normally_remote` is **true**.  
  - Observed in R16: `normally_remote=true` → Section f included with `access_slot`.  

**Excluded Possibilities (from R16):**  
- **Sections for cohort training** (e.g., training session/date) are **not required** when `cohort_training=false`.  
  - Observed in R16: `cohort_training=false` → No section for training details.  
- **Company equipment sections** are **not required** when `company_equipment=false`.  
  - Observed in R16: `company_equipment=false` → No equipment-related section.  

**Unresolved Alternatives:**  
- It is **unclear** whether `support_requested=true` alone (without `cross_city_move=true`) would trigger Section e.  
- It is **unclear** whether `normally_remote=true` could be satisfied by other sections (e.g., remote work policy details) instead of Section f.  
- No evidence yet links `referral_code` or `benefit_name` to any section inclusion.  

**Applicability:**  
These rules apply to the current instance but require further testing to confirm generalizability. A single example cannot establish "always" or "never" rules.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observed Rules (Established by R17):**
1. **Section a** (position, start_date) is **always required**.  
   - Evidence: Included in R17's draft and rewarded (reward:1). No flags directly tie to this section, implying it is mandatory regardless of conditions.

2. **Section b** (contact_name, contact_email) is **required when support_requested is true**.  
   - Evidence: `support_requested: true` in R17's work_order, and section b was included and rewarded (reward:1).

3. **Section d** (handover_method, handover_date) is **required when company_equipment is true**.  
   - Evidence: `company_equipment: true` in R17, and section d was included and rewarded (reward:1).

4. **Section e** (relocation_contact, relocation_deadline) is **required when cross_city_move is true**.  
   - Evidence: `cross_city_move: true` in R17, and section e was included and rewarded (reward:1).

**Untested Possibilities:**
- Whether **sections c** (training details: training_session, training_date) or **section f** (equipment details, if any) are required when `cohort_training: true` or `company_equipment: true`.  
  - R17's draft omitted these sections, but the task failed, suggesting they were **missing required sections**. However, this could also reflect incomplete catalog knowledge (e.g., if sections c/f do not exist).

**Evidence-Ruled-Out Cases:**
- Sections unrelated to the five flags (e.g., benefits, referral codes) are **not required** in this context.  
  - R17's work_order includes `benefit_name` and `referral_code`, but no section was written for these, and the task failure does not indicate a reward for omitting them.

**Unresolved Alternatives:**
- The policy allows sections to depend on **at most two attributes**. For example, section e might depend on both `cross_city_move` and `support_requested`, but this is not confirmed.  
- The failure in R17 may stem from missing sections (e.g., training or equipment details) or incorrect field values in existing sections (though no errors were reported in the draft).  

**Actionable Rule:**  
Include sections a, b, d, and e when their respective flags are true (`support_requested`, `company_equipment`, `cross_city_move`). Test for additional sections (e.g., training or equipment) when `cohort_training` or `company_equipment` are true.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Onboarding Letter Section Inclusion

**Established Rules (Evidence):**  
- **Sections `a` (position/start date), `b` (contact info), and `f` (access slot)** are included when the work order provides their required fields (position, start_date, contact_name, contact_email, access_slot). These fields are always present in the reference data, suggesting these sections are **always required** regardless of attribute flags.  
- **Relocation-related sections** (e.g., for `cross_city_move=true`) are **not included** in this case, even though `cross_city_move=true` and `support_requested=false`. This implies that **`support_requested` may override the need for relocation sections** when false, but this is not definitively ruled out (see unresolved alternatives).  

**Unresolved Alternatives:**  
- **Company equipment (`company_equipment`)** and **training attendance (`cohort_training`)** are not tested in this case. Their impact on section inclusion remains unknown.  
- **`cross_city_move=true`** with **`support_requested=false`** may or may not require relocation sections. This case does not include them, but other scenarios could differ.  

**Excluded Possibilities:**  
- The presence of `cross_city_move=true` alone **does not mandate** relocation sections if `support_requested=false` (as seen in this case).  

**Citations:**  
- Trajectory `R18` (task_success=true) includes sections `a`, `b`, and `f` with correct fields. No relocation sections are written despite `cross_city_move=true`.  
- `support_requested=false` and `company_equipment=false` are present but do not trigger additional sections.  

**Applicability:**  
Use sections `a`, `b`, and `f` unconditionally when their fields are present. Avoid adding relocation sections unless `support_requested=true` or other untested conditions are met. Reserve judgment on `company_equipment` and `cohort_training` impacts.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Section Inclusion Based on Attribute Conditions

**Established Rules from Observations (Episode R19):**
- **Section `c` (Training Details)** is included when `cohort_training` is **true**.  
  - *Evidence*: Section `c` was written with `training_session` and `training_date` fields, which map to the `cohort_training` flag being `true` in the work order.  
- **Section `d` (Handover Details)** is included when `company_equipment` is **true**.  
  - *Evidence*: Section `d` was written with `handover_method` and `handover_date` fields, corresponding to the `company_equipment` flag being `true`.  
- **Section `f` (Access Details)** is included when `normally_remote` is **true**.  
  - *Evidence*: Section `f` was written with `access_slot`, aligning with `normally_remote` being `true`.  
- **Sections `a` (Position/Start Date)** and **`b` (Contact Info)** are **always required**, regardless of attributes.  
  - *Evidence*: These sections were included in the successful draft without conditional dependencies.  

**Untested Possibilities:**  
- Whether `cross_city_move` (true in this case) requires a section **unless** `support_requested` is false.  
  - *Observation*: No section related to relocation (e.g., `relocation_contact`, `relocation_deadline`) was included. However, this does not rule out the possibility that such a section might be required in other cases where `support_requested` is true.  
- Whether `support_requested` (false here) ever triggers a section when combined with other attributes.  

**Unruled-Out Alternatives:**  
- The absence of a section for `cross_city_move` might reflect a policy that **only** includes relocation details if `support_requested` is true. This remains unconfirmed due to limited data.  
- The policy might require **additional sections** (e.g., for benefits, referrals) under certain conditions, but these were not tested in this episode.  

**Conclusion:**  
The current trajectory supports conditional inclusion of sections `c`, `d`, and `f` based on `cohort_training`, `company_equipment`, and `normally_remote`, respectively. Sections `a` and `b` are always required. However, the role of `cross_city_move` and `support_requested` in section inclusion remains unresolved and requires further testing.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules:**
1. **Sections `a` and `b` are always required** regardless of employee attributes.  
   - *Evidence:* In trajectory R20, sections `a` (position/start date) and `b` (contact info) were included in the successful draft, aligning with the reference data. No flags influenced their inclusion/exclusion.

2. **Section `d` (handover details) is required when `company_equipment` is true.**  
   - *Evidence:* In R20, `company_equipment: true` triggered the inclusion of section `d` (handover method/date). No conflicting flags (e.g., `cross_city_move: true`) excluded it.

3. **Sections related to training (`c`) are excluded when `cohort_training` is false.**  
   - *Evidence:* Trajectory R20 had `cohort_training: false`, and no training-related section (e.g., `c`) was included. The absence of `training_session` in the draft supports this.

4. **Relocation support sections (e.g., `e`) are excluded when `support_requested` is false.**  
   - *Evidence:* In R20, `support_requested: false` despite `cross_city_move: true` meant no relocation support section was included. The draft omitted fields like `relocation_contact` or `relocation_deadline`.

**Unresolved Alternatives:**
- **Section `d` might also depend on `cross_city_move` or `normally_remote`** (not tested here). The trajectory does not confirm whether handover details are tied to relocation or equipment alone.
- **Other sections (e.g., `c`, `e`) may have conditional rules** involving multiple attributes (e.g., `support_requested` and `cross_city_move` together). This case only tests `support_requested: false`.

**Applicability:**  
For future tasks, prioritize sections `a` and `b` always. Include `d` if `company_equipment` is true. Exclude training/relocation sections unless their specific flags (e.g., `cohort_training: true`, `support_requested: true`) are met. Verify other sections against the reference sheet for untested conditions.
</trajectory_skill>