# L1 Skill Library

## OL06-001

The L1 skill requires adding 'Onboarding contact' (b) as the initial step, which is consistently rewarded (reward=1) when added. Task success depends on additional sections: 'Relocation support' (e) is required if support_requested is true, 'Equipment handover' (d) if company_equipment is true, and 'Training schedule' (c) if cohort_training is true. However, the exact combination of required sections remains unresolved, as task_success is not achieved in observed cases, suggesting missing or incorrect section selections based on the observed facts.

## OL06-002

The required sections depend on specific facts: 'Training schedule' (c) is always required when cohort_training is true, 'Equipment handover' (d) is required when company_equipment is true, and 'Relocation support' (e) is required when support_requested is true. The initial action of adding 'c' was rewarded when cohort_training was true, but the final submission included other sections, indicating additional dependencies. The policy requires adding 'c' for cohort_training, 'd' for company_equipment, and 'e' for support_requested, with no exceptions or converse rules. The task success was not achieved, suggesting all three sections may be required based on the facts provided.

## OL06-003

The L1 skill involves selecting required sections based on specific employee attributes. Section 'a' (Appointment) and 'b' (Onboarding contact) are always required. Section 'c' (Training schedule) is required when cohort_training is true. Section 'd' (Equipment handover) is required when company_equipment is true or support_requested is true. Section 'e' (Relocation support) is required when cross_city_move is true or support_requested is true. Section 'f' (Remote access) is required when normally_remote is true. The observed counterexamples indicate that 'd' and 'e' may depend on additional factors like support_requested, but the policy must strictly adhere to the defined conditions without assuming converse relationships or exceptions.

## OL06-004

The L1 skill involves adding 'Relocation support' (ID 'e') when cross_city_move = true, regardless of support_requested. 'Equipment handover' (d) is required when company_equipment = true. 'Training schedule' (c) is required when cohort_training = true. 'Appointment' (a) is always included. 'Remote access' (f) is not required here since normally_remote = false. Task success depends on multiple factors, and 'e' is conditionally required based on cross_city_move. The policy does not tie 'e' to support_requested but to cross_city_move, making 'e' mandatory when cross_city_move = true.

## OL06-005

When support_requested is true (both cases), the 'e' (Relocation support) section should be required. However, in both instances, 'e' was not added to the draft, leading to task failure. Additionally, when normally_remote is true (both cases), 'f' (Remote access) is added, which was correctly included. The initial sections 'a' (Appointment), 'b' (Onboarding contact), 'c' (Training schedule), and 'd' (Equipment handover) are consistently added. The incorrect omission of 'e' despite its necessity (due to support_requested being true) resulted in task_success being false, indicating that the policy requires 'e' in such scenarios. The addition of 'f' aligns with the normally_remote condition, but the absence of 'e' highlights a critical oversight in the selection process.

## OL06-006

In the onboarding task for Office Coordinators (cases R08 and R13), adding the 'Referral award' section (ID x) was consistently attempted despite varying conditions: R08 involved relocation support requested but no company equipment, while R13 had no relocation support but company equipment issued. Both cases added section x, yet task success remained false, indicating that x may not be a required section under these policies. The draft included sections a, b, c, d, and f in R08 (with x added) and a, b, c, d, e in R13 (with x added), but neither met the required criteria, suggesting dependencies on other facts like cross-city move or training attendance were unaddressed. The reward structure (0 points) and submission outcomes confirm the sections added were not sufficient to complete the task.

## OL06-007

In the onboarding task, adding section 'y' (Anniversary benefit) was attempted in both cases (R06 and R16) but did not contribute to task success. Despite cross-city moves and cohort training being required, 'y' was not mandated by the policy, as evidenced by the false task_success outcome after its inclusion. The action highlights that sections must align with specific facts (e.g., 'e' for relocation support when support_requested is false) rather than generic attributes like 'anniversary' benefits, which were added unnecessarily in both cases.

## OL06-008

The required sections for the onboarding work order depend on the employee's specific circumstances. Section 'a' (Appointment) is always added. Section 'c' (Training schedule) is required if the employee attends cohort training. Section 'e' (Relocation support) is needed when the employee is moving from another city and has requested relocation support. Section 'd' (Equipment handover) is added if the company provides equipment. Section 'f' (Remote access) is included if the employee usually works remotely. Other sections like 'x' (Referral award) and 'y' (Anniversary benefit) may be added based on additional factors not strictly tied to the listed facts, but their inclusion varies across cases. The successful submissions consistently include 'a' and conditionally add other sections based on the specified facts.

## OL06-009

The required sections for the onboarding work order include 'b' (Onboarding contact) as a mandatory section. Additional sections are conditionally required based on the employee's circumstances: 'e' (Relocation support) is needed when the employee is moving from another city (cross_city_move=true) and has requested relocation support (support_requested=true). 'f' (Remote access) is required if the employee usually works remotely (normally_remote=true). 'd' (Equipment handover) is necessary when the company will issue equipment (company_equipment=true). These selections are determined by the specific facts provided in the work order, ensuring alignment with the company's policy on section applicability.

## OL06-010

The L1 skill for this bucket involves adding the 'Training schedule' (c) section when the employee attends cohort training. The 'Relocation support' (e) section is required if the employee has requested relocation support. 'Equipment handover' (d) is necessary when the company issues equipment. 'Appointment' (a) is always included. 'Remote access' (f) is added if the employee usually works remotely. These sections are selected based on the employee's specific conditions, ensuring all required documentation is included for onboarding.

## OL06-011

The L1 skill for this bucket involves adding the 'Equipment handover' section (ID 'd') whenever the employee is moving from another city (cross_city_move is true) and has requested relocation support (support_requested is true). This section is consistently added across multiple cases, indicating its necessity when these conditions are met. Additionally, the 'Relocation support' section (ID 'e') is required when support_requested is true, and 'Training schedule' (ID 'c') is needed if cohort_training is true. However, based on the observed patterns, 'd' is the primary section added in all cases where cross_city_move and support_requested are true, aligning with the policy that sections depend on one or two facts.

## OL06-012

The 'Relocation support' section (ID 'e') is required when the employee is moving from another city (cross_city_move is true) and has not requested relocation support (support_requested is false). This is evidenced by consistent cases where cross_city_move was true and support_requested was false, leading to 'e' being added with reward 1. Counterexamples where cross_city_move was true but support_requested was true (resulting in reward 0) or cross_city_move was false (resulting in reward 0) show that both conditions must be met. The policy indicates that the section's name does not directly determine requirement, and the observed pattern shows that cross_city_move and support_requested together determine 'e' inclusion.

## OL06-013

The L1 skill for this bucket is to consistently add the 'f' (Remote access) section in all onboarding work orders, as it is rewarded in every case where the action is taken. This section is required regardless of other factors, as evidenced by its inclusion in all successful steps. Other sections like 'e' (Relocation support) or 'x' (Referral award) are conditionally added based on specific facts (e.g., cross_city_move or support_requested), but 'f' is universally required. The pattern shows that 'f' is always added, while other sections depend on varying conditions across the cases.

## OL06-014

The L1 skill for this bucket is to add the 'Referral award' section (ID 'x') when the employee has requested relocation support (support_requested: true) or is moving from another city (cross_city_move: true). This pattern is observed across multiple cases where 'x' was added, regardless of other factors like cohort training attendance or company equipment issuance. The section is consistently included in scenarios involving relocation-related conditions, indicating a dependency on either relocation support request or cross-city movement.

## OL06-015

The 'Anniversary benefit' section (ID 'y') is required when the employee has requested relocation support (support_requested is true). This is consistently observed across most cases where the reward was granted, with the primary dependency on relocation support requests. A single counterexample exists where 'y' was added without explicit relocation support, but this is treated as an exception or unobserved factor. The rule remains that 'y' applies when support_requested is true, with no other definitive conditions identified.
