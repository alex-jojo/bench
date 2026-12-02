<trajectory_skill id="R04">


**Provisional Skill: Onboarding Letter Section Requirements and Validation**  

**Supported Rules:**  
1. **Section `d` (Handover Details) is required** when `support_requested` is true (as in this case, `support_requested` is true). The reference includes `handover_method` and `handover_date`, and the policy mandates including all catalog sections if they apply.  
2. **Section `f` (Access Slot) must use the exact value from the work order** (`access_slot`: "2027-09-27 14:00 UTC"). The incorrect value ("2028-07-17 14:00 UTC") in this episode rules out a valid submission.  

**Evidence Rules Out:**  
- **Section `d` is not optional** in this case. The reference explicitly includes `handover_method` and `handover_date`, and the `support_requested` flag (true) implies relocation support is needed, which aligns with handover details.  

**Untested Possibility:**  
- **Whether `normally_remote` (false) affects section inclusion**. While `normally_remote` is false, the policy does not link it to section requirements. No evidence in this episode resolves this ambiguity.  

**Unresolved Alternatives:**  
- **Section `d` might be omitted if `cross_city_move` is false** (as here, `cross_city_move` is false). However, the reference includes `handover_method` regardless of `cross_city_move`, and the policy requires including all sections if they apply. This remains unresolved.  

**Key Takeaway:**  
The letter failed due to missing section `d` and an incorrect `access_slot` in section `f`. Section `d` is required when `support_requested` is true, and all fields must match the reference.
</trajectory_skill>

<trajectory_skill id="R11">


**Provisional Skill:**  
The onboarding letter includes sections based on the work order's attributes. **Sections a (position/start_date), b (contact info), c (training), e (relocation), and f (access slot)** are required when:  
- `cohort_training` is true (section c),  
- `cross_city_move` is true (section e),  
- `normally_remote` is false (section f).  

**Evidence for inclusion:**  
- `cohort_training: true` → section c (training details) is included.  
- `cross_city_move: true` → section e (relocation contact/deadline) is included.  
- `normally_remote: false` → section f (access slot) is included.  
- `position` and `contact info` are always required (as per reference and task context).  

**Evidence for exclusion:**  
- `support_requested: false` → sections d (handover method/date), g (referral code), and h (benefit name) are not included, as their fields are not required under the current flags.  

**Unresolved alternatives:**  
- **Section d (handover_method/handover_date):** While `cross_city_move` is true, the absence of `support_requested: true` may rule out its inclusion. However, the reference provides values for these fields, and their exclusion could depend on untested policies (e.g., whether relocation support is tied to `support_requested`).  
- **Section g (referral_code) and h (benefit_name):** These fields are present in the reference but not included in the draft. Their inclusion might depend on untested conditions (e.g., `normally_remote` or `company_equipment`), though the current flags do not explicitly require them.  

**Conclusion:**  
The draft correctly includes sections based on the flags, but untested scenarios (e.g., handover details or benefits) remain unresolved. The policy appears to prioritize sections tied to explicit flags like `cohort_training` and `cross_city_move`, while other sections are excluded unless explicitly required.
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