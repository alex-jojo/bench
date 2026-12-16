# L1 Skill Library

## OL10-001

The L1 skill involves adding the 'Onboarding contact' section (ID 'b') when the employee is moving from another city (cross_city_move: true), regardless of relocation support requests. However, this action alone does not ensure task success, as evidenced by zero reward in both cases. The required sections likely depend on additional facts: 'Relocation support' (ID 'e') is needed when support_requested is true, and 'Remote access' (ID 'f') may apply if normally_remote is true. The draft in both cases included 'a' (Appointment) and other sections, but missing or incorrect sections like 'e' or 'f' may have caused task failure. The policy indicates that sections apply based on specific conditions, requiring careful alignment with the five facts to achieve task_success.

## OL10-002

The required sections for the onboarding work order depend on the employee's specific circumstances. If the employee is attending cohort training (cohort_training is true), the 'Training schedule' (c) section must be added. If the employee has requested relocation support (support_requested is true), the 'Relocation support' (e) section is required. If the employee usually works remotely (normally_remote is true), the 'Remote access' (f) section should be included. If the company will issue equipment (company_equipment is true), the 'Equipment handover' (d) section is necessary. Additionally, the 'Appointment' (a) section is always required as part of the onboarding process. The 'Onboarding contact' (b) section is only needed if the employee is not moving from another city (cross_city_move is false) and has not requested relocation support (support_requested is false).

## OL10-003

The required sections for onboarding work orders are determined by the following conditions: 'a' (Appointment) is always required. 'b' (Onboarding contact) is required if the employee is moving from another city (cross_city_move: true) and has requested relocation support (support_requested: true). 'c' (Training schedule) is required if the employee attends cohort training (cohort_training: true). 'd' (Equipment handover) is required if the company issues equipment (company_equipment: true). 'e' (Relocation support) is required if the employee has requested relocation support (support_requested: true). 'f' (Remote access) is required if the employee usually works remotely (normally_remote: true). Sections 'x' (Referral award) and 'y' (Anniversary benefit) are not required based on the provided facts.

## OL10-004

The L1 skill involves selecting required section IDs based on the employee's onboarding attributes. When an employee requests relocation support (support_requested = true) or is moving from another city (cross_city_move = true), the 'e' (Relocation support) section is required. The 'a' (Appointment) section is always required. 'c' (Training schedule) is needed if cohort_training = true. 'd' (Equipment handover) applies when company_equipment = true. 'f' (Remote access) is required if normally_remote = true. In the observed cases, adding 'e' was rewarded in both scenarios, but submissions failed due to incorrect inclusion of 'x' and 'y', indicating that only 'a', 'c', 'd', 'f', and 'e' (when applicable) are required.

## OL10-005

The L1 skill requires selecting sections based on specific facts: 'e' (Relocation support) is mandatory when support_requested is true, 'f' (Remote access) is required if normally_remote is true, 'c' (Training schedule) when cohort_training is true, and 'd' (Equipment handover) if company_equipment is true. In the observed cases, 'f' was incorrectly added in R18 (where normally_remote was false), and 'e' was omitted in R18 despite support_requested being true. The skill emphasizes that sections depend solely on their defined conditions, not on other factors, ensuring alignment with policy.

## OL10-006

Add section 'a' (Appointment) for all onboarding work orders. Add 'c' (Training schedule) when cohort_training is true. Add 'e' (Relocation support) when support_requested is true. Add 'f' (Remote access) when normally_remote is true. Add 'b' (Onboarding contact) when cross_city_move is true. Avoid adding 'x' (Referral award) as it is not required based on the provided facts.

## OL10-007

The 'y' section (Anniversary benefit) is added when the employee is staying in the same city (cross_city_move is false) and the company is issuing equipment (company_equipment is true), regardless of other factors such as relocation support request or remote work status. This pattern is observed in both cases where 'y' was added, despite differing values for 'support_requested' and 'normally_remote'.

## OL10-008

The L1 skill involves selecting the 'Appointment' section (a) as a mandatory component for all onboarding work orders. Additional sections are determined by specific conditions: if the employee is moving from another city (cross_city_move = true), the 'Relocation support' (e) section is added if relocation support was requested (support_requested = true). The 'Equipment handover' (d) section is included when company equipment is issued (company_equipment = true). The 'Remote access' (f) section is required if the employee works remotely (normally_remote = true). The 'Training schedule' (c) is added if cohort training is attended (cohort_training = true). Sections 'Referral award' (x) and 'Anniversary benefit' (y) are included in varying cases, possibly as standard additions or based on other unobserved criteria. The skill requires evaluating these conditions to determine the exact set of required sections.

## OL10-009

The required section for all onboarding work orders is 'b' (Onboarding contact), as it was consistently added and rewarded across all cases. Other sections depend on specific conditions: 'e' (Relocation support) is required when support_requested is true, 'd' (Equipment handover) when company_equipment is true, 'c' (Training schedule) when cohort_training is true, and 'f' (Remote access) when normally_remote is true. However, 'b' is always mandatory, as evidenced by its universal inclusion in all successful submissions.

## OL10-010

The required sections for the onboarding work order are 'a' (Appointment) and 'c' (Training schedule). These are consistently added in successful cases where the employee stays in the same city, does not attend cohort training, and requires a welcome letter. Section 'a' is always included, while 'c' is added when cohort training is not required. Additional sections like 'd', 'e', 'f', or 'y' are not consistently required and may lead to task failure if included unnecessarily.

## OL10-011

The required section for onboarding is 'd' (Equipment handover) when the employee is moving from another city (cross_city_move: true) or has requested relocation support (support_requested: true). In the observed cases, adding 'd' was rewarded in all instances where these conditions applied, regardless of company_equipment status. However, task_success varied in submissions, indicating additional dependencies (e.g., 'x' for Referral award) may be context-specific, though not universally required. The policy emphasizes that section applicability depends on factual combinations, not direct attribute matches, and 'd' was consistently added as a correct choice when cross_city_move or support_requested were true.

## OL10-012

In the onboarding task, adding the 'Relocation support' section (ID 'e') was attempted in both cases, but success was only achieved in R09. In R06, where the employee did not attend cohort training (cohort_training: false) and had no relocation support request (support_requested: false), adding 'e' did not lead to task success. In R09, despite similar conditions (support_requested: false), adding 'e' resulted in a successful task when cohort_training was true. This suggests that 'e' may be required in scenarios where cohort_training is true, even if relocation support is not explicitly requested. The varying factor between cases was cohort_training, while other conditions like cross_city_move and support_requested remained consistent (both false).

## OL10-013

The L1 skill involves adding the 'Remote access' (f) section when the employee has requested relocation support (support_requested: true), as evidenced by all three cases (R03, R19, R20) rewarding this addition. 'Appointment' (a) and 'Onboarding contact' (b) are consistently included in drafts across all cases. 'Training schedule' (c) is added only when cohort_training is true (R03 and R20), while 'Referral award' (x) and 'Anniversary benefit' (y) are added in some submissions but not required for task success. The policy dictates that sections depend on specific facts: 'f' applies when support_requested is true, 'c' when cohort_training is true, and 'a'/'b' are always required. Other sections like 'x'/'y' are not consistently mandated by the facts and may be optional or context-dependent.

## OL10-014

The required sections for the onboarding work order are determined by the employee's circumstances. 'a' (Appointment) is always required. 'x' (Referral award) is added when the employee is moving from another city (cross_city_move is true) or has requested relocation support (support_requested is true). 'y' (Anniversary benefit) is required if the employee is moving from another city. 'd' (Equipment handover) is needed when the company will issue equipment (company_equipment is true). 'e' (Relocation support) is required only if the employee has requested relocation support and the company does not issue equipment. These selections align with observed patterns across all cases, ensuring compliance with the policy's conditional dependencies.

## OL10-015

The 'Anniversary benefit' section (y) is required when the employee is moving from another city (cross_city_move is true) or has requested relocation support (support_requested is true). This pattern is observed across multiple cases where these conditions are met, and the section is consistently added to the draft. However, there are instances where 'y' is added even when neither condition is explicitly met, suggesting additional factors may influence its inclusion. The policy indicates that sections can depend on one or two facts, and 'y' appears to be tied to cross_city_move and support_requested, though further clarification on edge cases is needed.
