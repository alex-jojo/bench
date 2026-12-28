# L1 Skill Library

## OL09-001

The required section ID for the onboarding work order is 'b' (Onboarding contact). This section is consistently added in all cases where the work order involves preparing a welcome letter for a new employee. The selection of 'b' is based on the policy that the section name does not necessarily indicate requirement, but the evidence from the cases shows that 'b' is always included when the work order is processed. Other sections like 'a' (Appointment), 'd' (Equipment handover), 'e' (Relocation support), 'x' (Referral award), and 'y' (Anniversary benefit) are added based on specific facts such as cross_city_move, company_equipment, support_requested, and normally_remote, but 'b' is universally required across all scenarios.

## OL09-002

The required section IDs are determined by the employee's specific onboarding needs. Section 'c' (Training schedule) is added when cohort_training is false, as seen in cases where the employee does not attend cohort training. Section 'e' (Relocation support) is included when support_requested is true, aligning with cases where relocation support was requested. Section 'd' (Equipment handover) is added when company_equipment is true, even if other conditions vary. Section 'f' (Remote access) is included when normally_remote is true. However, the policy allows for flexibility, as evidenced by cases where 'e' was added despite cross_city_move being true, and 'd' was added despite company_equipment being false. The selection depends on the interplay of facts and the catalog's fixed policy, which may not strictly align with literal conditions.

## OL09-003

The required section IDs for the onboarding work order are determined by the employee's specific circumstances. Based on the facts provided, the following sections are added: 'a' (Appointment) is always required as it is included in both cases. 'd' (Equipment handover) is added when the company issues equipment (company_equipment is true) or when the employee is moving from another city (cross_city_move is true). 'c' (Training schedule) is added when the employee attends cohort training (cohort_training is true). 'e' (Relocation support) is added when the employee has requested relocation support (support_requested is true). 'x' (Referral award) and 'y' (Anniversary benefit) are added in both cases, though their inclusion is not strictly tied to the facts. The final selection includes 'a', 'd', 'c', 'e', 'x', and 'y' based on the observed cases and policy guidelines.

## OL09-004

The section 'e' (Relocation support) is selected when the employee has requested relocation support (support_requested is true) or is moving from another city (cross_city_move is true). This is based on the observed cases where 'e' was added in both scenarios: when support was requested despite no cross-city move, and when a cross-city move occurred without a support request. The policy aligns with the facts, ensuring 'e' applies to either condition, as evidenced by the case outcomes.

## OL09-005

The required section IDs are determined by the facts in the work order. 'f' (Remote access) is added when 'support_requested' is true, as seen in both cases. 'c' (Training schedule) is required when 'cohort_training' is true, and 'd' (Equipment handover) is required when 'company_equipment' is true. 'x' (Referral award) is added when 'cross_city_move' is true. 'e' (Relocation support) is required when 'support_requested' is true, and 'a' (Appointment) is added in cases where 'support_requested' is true. The selection is based on the facts provided, not on the names of the sections, and each section is applied independently based on the given conditions.

## OL09-006

The required section IDs for the onboarding work order are determined by the following conditions: 'a' (Appointment) is always included as a mandatory step. 'x' (Referral award) and 'y' (Anniversary benefit) are consistently added in both cases, likely due to policy requirements. 'e' (Relocation support) is included when the employee is moving from another city (cross_city_move: true), even if they did not request relocation support. 'f' (Remote access) is added when the employee usually works remotely (normally_remote: true). These selections align with the observed patterns in the two cases, where 'e' and 'f' are conditionally added based on the employee's specific circumstances, while 'a', 'x', and 'y' are universally required.

## OL09-007

The L1 skill for this bucket involves selecting section IDs based on the provided facts and policy. The required sections are determined by the employee's attributes: 'a' (Appointment) is always added, 'b' (Onboarding contact) is always added, 'd' (Equipment handover) is added when company_equipment is true, 'e' (Relocation support) is added when support_requested is true, 'x' (Referral award) is always added, and 'y' (Anniversary benefit) is always added. 'c' (Training schedule) is added in some cases but not others, and 'f' (Remote access) is not included in the required sections. The sections are selected based on the facts and policy, even when the option names do not directly indicate the requirement.

## OL09-008

The required section for the onboarding work order is 'a' (Appointment), as it is consistently added in all cases where the initial step is taken. This section is always included, regardless of other factors, based on the observed pattern in the case outcomes. Other sections like 'e' (Relocation support), 'd' (Equipment handover), 'f' (Remote access), and 'c' (Training schedule) are conditionally added based on specific facts (support_requested, company_equipment, normally_remote, and cohort_training, respectively). However, the task requires selecting the section IDs that are always required, which is 'a'.

## OL09-009

The required section ID is 'b' (Onboarding contact) when the employee has requested relocation support (support_requested = true). This is confirmed across all cases where 'b' was added, including scenarios with and without cross-city moves, as long as support_requested is true. The policy aligns with the evidence, as 'b' was added in every case where relocation support was requested, regardless of other factors like cohort training or company equipment. The section is always required when support_requested is true, as demonstrated by the consistent inclusion of 'b' in successful submissions.

## OL09-010

The required sections for the onboarding work order are determined by the employee's specific circumstances. 'a' (Appointment) is always required as it is added in all cases. 'c' (Training schedule) is included in all scenarios, regardless of cohort training status. 'x' (Referral award) and 'y' (Anniversary benefit) are added when the employee is moving and has requested relocation support. 'b' (Onboarding contact) and 'f' (Remote access) are included based on whether the employee is staying in the same city or working remotely. Sections are selected based on the provided facts, with 'c' consistently appearing in all cases, and other sections added when specific conditions like relocation support requests or cross-city moves are present.

## OL09-011

The required section ID is 'd' (Equipment handover). This is determined by the fact that company_equipment is false in all cases, indicating the company will not issue equipment, thus requiring the equipment handover section. Other sections like 'a', 'x', and 'y' are not consistently required across cases and are not mandated by the provided facts. The policy specifies that section applicability depends on the given facts, and 'd' is always added when company_equipment is false, which is the consistent condition across all cases.

## OL09-012

The required sections for the onboarding work order are 'a' (Appointment), 'e' (Relocation support), and 'y' (Anniversary benefit). These are added based on the employee's usual remote work status (normally_remote: true) and the absence of relocation support requests (support_requested: false), despite the employee not moving (cross_city_move: false). 'e' is included in both cases, though the policy does not strictly require it, and 'y' is consistently added. However, in one case, additional sections like 'x' (Referral award) were included, leading to a failed submission, indicating that 'x' is not required under the fixed policy. The key pattern is that 'a', 'e', and 'y' are always added, while other sections depend on unobserved factors.

## OL09-013

The section 'f' (Remote access) is added when the employee has requested relocation support (support_requested = true) and is staying in the same city (cross_city_move = false). This pattern holds across all observed cases where 'f' was included in the draft. Other factors like company_equipment, cohort_training, and normally_remote do not influence the addition of 'f' based on the provided evidence. The decision is driven by the combination of relocation support request and no cross-city move, as these conditions consistently correlate with the inclusion of 'f' in the work order.

## OL09-014

The 'x' section (Referral award) is added when the employee is moving from another city (cross_city_move is true) or has requested relocation support (support_requested is true). This pattern is observed across multiple cases, where 'x' was included in drafts for employees meeting either of these conditions. The section is consistently added in scenarios involving cross-city moves or relocation support requests, aligning with the policy that sections apply based on factual conditions, even if the name does not explicitly indicate a requirement.

## OL09-015

The required section for the onboarding work order is 'y' (Anniversary benefit). This section is consistently added in successful submissions across multiple cases, indicating it is a required component. The addition of 'y' is not strictly tied to specific facts like cross_city_move or support_requested, as evidenced by cases where 'y' was included even when these factors were false. However, based on the observed patterns in successful submissions, 'y' is always required, and its inclusion is confirmed by the policy's allowance for sections to apply regardless of their names. Other sections like 'a', 'b', 'd', 'e', and 'f' are added based on specific facts such as cross_city_move, company_equipment, and normally_remote, but 'y' is universally required in all valid submissions.
