# L1 Skill Library

## OL07-001

The required sections are 'a' (Appointment) always. 'd' (Equipment handover) is required if company_equipment is true. 'e' (Relocation support) is required if support_requested is true. 'f' (Remote access) is required if normally_remote is true. 'c' (Training schedule) is required if cohort_training is true. 'b' (Onboarding contact) is uncertain due to conflicting rewards in cross_feedback examples, but no clear condition governs it. Thus, 'a' is mandatory, while others depend on specific facts.

## OL07-002

The L1 skill requires selecting sections based on specific employee attributes. Section 'a' (Appointment) is always included. 'e' (Relocation support) is required when support_requested is true. 'd' (Equipment handover) is needed when company_equipment is true. 'f' (Remote access) is required when normally_remote is true. 'c' (Training schedule) is only required if cohort_training is true, but was sometimes rewarded 0, indicating it's not universally needed. Final submissions must include 'a', 'd', 'e', and 'f' for this case, excluding 'c' and other extraneous sections like 'x' or 'y'.

## OL07-003

The L1 skill for this bucket involves selecting required sections based on the employee's attributes. When the company issues equipment (company_equipment: true), the 'Equipment handover' (d) section is required. Relocation support (e) is mandated when the employee requests relocation support (support_requested: true). Remote access (f) is necessary if the employee usually works remotely (normally_remote: true). Both cases included 'd' and 'e' due to company_equipment and support_requested being true. 'f' was added in R03 (normally_remote: true) but not in R20 (normally_remote: false). The submission included additional sections, but task_success remained false, indicating potential missing or incorrect sections. The required IDs are 'd', 'e', and 'f' for R03, while 'd' and 'e' suffice for R20.

## OL07-004

When an employee has requested relocation support (support_requested = true), the 'Relocation support' section (e) is required. Additionally, if the employee will attend cohort training (cohort_training = true), the 'Training schedule' section (c) must be added. However, adding 'e' alone does not guarantee task success, indicating potential dependencies on other factors not fully captured by the given facts.

## OL07-005

The L1 skill requires adding section 'a' (Appointment) always. 'c' (Training schedule) is added when cohort_training is true. 'e' (Relocation support) is required if support_requested is true. 'd' (Equipment handover) is inconsistently added despite company_equipment being false, suggesting policy ambiguity. 'f' (Remote access) was erroneously added in multiple counterexamples where normally_remote was false, indicating the rule is not reliably tied to that fact. 'b' (Onboarding contact) and 'x'/'y' (Referral award, Anniversary benefit) were mistakenly included in failed cases, so they should not be required. The policy prioritizes fact-based selection, avoiding assumptions about remote work or equipment issuance when evidence contradicts prior patterns.

## OL07-006

The L1 skill involves selecting onboarding sections based on explicit conditions. 'Relocation support' (e) is required when support_requested=true. 'Remote access' (f) is needed for normally_remote=true. 'Training schedule' (c) is required if cohort_training=true. 'Equipment handover' (d) is added only if company_equipment=true. 'Appointment' (a) and 'Onboarding contact' (b) are always included as standard sections. 'Referral award' (x) and 'Anniversary benefit' (y) show inconsistent behavior and are not tied to any explicit conditions. The policy prioritizes clear dependencies (e, f, c, d) over ambiguous cases (x, y), ensuring sections are added only when their conditions are explicitly met.

## OL07-007

In the onboarding task, the required sections depend on the employee's relocation status and training attendance. When support_requested is true, 'e' (Relocation support) is consistently included. 'a' (Appointment) and 'd' (Equipment handover) are added in both scenarios, though 'd' is only necessary if company_equipment is false. 'f' (Remote access) is required when normally_remote is true. 'b' (Onboarding contact) is always included. 'y' (Anniversary benefit) was added in some cases but did not contribute to task success, indicating it is not required under these conditions. The policy requires 'e' when relocation support is requested, while 'y' appears to be an unneeded section in this context.

## OL07-008

The L1 skill for this bucket involves selecting the required onboarding sections based on employee attributes. The 'Appointment' (a) is always added as a base requirement. 'Equipment handover' (d) is included when the company issues equipment. 'Relocation support' (e) is added if the employee requested support. 'Remote access' (f) is required for normally remote employees. 'Training schedule' (c) is included when cohort training is attended. These selections align with the policy's conditional dependencies, ensuring all necessary sections are added based on the employee's specific circumstances.

## OL07-009

The 'Onboarding contact' section (ID 'b') is required only when the employee is moving from another city (cross_city_move is true). This is evidenced by its consistent reward in cases where cross_city_move was true and absence of reward when cross_city_move was false. Other sections like 'Training schedule' (c) depend on cohort_training, 'Equipment handover' (d) on company_equipment, and 'Remote access' (f) on normally_remote. The initial claim that 'b' was universally mandated was incorrect, as counterexamples showed it was not rewarded when cross_city_move was false.

## OL07-010

The L1 skill mandates adding 'Appointment' (ID 'a') as the first step. 'Training schedule' (ID 'c') is required only when cross_city_move = true and cohort_training = false. 'Relocation support' (ID 'e') is added if support_requested = true. 'Equipment handover' (ID 'd') is included when company_equipment = true. Sections 'b' and 'f' are optional and not consistently required. The pattern shows 'a' is always needed, while 'c', 'd', and 'e' depend on specific conditions. The skill emphasizes strict adherence to these conditional dependencies to ensure task success.

## OL07-011

The required sections for onboarding work orders are determined by the employee's specific circumstances. 'a' (Appointment) and 'b' (Onboarding contact) are always required. 'd' (Equipment handover) is added when the company issues equipment (company_equipment = true). 'e' (Relocation support) is required if the employee requested relocation support (support_requested = true). 'f' (Remote access) is added if the employee usually works remotely (normally_remote = true). 'c' (Training schedule) is required when the employee attends cohort training (cohort_training = true). Sections 'x' and 'y' are not consistently required based on observed data. The counterexample indicates an exception where 'd' was incorrectly added when company_equipment = true and support_requested = true, but this remains an outlier and does not invalidate the core policy.

## OL07-012

The required sections for the onboarding work order are 'a' (Appointment) which is always included. 'd' (Equipment handover) is required when company_equipment is true. 'c' (Training schedule) is required when cohort_training is true. 'e' (Relocation support) is required when support_requested is true and cross_city_move is false. These selections align with observed patterns where 'e' was rewarded when support_requested was true and cross_city_move was false, but not when cross_city_move was true, indicating an implicit dependency on the employee's relocation status beyond just support requests.

## OL07-013

The L1 skill for this bucket is to add the 'Remote access' section (ID 'f') when the employee is normally remote (normally_remote is true) and company equipment is issued (company_equipment is true). This pattern is observed in cases where these two conditions are met, as evidenced by multiple instances where 'f' was added and rewarded. However, exceptions exist where 'f' was added despite conflicting conditions, indicating potential policy variability or additional factors not explicitly defined in the provided facts.

## OL07-014

The L1 skill for this bucket involves selecting the 'Referral award' (section x) as a required section for all onboarding work orders, regardless of specific employee attributes. This is evidenced by the consistent addition of section x in all cases (R01-R20) with a reward of 1, indicating its necessity. While other sections like 'Anniversary benefit' (y) were occasionally included in successful submissions, the primary required section is x. The decision to add x is not directly tied to the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote), suggesting a fixed policy where x is always required. This pattern holds despite varying employee scenarios, reinforcing that x is a mandatory section for all onboarding work orders.

## OL07-015

The 'Anniversary benefit' (section y) is required when the employee usually works remotely (normally_remote is true). This is evidenced by its consistent inclusion in successful task completions across various scenarios, including cases where the employee is moving from another city (cross_city_move true) or staying in the same city (cross_city_move false), provided they work remotely. The addition of section y correlates with the normally_remote fact, indicating that remote work status is a key determinant for requiring this section, regardless of other factors like relocation support or equipment issuance.
