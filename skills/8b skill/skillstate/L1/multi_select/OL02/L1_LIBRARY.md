# L1 Skill Library

## OL02-001

The L1 skill for this bucket involves selecting onboarding sections based on employee attributes. The 'Appointment' (a) is always added first. 'Onboarding contact' (b) is added initially but may not be required if other sections are sufficient. 'Training schedule' (c) is needed when cohort_training is true. 'Equipment handover' (d) applies if company_equipment is true. 'Relocation support' (e) is required only if support_requested is true despite cross_city_move. 'Remote access' (f) is added when normally_remote is true. The selection depends on fact combinations, with 'a' as a mandatory starting point and other sections conditionally applied based on the employee's specific circumstances.

## OL02-002

The required sections for onboarding depend on specific employee attributes. Section 'c' (Training schedule) is mandated when the employee attends cohort training (cohort_training = true). Section 'd' (Equipment handover) is required if the company issues equipment (company_equipment = true). Section 'f' (Remote access) is necessary when the employee works remotely (normally_remote = true). Section 'a' (Appointment) is always included. Other sections like 'x' (Referral award) and 'y' (Anniversary benefit) are added based on additional context not explicitly tied to the five facts, but their inclusion varies across cases. The policy prioritizes factual dependencies over fixed rules, ensuring sections align with the employee's specific onboarding needs.

## OL02-003

The L1 skill involves adding the 'd' (Equipment handover) section when the company will issue equipment (company_equipment = true), as observed in all three cases (R02, R18, R20). This section is consistently added during the process, but task success remains false, indicating additional required sections not explicitly tied to the equipment fact. Other sections like 'e' (Relocation support) or 'f' (Remote access) are added based on cross_city_move and normally_remote flags, but their inclusion varies. The policy requires conditional selection of sections based on facts, yet the final submissions in all cases included extraneous sections, suggesting the exact required set depends on unobserved interactions between facts not captured in the provided data.

## OL02-004

The L1 skill involves adding the 'Relocation support' section (ID 'e') when the employee is moving from another city (cross_city_move = true) or has requested relocation support (support_requested = true), regardless of other factors. However, in both observed cases, adding 'e' did not result in task success, suggesting that additional sections like 'Appointment' (a), 'Onboarding contact' (b), 'Equipment handover' (d), and 'Remote access' (f) may also be required based on other conditions (e.g., company_equipment = true or normally_remote = true). The skill highlights that 'e' is frequently added in scenarios involving cross-city moves or relocation requests, but task success depends on correctly identifying all necessary sections, which remains inconsistent in the observed outcomes.

## OL02-005

The L1 skill involves selecting the 'Appointment' (a) and 'Remote access' (f) sections for all onboarding work orders where the employee usually works remotely (normally_remote: true). The 'Remote access' section (f) is required when the employee works remotely, as confirmed by the policy's dependency on the 'normally_remote' fact. The 'Appointment' section (a) is always necessary. Other sections like 'Relocation support' (e) or 'Equipment handover' (d) are conditionally required based on specific facts (e.g., support_requested or company_equipment), but these were not applicable in the observed cases. The inclusion of 'f' aligns with the remote work requirement, while 'a' ensures foundational onboarding steps. The failed task success in the cases suggests additional sections (like 'x' or 'y') were incorrectly added, highlighting the need to strictly adhere to fact-based dependencies.

## OL02-006

The L1 skill involves adding the 'Referral award' (section x) in scenarios where the employee has requested relocation support (support_requested: true) or company equipment (company_equipment: true), even when these conditions are not explicitly tied to the section's policy requirements. In both cases, the action of adding section x was attempted, but the task failed due to incomplete or incorrect section selection. The draft included additional sections like 'Appointment' (a), 'Onboarding contact' (b), 'Equipment handover' (d), 'Remote access' (f), and 'Anniversary benefit' (y), which varied based on the employee's specific attributes (e.g., remote work status, equipment issuance). The reward remained 0, indicating the required sections were not fully met, and the task_success flag was false, highlighting the need to align section choices strictly with policy-defined dependencies rather than inferred patterns.

## OL02-007

In both cases (R01 and R08), adding section 'y' (Anniversary benefit) was not required for successful onboarding. The task failed (task_success: false) despite adding this section, indicating that 'y' does not apply based on the given facts. The required sections depend on other factors: for cross-city moves (R01) and company equipment (R08), sections like 'e' (Relocation support) or 'd' (Equipment handover) might be relevant, but these were not selected. The policy emphasizes that section applicability depends on specific conditions, not just names, and 'y' appears unrelated to the stated requirements (e.g., no relocation support requested in either case).

## OL02-008

The required sections for the onboarding work order are determined by the employee's specific circumstances. Section 'a' (Appointment) is always required. Section 'c' (Training schedule) is required if the employee will attend cohort training. Section 'd' (Equipment handover) is required if the company will issue equipment. Section 'e' (Relocation support) is required if the employee has requested relocation support. Section 'f' (Remote access) is required if the employee usually works remotely. Sections 'x' and 'y' are not required based on the provided facts.

## OL02-009

The L1 skill involves adding the 'Onboarding contact' section (ID 'b') as the first required step in all cases, which is consistently rewarded. Subsequent sections depend on specific employee attributes: 'Relocation support' (e) is added when relocation support is requested, 'Equipment handover' (d) when company equipment is issued, and 'Remote access' (f) when the employee usually works remotely. However, submission success varies, as seen in case R20, where adding multiple sections did not ensure task success, indicating additional conditions or policy nuances not captured by the initial steps. The required sections are determined by the interplay of the five facts, with 'b' always mandatory and others conditionally applied based on the employee's profile.

## OL02-010

The required sections for onboarding work orders depend on specific employee attributes. The 'Training schedule' (c) is consistently added when the employee will not attend cohort training (cohort_training: false), as evidenced by cases R05, R07, and R13. The 'Appointment' (a) is always required. 'Relocation support' (e) is necessary when the employee has requested relocation support (support_requested: true), as seen in R05 and R13. 'Equipment handover' (d) is mandatory when the company issues equipment (company_equipment: true), though this was not consistently applied in submissions. The 'Remote access' (f) and 'Anniversary benefit' (y) were added in successful cases but are not strictly required by policy. The correct selection includes 'a' and 'c' as foundational sections, with 'e' and 'd' conditionally required based on the facts.

## OL02-011

The required sections for the onboarding work order include 'd' (Equipment handover) when the company does not issue equipment (company_equipment is false). Additional sections like 'x' (Referral award) and 'y' (Anniversary benefit) are consistently added across cases, likely tied to standard onboarding procedures. 'e' (Relocation support) is not required in the observed cases despite support_requested being true, suggesting it may not be mandatory under the current policy. The inclusion of 'f' (Remote access) varies, indicating it may depend on specific conditions like normally_remote status, though this is not uniformly applied across successful submissions. The required sections are determined by a combination of fixed policies and conditional dependencies on the employee's attributes, with 'd' and 'x'/'y' being consistently mandated.

## OL02-012

The L1 skill for this bucket involves selecting the 'Appointment' (a) and 'Relocation support' (e) sections in all cases, as both were consistently added. 'Remote access' (f) and 'Referral award' (x) were also included in both scenarios. 'Onboarding contact' (b) was added in one case but not the other, while 'Anniversary benefit' (y) appeared in the second case. The successful submission in the first case may depend on additional sections like 'Training schedule' (c), though it was not explicitly added. The policy appears to require 'a' and 'e' universally, with other sections varying based on specific conditions not fully aligned with the provided facts.

## OL02-013

The L1 skill for this bucket involves adding the 'Remote access' section (ID 'f') when the employee is moving from another city (cross_city_move is true) and has not requested relocation support (support_requested is false). This pattern is consistently observed across multiple cases where the addition of 'f' was rewarded and led to successful task completion. Additionally, 'f' is added in scenarios where the employee is moving and company equipment is issued, even if relocation support is not requested. However, the presence of 'f' alone does not guarantee success, as other factors like cohort training attendance and remote work status also influence the outcome. The skill emphasizes the conditional dependency of 'f' on cross_city_move and the absence of support_requested, while acknowledging the complexity of interrelated factors in determining the required sections.

## OL02-014

The required section for the onboarding work order is 'x' (Referral award) when the employee is moving from another city and has not requested relocation support, or when they are staying in the same city and have requested relocation support. This pattern is observed across multiple cases where 'x' was added and task success was achieved, indicating that these conditions trigger the necessity of the Referral award section.

## OL02-015

The required section for onboarding work orders is 'y' (Anniversary benefit) when the employee has requested relocation support (support_requested is true). This was consistently added in cases where support_requested was true, leading to successful task completion. However, in cases where support_requested was false, 'y' was occasionally added but resulted in task failure, indicating it is not required in those scenarios. The decision to include 'y' depends directly on the presence of a relocation support request, aligning with the observed patterns in the case outcomes.
