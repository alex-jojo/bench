# L1 Skill Library

## OL02-001

The L1 skill for this bucket involves selecting onboarding sections based on employee attributes. 'Appointment' (a) is always added first. 'Training schedule' (c) is required when cohort_training is true. 'Equipment handover' (d) applies if company_equipment is true. 'Relocation support' (e) is required only if support_requested is true, regardless of cross_city_move. 'Remote access' (f) is added when normally_remote is true. 'Onboarding contact' (b) is added initially but may not be required if other sections are sufficient. The selection depends on fact combinations, with 'a' as a mandatory starting point and other sections conditionally applied based on the employee's specific circumstances.

## OL02-002

The required sections for onboarding depend on specific employee attributes. Section 'a' (Appointment) is always included. Section 'b' (Onboarding contact) is added when cross_city_move is true. Section 'd' (Equipment handover) is required if company_equipment is true. Section 'f' (Remote access) is necessary when normally_remote is true. Section 'e' (Relocation support) is required if support_requested is true. Section 'c' (Training schedule) is not strictly tied to cohort_training due to conflicting examples, and its inclusion remains uncertain. Other sections like 'x' and 'y' are added based on additional context not explicitly tied to the five facts, but their inclusion varies across cases. The policy prioritizes factual dependencies over fixed rules, ensuring sections align with the employee's specific onboarding needs.

## OL02-003

The required sections are determined by the facts: 'a' (Appointment) and 'b' (Onboarding contact) are always added. 'c' (Training schedule) is required when cohort_training is true. 'd' (Equipment handover) is required when company_equipment is true. 'e' (Relocation support) is required when cross_city_move is true or support_requested is true. 'f' (Remote access) is required when normally_remote is true. The examples show that 'd' is added only when company_equipment is true, while 'e' depends on cross_city_move or support_requested. The counterexamples contradict the policy, but the correct rule follows the stated conditions. Task success requires all applicable sections based on the facts, with no unobserved interactions.

## OL02-004

The L1 skill requires adding 'Relocation support' (e) when support_requested is true, regardless of cross_city_move. However, in observed cases, adding 'e' did not guarantee task success, indicating additional sections like 'Appointment' (a), 'Onboarding contact' (b), 'Equipment handover' (d), and 'Remote access' (f) may also be needed based on other conditions (e.g., company_equipment = true or normally_remote = true). The skill highlights that 'e' is frequently added when relocation support is requested, but task success depends on correctly identifying all necessary sections, which remains inconsistent in the observed outcomes.

## OL02-005

The 'Remote access' (f) section is always required, regardless of the normally_remote fact. 'Appointment' (a) and 'Onboarding contact' (b) are always required. 'Relocation support' (e) depends on support_requested, 'Equipment handover' (d) on company_equipment, and 'Training schedule' (c) on cohort_training. The cross_feedback examples confirm 'f' is required unconditionally, while 'e', 'd', and 'c' depend on their respective facts. The initial skill's rule for 'f' aligns with observed rewards, and 'a' and 'b' are consistently included.

## OL02-006

The L1 skill involves adding the 'Referral award' (section x) in scenarios where the employee has requested relocation support (support_requested: true) or company equipment (company_equipment: true), even when these conditions are not explicitly tied to the section's policy requirements. In both cases, the action of adding section x was attempted, but the task failed due to incomplete or incorrect section selection. The draft included additional sections like 'Appointment' (a), 'Onboarding contact' (b), 'Equipment handover' (d), 'Remote access' (f), and 'Anniversary benefit' (y), which varied based on the employee's specific attributes (e.g., remote work status, equipment issuance). The reward remained 0, indicating the required sections were not fully met, and the task_success flag was false, highlighting the need to align section choices strictly with policy-defined dependencies rather than inferred patterns.

## OL02-007

The required sections depend on specific conditions. 'a' (Appointment) and 'b' (Onboarding contact) are always required. 'f' (Remote access) is needed if normally_remote is true. 'e' (Relocation support) applies only if support_requested is true or cross_city_move is true. 'd' (Equipment handover) is required if company_equipment is true. 'y' (Anniversary benefit) is never required. In the given case, cross_city_move is true, but support_requested is false, so 'e' is not needed. Company_equipment is false, so 'd' is not required. Normally_remote is true, so 'f' is required. Thus, the required sections are 'a', 'b', and 'f'.

## OL02-008

The required sections for the onboarding work order are determined by the employee's specific circumstances. Section 'a' (Appointment) is always required. Section 'c' (Training schedule) is required if the employee will attend cohort training. Section 'd' (Equipment handover) is required if the company will issue equipment. Section 'e' (Relocation support) is required if the employee has requested relocation support. Section 'f' (Remote access) is required if the employee usually works remotely. Sections 'x' and 'y' are not required based on the provided facts.

## OL02-009

The required sections are determined by the following conditions: 'Onboarding contact' (ID 'b') is always the first required step, as it is consistently rewarded in most cases. 'Relocation support' (e) is added when the employee has requested relocation support (support_requested = true). 'Equipment handover' (d) is added when the company issues equipment (company_equipment = true). 'Remote access' (f) is added when the employee usually works remotely (normally_remote = true). However, the counterexample indicates uncertainty about 'b'’s consistency, but the initial rule remains valid unless further evidence contradicts it. The draft must include 'b' first, followed by conditionally required sections based on the five facts.

## OL02-010

The required sections for onboarding work orders depend on specific employee attributes. The 'Training schedule' (c) is consistently added when the employee will not attend cohort training (cohort_training: false), as evidenced by cases R05, R07, and R13. The 'Appointment' (a) is always required. 'Relocation support' (e) is necessary when the employee has requested relocation support (support_requested: true), as seen in R05 and R13. 'Equipment handover' (d) is mandatory when the company issues equipment (company_equipment: true), though this was not consistently applied in submissions. The 'Remote access' (f) and 'Anniversary benefit' (y) were added in successful cases but are not strictly required by policy. The correct selection includes 'a' and 'c' as foundational sections, with 'e' and 'd' conditionally required based on the facts.

## OL02-011

The required sections for the onboarding work order include 'd' (Equipment handover) when company_equipment is false. Sections 'x' (Referral award) and 'y' (Anniversary benefit) are consistently added across all cases, indicating they are standard requirements. 'e' (Relocation support) is not required despite support_requested being true, and 'f' (Remote access) is conditionally added but not uniformly mandated. The policy mandates 'd' when equipment is not issued, and 'x'/'y' are always included, while other sections depend on unobserved conditions.

## OL02-012

The L1 skill for this bucket involves selecting the 'Appointment' (a) and 'Relocation support' (e) sections in all cases, as both were consistently added. 'Remote access' (f) and 'Referral award' (x) were also included in both scenarios. 'Onboarding contact' (b) was added in one case but not the other, while 'Anniversary benefit' (y) appeared in the second case. The successful submission in the first case may depend on additional sections like 'Training schedule' (c), though it was not explicitly added. The policy appears to require 'a' and 'e' universally, with other sections varying based on specific conditions not fully aligned with the provided facts.

## OL02-013

The L1 skill for this bucket involves adding the 'Remote access' section (ID 'f') when the employee is moving from another city (cross_city_move is true) and has not requested relocation support (support_requested is false). This pattern is consistently observed across multiple cases where the addition of 'f' was rewarded and led to successful task completion. Additionally, 'f' is added in scenarios where the employee is moving and company equipment is issued, even if relocation support is not requested. However, the presence of 'f' alone does not guarantee success, as other factors like cohort training attendance and remote work status also influence the outcome. The skill emphasizes the conditional dependency of 'f' on cross_city_move and the absence of support_requested, while acknowledging the complexity of interrelated factors in determining the required sections.

## OL02-014

The required section for the onboarding work order is 'x' (Referral award) when the employee is moving from another city and has not requested relocation support, or when they are staying in the same city and have requested relocation support. This pattern is observed in most cases where 'x' was added and task success was achieved, but exceptions exist where these conditions do not trigger the necessity of 'x'. The counterexamples suggest uncertainty in cases where the employee stays in the same city and either requests or does not request support, indicating that additional factors may influence the requirement for 'x'.

## OL02-015

The required section for onboarding work orders is 'y' (Anniversary benefit) when the employee has requested relocation support (support_requested is true). This was consistently added in cases where support_requested was true, leading to successful task completion. However, in cases where support_requested was false, 'y' was occasionally added but resulted in task failure, indicating it is not required in those scenarios. The decision to include 'y' depends directly on the presence of a relocation support request, aligning with the observed patterns in the case outcomes.
