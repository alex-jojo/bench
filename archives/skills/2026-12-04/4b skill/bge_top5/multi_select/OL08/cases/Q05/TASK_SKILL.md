<trajectory_skill id="R05">


**Provisional Skill: Onboarding Letter Section Inclusion Based on Attributes**  

**Supported Rules:**  
- **Cohort Training (true):** The "Training" section (section `c`) is included, as evidenced by the successful write_section call for `training_session` and `training_date` (trajectory ID: `R05`, step 3).  
- **Cross-City Move (true):** The "Relocation" section (section `e`) is included, with fields `relocation_contact` and `relocation_deadline` correctly populated (trajectory ID: `R05`, step 5).  
- **Normally Remote (true):** No section explicitly tied to remote work is included in the draft, suggesting this attribute may not trigger a required section (trajectory ID: `R05`, final draft).  

**Un-tested Possibility:**  
- **Company Equipment (true):** The draft does not include a section for company equipment (e.g., `equipment_details`), despite the attribute being true. This may indicate that this attribute does not mandate a section, though the reference sheet includes values for all sections, including those not applied.  

**Evidence for Exclusion:**  
- The "Relocation" section (section `e`) is included despite `support_requested` being false, as the policy prioritizes attributes (e.g., `cross_city_move`) over explicit requests. This aligns with the policy’s rule that sections are determined by attributes, not requests.  

**Unresolved Alternative:**  
- **Access Slot/Referral Code:** The reference data includes fields like `access_slot` and `referral_code`, but the draft does not include sections for these. Whether these fields are required depends on untested attributes (e.g., `normally_remote`), which are not explicitly linked to section inclusion in the trajectory.  

**Key Trajectory Cite:**  
- Successful inclusion of sections `a`–`e` (trajectory ID: `R05`, steps 1–5) confirms that attributes like `cohort_training`, `cross_city_move`, and `normally_remote` directly influence section inclusion. The task_success failure may stem from unaddressed attributes (e.g., `company_equipment`) or incomplete validation of field values.
</trajectory_skill>

<trajectory_skill id="R06">


**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

**Supported Rules:**  
1. **Section `a` (Position and Start Date):** Required when the employee’s `normally_remote` is true (as in this case, `normally_remote: true`). The observation confirms this section was included with correct fields (`position`: "Design Assistant", `start_date`: "2027-07-26").  
2. **Section `b` (Contact Info):** Required when the employee’s `normally_remote` is true (as in this case). The observation confirms this section was included with correct fields (`contact_name`: "Casey Moss", `contact_email`: "casey.moss@example.org").  
3. **Section `d` (Handover Details):** Required when the employee’s `company_equipment` is true (as in this case, `company_equipment: true`). The observation confirms this section was included with correct fields (`handover_method`: "desk pickup", `handover_date`: "2027-07-23").  
4. **Section `f` (Access Slot):** Required when the employee’s `normally_remote` is true (as in this case). The observation confirms this section was included with correct fields (`access_slot`: "2027-07-26 14:00 UTC").  

**Excluded Sections:**  
- **Section `c` (Training Session/Date):** Excluded because `cohort_training` is false. The reference data includes `training_session` and `training_date`, but these are not included in the final draft, aligning with the policy of excluding sections when their attributes are false.  
- **Section `e` (Relocation Contact/Deadline):** Excluded because `support_requested` is false. The reference data includes `relocation_contact` and `relocation_deadline`, but these are not included in the final draft, consistent with the policy.  

**Unresolved Alternative:**  
- **Section `g` (Benefit Name):** The reference data includes `benefit_name` ("book voucher"), but this section is not included in the final draft. While the flags do not explicitly require it, the policy allows for sections to be required based on at most two attributes. However, no attribute in this case directly links to `benefit_name`, leaving its inclusion untested.  

**Conclusion:**  
The observed conditions (e.g., `normally_remote: true`, `company_equipment: true`) definitively require sections `a`, `b`, `d`, and `f`. Other sections are excluded based on false attributes. The inclusion of `benefit_name` remains unresolved, as no attribute directly supports its inclusion.
</trajectory_skill>

<trajectory_skill id="R14">


**Provisional Skill: Onboarding Letter Sections Based on Employee Attributes**  

**Supported Rules:**  
1. **Cohort Training (true):** Include section `c` (training_session, training_date).  
2. **Cross-City Move (true) + Support Requested (true):** Include section `e` (relocation_contact, relocation_deadline).  
3. **Normally Remote (true):** Include section `f` (access_slot).  
4. **Position and Start Date (always required):** Include section `a` (position, start_date).  
5. **Contact Information (always required):** Include section `b` (contact_name, contact_email).  

**Unresolved Alternative:**  
- **Section `x` (referral_code):** The reference material includes it, but the reward for this section was **0** (no reward). This suggests it may not be required under the current conditions, though the policy allows for alternative explanations (e.g., optional fields not tied to attributes).  

**Evidence:**  
- **Included Sections (a, b, c, e, f):** All have reward values of **1**, confirming they are required based on the employee’s attributes (cohort training, cross-city move, remote work, and contact details).  
- **Excluded Section (x):** The reward for `x` was **0**, and no further steps were taken to add it, aligning with the policy that sections are required only if tied to attributes.  

**Conclusion:**  
The letter must include sections `a`, `b`, `c`, `e`, and `f` based on the employee’s attributes. Section `x` is not required in this case, though it may be included in other scenarios.
</trajectory_skill>

<trajectory_skill id="R18">


**Provisional Skill: Onboarding Letter Sections Based on Work Order Flags**  

**Supported Rules:**  
1. **`section a` (Position/Start Date):** Always required. The position ("Office Coordinator") and start date ("2027-08-09") are explicitly provided in the work order and are universally necessary for onboarding.  
2. **`section b` (Contact Info):** Always required. The contact name ("Alex Reed") and email ("alex.reed@example.org") are mandatory for communication and are not contingent on any flags.  
3. **`section d` (Handover):** Required when `company_equipment` is true. The handover method ("desk pickup") and date ("2027-08-06") are included because the company issues equipment (`company_equipment: true`).  
4. **`section e` (Relocation):** Required when `support_requested` is true. The relocation contact ("Pat North") and deadline ("2027-08-16") are included despite `cross_city_move: false`, as the employee requested relocation support.  
5. **`section f` (Access Slot):** Required when `normally_remote` is true. The access slot ("2027-08-09 09:30 UTC") aligns with the employee’s remote work status.  

**Unresolved Alternative:**  
- **`section c` (Training):** The training session ("TR-8390") and date ("2027-08-10") are not included in the final draft, despite `cohort_training: false`. This could reflect a policy that excludes training sections when cohort training is not required, but the evidence does not definitively rule out alternative explanations (e.g., training is optional but not required).  

**Evidence Cited:**  
- **Included Sections:** Trajectory `R18` includes `a`, `b`, `d`, `e`, `f` with correct field values, confirming their necessity.  
- **Excluded Sections:** `c` (training) is omitted, aligning with `cohort_training: false`, but `section g` (e.g., benefit info) is not included, even though `benefit_name` is provided in the reference. This suggests that benefits are not required unless explicitly tied to flags (e.g., `support_requested`).  

**Conclusion:**  
The final letter includes sections based on explicit flags (`company_equipment`, `support_requested`, `normally_remote`) and universal requirements (`a`, `b`). The inclusion of `e` despite `cross_city_move: false` is supported by `support_requested: true`, but the exclusion of `c` and `g` remains untested.
</trajectory_skill>

<trajectory_skill id="R20">


**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

**Supported Rules:**  
1. **Section a (Position & Start Date):** Always required. The employee’s position and start date are mandatory regardless of attributes.  
2. **Section b (Contact Info):** Required for all employees. Contact name and email are included in the draft, consistent with the reference.  
3. **Section c (Training):** Required when `cohort_training` is true. The employee attends cohort training (`cohort_training: true`), so section c (training session and date) is included.  
4. **Section e (Relocation):** Required when `cross_city_move` is true. The employee is moving cross-city (`cross_city_move: true`), so section e (relocation contact and deadline) is included.  
5. **Section f (Access Slot):** Required when `normally_remote` is true. The employee works remotely (`normally_remote: true`), so section f (access slot) is included.  

**Excluded Section:**  
- **Section d (Handover Details):** Not included in the draft. The employee is moving cross-city (`cross_city_move: true`) but did not request relocation support (`support_requested: false`). While the reference includes handover method and date, the policy rules out section d in this case due to the absence of a relocation support request.  

**Unresolved Alternative:**  
- **Section d’s applicability:** If `support_requested` were true, section d might be required. However, in this instance, the lack of a support request excludes it. The policy does not explicitly define when handover details are required, leaving this scenario unresolved.  

**Evidence Cited:**  
- **Trajectory ID R20:** The draft includes sections a, b, c, e, f with correct fields. Section d is omitted.  
- **Work Order Flags:** `cohort_training: true`, `cross_city_move: true`, `normally_remote: true`, `support_requested: false`.  
- **Reference Data:** Section d’s fields are present in the reference but not included in the final draft.  

**Conclusion:** The letter includes sections based on explicit attributes (cohort training, cross-city move, remote work) and always-required fields (position, contact info). Section d is excluded due to the absence of a relocation support request, but this remains an untested case under the policy.
</trajectory_skill>