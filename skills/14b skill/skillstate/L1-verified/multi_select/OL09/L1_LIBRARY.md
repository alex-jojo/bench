# L1 Skill Library

## OL09-001

The L1 skill involves recognizing that adding 'Onboarding contact' (b) is initially necessary, as evidenced by rewards in examples where it was added first. However, task success depends on evaluating all five facts against the catalog. For instance, if company_equipment is true, 'Equipment handover' (d) is required; if support_requested is true, 'Relocation support' (e) is needed. Agents must continue adding sections based on explicit fact-to-section mappings (e.g., 'Relocation support' for support_requested=true) until all required IDs are included exactly once before submission. Ambiguities in the policy (e.g., no explicit rule for 'Onboarding contact') necessitate reliance on rewarded patterns and fact-based inferences.

## OL09-002

The L1 skill involves identifying required sections for onboarding based on employee facts, noting that sections 'a' (Appointment) and 'c' (Training schedule) are consistently required across all cases, while sections like 'e' (Relocation support) and 'd' (Equipment handover) show inconsistent inclusion despite varying facts (e.g., 'e' added in R03 with support_requested=true but not in R16 with support_requested=true, and 'd' added in R16 with company_equipment=false). This indicates the policy for non-'a'/'c' sections is unclear, with inclusion dependent on factors not directly tied to the provided facts, leading to uncertainty in their applicability.

## OL09-003

The L1 skill involves identifying and adding the correct section IDs based on the employee's onboarding facts. In the provided cases, adding section **d** (Equipment handover) was rewarded when `company_equipment` is true (as in R12 and R16), aligning with the policy that equipment handover is required if `company_equipment` is true. However, task success required additional sections beyond `d`, such as `a` (Appointment), `e` (Relocation support), `x` (Referral award), and `y` (Anniversary benefit), which were included in the drafts but failed to meet the full set of required IDs. The skill emphasizes selecting sections based on factual conditions (e.g., `company_equipment`, `support_requested`) and ensuring all required IDs are added exactly once before submission. Rejected calls or missing sections result in task failure, even if individual steps are rewarded.

## OL09-004

The L1 skill involves selecting the correct section IDs based on the five facts provided in the work order. When an employee requests relocation support (support_requested = true), section 'e' (Relocation support) is added. If the company issues equipment (company_equipment = true), section 'd' (Equipment handover) is required. For employees working remotely (normally_remote = true), section 'f' (Remote access) may be necessary. However, in the observed cases, even after adding 'e', task success was not achieved, indicating missing sections like 'd' or 'f' were not included. The policy requires checking each catalog entry against the facts independently, ensuring all applicable sections are added exactly once. The skill emphasizes adhering strictly to the policy, using condition_statistics to validate patterns, and avoiding assumptions based on section names alone.

## OL09-005

The L1 skill involves identifying and adding the 'Remote access' section (ID 'f') to the onboarding draft when the employee usually works remotely (`normally_remote = true`) or requires company equipment (`company_equipment = true`), even though this action does not directly contribute to task success. Observations show that adding 'f' reduces `calls_left` by 1 and appends the section to the draft, but task completion requires additional sections (e.g., 'Referral award' and 'Anniversary benefit' in cases R15 and R17). The reward for this action is 0, indicating it is not a required section for success, yet it is frequently added in scenarios involving remote work or equipment issuance. The decision to add 'f' is independent of other factors like relocation support or cohort training attendance, as per the policy's emphasis on catalog entries being evaluated individually.

## OL09-006

The L1 skill involves accurately mapping onboarding sections to the employee's specific conditions using the provided policy. Key patterns show that sections like 'Appointment' (a) are consistently added early, while 'Referral award' (x) and 'Anniversary benefit' (y) are often included but may not be required based on task success outcomes. The analysis reveals that sections should be selected based on factual conditions (e.g., 'Training schedule' (c) for cohort training, 'Equipment handover' (d) for company equipment) rather than names alone. Cases where 'Relocation support' (e) or 'Remote access' (f) were added without corresponding facts (e.g., no relocation request in R11) led to failed submissions, highlighting the need to strictly adhere to policy dependencies. The skill requires checking each catalog entry against the five facts and avoiding assumptions about section necessity based on names or prior selections.

## OL09-007

The L1 skill involves selecting section IDs based on the provided facts and policy, not just matching names. Sections like 'e' (Relocation support) are added when `support_requested` is true, while 'y' (Anniversary benefit) has no factual basis in the provided attributes. The policy requires evaluating each catalog entry against the five facts, ensuring sections depend on one or two facts without assumptions. Adding 'y' was unnecessary in all cases due to no direct fact linkage, and rewards for it were incorrectly granted. The correct approach avoids unneeded sections like 'y' and strictly adheres to fact-based logic.

## OL09-008

The L1 skill involves identifying and applying the required section IDs based on the employee's attributes. From the data, adding section 'a' (Appointment) is consistently rewarded first, indicating it's a mandatory initial step. Other sections depend on specific conditions: 'e' (Relocation support) is added when relocation support is requested or cross-city moves occur, 'd' (Equipment handover) when company equipment is issued, 'c' (Training schedule) for cohort training, and 'y' (Anniversary benefit) appears in successful submissions but may not be strictly required. The agent must analyze the employee's facts (cross_city_move, support_requested, company_equipment, cohort_training, normally_remote) to determine the correct sections, ensuring each required ID is added exactly once without duplicates.

## OL09-009

The L1 skill involves selecting the correct section IDs for onboarding based on the employee's attributes. From the cases, adding 'b' (Onboarding contact) is consistently rewarded early, suggesting it's a foundational step. Successful submissions in cases like R07 (cross_city_move: true, support_requested: true) included 'a' (Appointment) and 'y' (Anniversary benefit), while R14 (staying in city, support_requested: true) required 'c' (Training schedule), 'f' (Remote access), and 'x' (Referral award). Patterns indicate that sections depend on combinations of facts like cohort_training, company_equipment, and support_requested, though direct mappings are not always explicit. The task requires adding sections incrementally, with 'submit' only after all required IDs are included, as evidenced by the successful case outcomes where the draft matched the exact required set.

## OL09-010

The L1 skill involves selecting the correct section IDs for onboarding based on the employee's conditions. The required sections are determined by the initial request's facts, such as cross_city_move, support_requested, normally_remote, company_equipment, and cohort_training. Observations show that 'Appointment' (a) is consistently added first, followed by 'Training schedule' (c) even when cohort training is not attended. 'Onboarding contact' (b) is added in some cases, possibly when relocation support is requested. 'Equipment handover' (d) may be required if company_equipment is true, but examples do not confirm this. 'Relocation support' (e) is not added when support_requested is false, despite cross_city_move being true. 'Remote access' (f) and 'Referral award' (x), 'Anniversary benefit' (y) are added in some submissions but may not be required universally. The task success depends on including the exact required sections without duplicates, as seen in R10 and R14, while R17's inclusion of x and y led to failure.

## OL09-011

The L1 skill involves identifying required sections based on the employee's facts. Adding section 'd' (Equipment handover) is rewarded when company_equipment is false, as seen in all cases. Section 'a' (Appointment) is consistently added first. Section 'x' (Referral award) is included when support_requested is true (R05, R20), but not when false (R01). Section 'y' (Anniversary benefit) is not required, as its inclusion in R01 led to task failure. Success depends on selecting only necessary sections: 'd' for no equipment, 'x' for relocation support requests, and 'a' universally. Extra sections like 'y' or 'b' (Onboarding contact) are unnecessary and may cause errors.

## OL09-012

The agent must select sections based on factual conditions rather than section names. In cases where company_equipment is true and normally_remote is true, adding 'e' (Relocation support) is rewarded even if support_requested is false. However, submissions may fail if extraneous sections like 'x' (Referral award) or 'y' (Anniversary benefit) are included without corresponding factual triggers. The policy requires strict adherence to conditional dependencies, and success depends on selecting only the sections explicitly mandated by the task's factual context (e.g., 'e' when equipment is issued and remote work is standard, but not when cohort_training is false or other unrelated sections are added). Observations show that 'e' is valid in both scenarios with true company_equipment and normally_remote, but task success hinges on avoiding unneeded sections and aligning with the fixed policy's conditional logic.

## OL09-013

The L1 skill involves identifying required sections based on the employee's attributes. In the provided cases, 'Remote access' (f) is consistently added when relocation support is requested (support_requested = true). 'Appointment' (a) and 'Onboarding contact' (b) are always included. 'Training schedule' (c) appears in one successful case where company equipment is issued, suggesting a potential link to company_equipment. 'Referral award' (x) is added in some instances but only correlates with task success when combined with other sections, indicating it may depend on multiple factors like company_equipment and cohort_training. The pattern shows that 'f' is reliably required for support_requested = true, while other sections require further analysis of their conditional dependencies.

## OL09-014

The L1 skill involves identifying that the 'Referral award' section (x) is added when the employee is moving from another city (cross_city_move is true) or has requested relocation support (support_requested is true), regardless of other factors. This pattern is observed across multiple cases where adding 'x' contributed to task success when these conditions were met, even though other sections like 'Anniversary benefit' (y) were also included in successful drafts.

## OL09-015

The L1 skill involves identifying and adding the 'Appointment' (a) and 'Anniversary benefit' (y) sections to the draft for all onboarding work orders, as these were consistently included in successful submissions. Other sections like 'Relocation support' (e), 'Equipment handover' (d), or 'Referral award' (x) are conditionally added based on specific employee facts (e.g., relocation support requests, equipment issuance, or cross-city moves), but 'a' and 'y' are required regardless of these factors. The skill requires recognizing these core sections as mandatory while evaluating additional conditions for other sections.
