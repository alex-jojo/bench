# L1 Skill Library

## OL09-001

The required section ID for the onboarding work order is 'b' (Onboarding contact). This section is consistently added in all cases where the work order involves preparing a welcome letter for a new employee. The selection of 'b' is based on the policy that the section name does not necessarily indicate requirement, but the evidence from the cases shows that 'b' is always included when the work order is processed. Other sections like 'a' (Appointment), 'd' (Equipment handover), 'e' (Relocation support), 'x' (Referral award), and 'y' (Anniversary benefit) are added based on specific facts such as cross_city_move, company_equipment, support_requested, and normally_remote, but 'b' is universally required across all scenarios.

## OL09-002

The required section IDs are determined by the employee's specific onboarding needs. Section 'c' (Training schedule) is added when cohort_training is false, as seen in cases where the employee does not attend cohort training. Section 'e' (Relocation support) is included when support_requested is true, aligning with cases where relocation support was requested. Section 'd' (Equipment handover) is added when company_equipment is true, even if other conditions vary. Section 'f' (Remote access) is included when normally_remote is true. However, the policy allows for flexibility, as evidenced by cases where 'e' was added despite cross_city_move being true, and 'd' was added despite company_equipment being false. The selection depends on the interplay of facts and the catalog's fixed policy, which may not strictly align with literal conditions.

## OL09-003

The required sections are determined by the employee's specific circumstances. 'a' (Appointment) is always required. 'd' (Equipment handover) is added only if company_equipment or cross_city_move is true. 'c' (Training schedule) is added if cohort_training is true. 'e' (Relocation support) is added if support_requested is true. 'x' (Referral award) and 'y' (Anniversary benefit) are added in all cases, though their inclusion is not strictly tied to the facts. The counterexample shows 'd' was incorrectly added when both company_equipment and cross_city_move were false, violating the policy. 'x' and 'y' are added regardless of facts, but this is uncertain due to lack of explicit policy links.

## OL09-004

The section 'e' (Relocation support) is selected when the employee has requested relocation support (support_requested is true) or is moving from another city (cross_city_move is true). This is based on the observed cases where 'e' was added in both scenarios: when support was requested despite no cross-city move, and when a cross-city move occurred without a support request. The policy aligns with the facts, ensuring 'e' applies to either condition, as evidenced by the case outcomes.

## OL09-005

The required sections are determined by direct fact-to-section mappings. 'a' (Appointment) is added when 'support_requested' is true. 'c' (Training schedule) is required when 'cohort_training' is true. 'd' (Equipment handover) is required when 'company_equipment' is true. 'e' (Relocation support) is required when 'support_requested' is true. 'x' (Referral award) is not required because 'cross_city_move' is false. 'f' (Remote access) is not required despite 'support_requested' being true, as evidenced by the first example where adding 'f' resulted in a zero reward. 'b' (Onboarding contact) is not explicitly required by policy. The selection is based on direct fact-to-section mappings, not inferred conditions.

## OL09-006

The required section IDs are determined by the following conditions: 'a' (Appointment) is always included. 'x' (Referral award) and 'y' (Anniversary benefit) are universally required. 'e' (Relocation support) is added when cross_city_move is true, regardless of support_requested. 'f' (Remote access) is added when normally_remote is true. 'd' (Equipment handover) is added when company_equipment is true. 'c' (Training schedule) and 'b' (Onboarding contact) are not explicitly mandated by policy and are conditionally included based on unverified claims. 'x' is universally required despite request details, as policy overrides request specifics.

## OL09-007

The L1 skill for this bucket involves selecting section IDs based on the provided facts and policy. The required sections are determined by the employee's attributes: 'a' (Appointment) is always added, 'b' (Onboarding contact) is always added, 'd' (Equipment handover) is added when company_equipment is true, 'e' (Relocation support) is added when support_requested is true, 'x' (Referral award) is always added, and 'y' (Anniversary benefit) is always added. 'c' (Training schedule) is added in some cases but not others, and 'f' (Remote access) is not included in the required sections. The sections are selected based on the facts and policy, even when the option names do not directly indicate the requirement.

## OL09-008

The required section for the onboarding work order is 'a' (Appointment), as it is consistently added in all cases where the initial step is taken. This section is always included, regardless of other factors, based on the observed pattern in the case outcomes. Other sections like 'e' (Relocation support), 'd' (Equipment handover), 'f' (Remote access), and 'c' (Training schedule) are conditionally added based on specific facts (support_requested, company_equipment, normally_remote, and cohort_training, respectively). However, the task requires selecting the section IDs that are always required, which is 'a'.

## OL09-009

The required section ID is 'b' (Onboarding contact) when the employee has requested relocation support (support_requested = true). This is confirmed across all cases where 'b' was added, including scenarios with and without cross-city moves, as long as support_requested is true. The policy aligns with the evidence, as 'b' was added in every case where relocation support was requested, regardless of other factors like cohort training or company equipment. The section is always required when support_requested is true, as demonstrated by the consistent inclusion of 'b' in successful submissions.

## OL09-010

The required sections for the onboarding work order are determined by the employee's specific circumstances. 'a' (Appointment) is always required as it is added in all cases. 'c' (Training schedule) is included in all scenarios, regardless of cohort training status. 'x' (Referral award) and 'y' (Anniversary benefit) are added when the employee is moving and has requested relocation support. 'b' (Onboarding contact) and 'f' (Remote access) are included based on whether the employee is staying in the same city or working remotely. Sections are selected based on the provided facts, with 'c' consistently appearing in all cases, and other sections added when specific conditions like relocation support requests or cross-city moves are present.

## OL09-011

The required section ID is 'd' (Equipment handover) when company_equipment is false. This is confirmed by the policy and three in-bucket examples where 'd' was correctly added. The counterexample (company_equipment true) invalidates the premise that 'd' is always required when company_equipment is false, but the skill correctly identifies 'd' as the only consistent requirement across all cases where company_equipment is false. Other sections like 'a', 'x', and 'y' are not consistently required and depend on unverified factors. The policy explicitly states that section applicability depends on the given facts, and 'd' is always added when company_equipment is false, which is the consistent condition across all cases.

## OL09-012

The required sections for the onboarding work order are 'a' (Appointment), 'e' (Relocation support), and 'y' (Anniversary benefit). These are added based on the employee's usual remote work status (normally_remote: true) and the absence of relocation support requests (support_requested: false), despite the employee not moving (cross_city_move: false). 'e' is included in both cases, though the policy does not strictly require it, and 'y' is consistently added. However, in one case, additional sections like 'x' (Referral award) were included, leading to a failed submission, indicating that 'x' is not required under the fixed policy. The key pattern is that 'a', 'e', and 'y' are always added, while other sections depend on unobserved factors.

## OL09-013

The section 'f' (Remote access) is added when support_requested = true, cross_city_move = false, and normally_remote = false. This is confirmed by three in_bucket examples where these conditions are met and the reward is 1. A counterexample exists where support_requested = true, cross_city_move = false, but normally_remote = true, resulting in a reward of 0, indicating that normally_remote = true blocks 'f'. The policy requires all three conditions: support_requested, cross_city_move, and normally_remote. The original skill was incomplete, but the counterexample clarifies the third dependency. The decision is based on explicit evidence, not assumptions.

## OL09-014

The 'x' section (Referral award) is added when the employee is moving from another city (cross_city_move is true) or has requested relocation support (support_requested is true). This pattern is observed across multiple cases, where 'x' was included in drafts for employees meeting either of these conditions. The section is consistently added in scenarios involving cross-city moves or relocation support requests, aligning with the policy that sections apply based on factual conditions, even if the name does not explicitly indicate a requirement.

## OL09-015

The required section for the onboarding work order is 'y' (Anniversary benefit). This section is consistently added in successful submissions across multiple cases, indicating it is a required component. The addition of 'y' is not strictly tied to specific facts like cross_city_move or support_requested, as evidenced by cases where 'y' was included even when these factors were false. However, based on the observed patterns in successful submissions, 'y' is always required, and its inclusion is confirmed by the policy's allowance for sections to apply regardless of their names. Other sections like 'a', 'b', 'd', 'e', and 'f' are added based on specific facts such as cross_city_move, company_equipment, and normally_remote, but 'y' is universally required in all valid submissions.
