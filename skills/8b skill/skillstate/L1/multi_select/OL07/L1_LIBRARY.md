# L1 Skill Library

## OL07-001

The required sections for the onboarding work order are always 'a' (Appointment) and 'b' (Onboarding contact). Additional sections depend on specific facts: 'd' (Equipment handover) if company_equipment is true, 'e' (Relocation support) if support_requested is true, 'f' (Remote access) if normally_remote is true, and 'c' (Training schedule) if cohort_training is true. However, in the observed cases, adding 'b' was rewarded 0, indicating it may not be required, while 'a' was consistently present. The submission included extra sections (d, e, f, x, y) leading to task failure, suggesting only 'a' and 'b' are mandatory.

## OL07-002

The L1 skill involves selecting onboarding sections based on employee attributes. When an employee requests relocation support (support_requested = true), section 'e' (Relocation support) is required. If the company issues equipment (company_equipment = true), section 'd' (Equipment handover) applies. Remote work (normally_remote = true) necessitates 'f' (Remote access). Cohort training (cohort_training = true) requires 'c' (Training schedule). Section 'a' (Appointment) is always included. However, adding 'c' was rewarded 0 in some cases, indicating it's not universally required. The correct sections depend on the combination of facts, with 'e', 'd', and 'f' frequently needed for relocation and equipment scenarios. Final submissions included extraneous sections like 'x' and 'y', but task_success remained false, suggesting the policy requires precise fact-based selection without defaults.

## OL07-003

The L1 skill for this bucket involves selecting required sections based on the employee's attributes. When the company issues equipment (company_equipment: true), the 'Equipment handover' (d) section is required. Relocation support (e) is mandated when the employee requests relocation support (support_requested: true). Remote access (f) is necessary if the employee usually works remotely (normally_remote: true). Both cases included 'd' and 'e' due to company_equipment and support_requested being true. 'f' was added in R03 (normally_remote: true) but not in R20 (normally_remote: false). The submission included additional sections, but task_success remained false, indicating potential missing or incorrect sections. The required IDs are 'd', 'e', and 'f' for R03, while 'd' and 'e' suffice for R20.

## OL07-004

When an employee is moving from another city (cross_city_move = true) and has requested relocation support (support_requested = true), the 'Relocation support' section (e) is required. Additionally, if the employee will attend cohort training (cohort_training = true), the 'Training schedule' section (c) should be added. However, in observed cases, adding 'e' alone did not ensure task success, indicating potential dependencies on other factors not fully captured by the given facts.

## OL07-005

The L1 skill involves selecting sections based on specific employee attributes. 'a' (Appointment) is always added. 'b' (Onboarding contact) is included in some cases but not all. 'c' (Training schedule) is added when cohort_training is true. 'e' (Relocation support) is required if support_requested is true. 'f' (Remote access) is added when normally_remote is true. However, 'd' (Equipment handover) is inconsistently added despite company_equipment being false, indicating potential policy ambiguity. The task failed in both cases, suggesting additional required sections like 'x' (Referral award) and 'y' (Anniversary benefit) were mistakenly included, highlighting the need for strict adherence to fact-based section selection.

## OL07-006

The L1 skill involves selecting onboarding sections based on employee attributes. When an employee is moving from another city (cross_city_move=true), the 'Referral award' (x) section is added. 'Remote access' (f) is required for normally_remote=true. 'Training schedule' (c) is needed if cohort_training=true. 'Relocation support' (e) is added only if support_requested=true. 'Equipment handover' (d) is omitted when company_equipment=false. The 'Anniversary benefit' (y) appears in submissions but is not explicitly tied to any fact, suggesting it may be an error or additional policy. Both cases failed task_success, indicating the required sections may vary based on unobserved policy rules or missing facts like company_equipment status.

## OL07-007

In the onboarding task, the required sections depend on the employee's relocation status and training attendance. When support_requested is true (both cases), 'e' (Relocation support) is consistently included. 'a' (Appointment) and 'd' (Equipment handover) are added in both scenarios, though 'd' is only necessary if company_equipment is false (as in both cases). 'y' (Anniversary benefit) was added in both cases but did not contribute to task success, indicating it is not required under these conditions. The policy requires 'e' when relocation support is requested, while 'y' appears to be an unneeded section in this context.

## OL07-008

The L1 skill for this bucket involves selecting the required onboarding sections based on employee attributes. The 'Appointment' (a) is always added as a base requirement. 'Equipment handover' (d) is included when the company issues equipment. 'Relocation support' (e) is added if the employee requested support. 'Remote access' (f) is required for normally remote employees. 'Training schedule' (c) is included when cohort training is attended. These selections align with the policy's conditional dependencies, ensuring all necessary sections are added based on the employee's specific circumstances.

## OL07-009

The L1 skill for this bucket involves adding the 'Onboarding contact' section (ID 'b') as a required step for all onboarding work orders, as evidenced by its consistent addition and reward across multiple cases. This section is always required, regardless of other factors, as it was added in every instance where the action was taken and rewarded. Additional sections like 'Training schedule' (c), 'Equipment handover' (d), and 'Remote access' (f) depend on specific facts (cohort_training, company_equipment, and normally_remote, respectively), but 'b' is universally mandated. The reward for adding 'b' indicates its necessity, while other sections are conditionally required based on the employee's attributes.

## OL07-010

The L1 skill for this bucket involves adding the 'Appointment' section (ID 'a') as a mandatory first step. The 'Training schedule' (ID 'c') is required when the employee is moving from another city (cross_city_move = true) and not attending cohort training (cohort_training = false). The 'Relocation support' (ID 'e') is added when the employee has requested relocation support (support_requested = true). The 'Equipment handover' (ID 'd') is included if the company is issuing equipment (company_equipment = true). Sections 'x' and 'y' are occasionally added but are not consistently required across all cases. The pattern shows that 'a' and 'c' are universally included in successful workflows, while 'e' and 'd' depend on specific conditions. The skill emphasizes adhering to these conditional dependencies to ensure task success.

## OL07-011

The required sections for onboarding work orders are determined by the employee's specific circumstances. 'a' (Appointment) and 'b' (Onboarding contact) are always required. 'd' (Equipment handover) is added when the company issues equipment (company_equipment = true). 'e' (Relocation support) is required if the employee requested relocation support (support_requested = true). 'f' (Remote access) is added if the employee usually works remotely (normally_remote = true). 'c' (Training schedule) is required when the employee attends cohort training (cohort_training = true). Sections 'x' (Referral award) and 'y' (Anniversary benefit) are included in some cases but are not consistently required based on the observed data.

## OL07-012

The required sections for the onboarding work order are 'a' (Appointment) which is always included. 'd' (Equipment handover) is required when company_equipment is true. 'c' (Training schedule) is required when cohort_training is true. 'e' (Relocation support) is required when support_requested is true. These selections align with the observed patterns across all cases, where each section was added in response to specific factual conditions, ensuring compliance with the policy's dependencies on the employee's circumstances.

## OL07-013

The L1 skill for this bucket is to add the 'Remote access' section (ID 'f') when the employee is normally remote (normally_remote is true) and company equipment is issued (company_equipment is true). This pattern is observed in cases where these two conditions are met, as evidenced by multiple instances where 'f' was added and rewarded. However, exceptions exist where 'f' was added despite conflicting conditions, indicating potential policy variability or additional factors not explicitly defined in the provided facts.

## OL07-014

The L1 skill for this bucket involves selecting the 'Referral award' (section x) as a required section for all onboarding work orders, regardless of specific employee attributes. This is evidenced by the consistent addition of section x in all cases (R01-R20) with a reward of 1, indicating its necessity. While other sections like 'Anniversary benefit' (y) were occasionally included in successful submissions, the primary required section is x. The decision to add x is not directly tied to the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote), suggesting a fixed policy where x is always required. This pattern holds despite varying employee scenarios, reinforcing that x is a mandatory section for all onboarding work orders.

## OL07-015

The 'Anniversary benefit' (section y) is required when the employee usually works remotely (normally_remote is true). This is evidenced by its consistent inclusion in successful task completions across various scenarios, including cases where the employee is moving from another city (cross_city_move true) or staying in the same city (cross_city_move false), provided they work remotely. The addition of section y correlates with the normally_remote fact, indicating that remote work status is a key determinant for requiring this section, regardless of other factors like relocation support or equipment issuance.
