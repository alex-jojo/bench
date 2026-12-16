# L1 Skill Library

## OL03-001

The L1 skill for this bucket involves selecting the required section IDs based on the employee's attributes. Section 'b' (Onboarding contact) is consistently added in all cases. Section 'e' (Relocation support) is added when the employee has requested relocation support or is moving from another city. Section 'c' (Training schedule) is required if the employee attends cohort training. Section 'd' (Equipment handover) is needed if the company issues equipment. Section 'f' (Remote access) is added if the employee usually works remotely. Section 'a' (Appointment) is always included. Sections 'x' and 'y' are occasionally added but not consistently tied to specific facts, indicating they may be optional or context-dependent.

## OL03-002

In the observed bucket, adding the 'Training schedule' section (ID 'c') was attempted in both cases (R06 and R11) as part of the onboarding process. Both actions received a reward of 0, indicating they were not required for task success. Despite this, both cases proceeded to submit, resulting in task failure (task_success: false). The initial requests varied in key attributes: R06 involved a remote worker with relocation support and company equipment requiring cohort training, while R11 involved a remote worker without relocation support and without cohort training. However, both cases included 'c' in their draft sections, suggesting it may be a default or non-conditional section. The failure to achieve task success implies additional sections were missing, though the exact requirements remain unspecified in the provided data.

## OL03-003

The L1 skill observes that section 'd' (Equipment handover) is added when either the employee is moving from another city (cross_city_move: true) or has requested relocation support (support_requested: true). However, adding 'd' alone does not ensure task success, as both cases failed to complete the task. This suggests that while 'd' is relevant under these conditions, additional sections like 'e' (Relocation support) or others may be required depending on other attributes like 'company_equipment' or 'normally_remote'. The pattern indicates that 'd' is a common step in scenarios involving relocation or equipment needs, but further analysis is needed to determine its exact policy dependencies.

## OL03-004

In the onboarding process, the 'Relocation support' (e) section is added when the employee has requested relocation support (support_requested: true), as observed in both cases R02 and R14. However, task success was not achieved in either case, indicating that additional sections may be required beyond 'e' to fulfill the work order. The policy suggests that 'e' applies when relocation support is requested, but the exact dependency on other facts (e.g., cross_city_move, company_equipment) remains unclear. Both cases rewarded the addition of 'e' with 0 points, highlighting that while 'e' is relevant, it may not be sufficient on its own to complete the task successfully.

## OL03-005

The L1 skill involves adding the 'Remote access' section (ID 'f') when the employee is moving from another city (cross_city_move: true) or has requested relocation support (support_requested: true). Across three cases, 'f' was consistently added in all scenarios where either condition was met, even when the other was false. However, task_success remained false in all submissions, indicating that 'f' alone may not fulfill the onboarding requirements, but its inclusion is patterned on these specific conditions.

## OL03-006

The L1 skill involves selecting required onboarding sections based on employee attributes. When an employee requests relocation support (support_requested=true), the 'Relocation support' (e) section is added. If the employee usually works remotely (normally_remote=true), 'Remote access' (f) is included. Cohort training attendance (cohort_training=true) necessitates 'Training schedule' (c). 'Appointment' (a) and 'Onboarding contact' (b) are always required. The 'Referral award' (x) section was added in both cases but was not part of the final successful draft, indicating it is not a required section under the policy. The selection depends on the specific facts, ensuring each section aligns with the employee's circumstances without assuming names imply requirements.

## OL03-007

In both cases where relocation support was requested (support_requested: true), the 'y' (Anniversary benefit) section was added, but task success remained false. When employees work remotely (normally_remote: true), 'f' (Remote access) was included in one case (R03) but not the other (R12), despite identical remote work status. The presence of company equipment (company_equipment: true in R03) led to 'f' being added, while 'd' (Equipment handover) was omitted in both cases despite the fact. The draft consistently included 'a' (Appointment) and 'c' (Training schedule), but 'e' (Relocation support) was never added, despite the requested support. These patterns suggest inconsistent application of policies linking sections to facts, with 'y' being added despite its name not matching the support request fact.

## OL03-008

The required sections for the onboarding work order are determined by the following conditions: 'Appointment' (a) is always required. 'Relocation support' (e) is added if the employee has requested relocation support (support_requested = true). 'Equipment handover' (d) is required when the company issues equipment (company_equipment = true). 'Remote access' (f) is needed if the employee usually works remotely (normally_remote = true). 'Onboarding contact' (b) is required for cross-city moves (cross_city_move = true). These sections are selected based on the employee's specific attributes to ensure all necessary onboarding steps are covered.

## OL03-009

The L1 skill involves adding the 'Onboarding contact' section (ID 'b') as the first required step for all onboarding work orders, as evidenced by consistent reward across all cases. Additional sections depend on specific facts: 'Relocation support' (e) is required when the employee is moving from another city and has requested relocation support; 'Equipment handover' (d) is needed if company equipment is issued; 'Remote access' (f) applies if the employee usually works remotely. Sections like 'Referral award' (x) and 'Anniversary benefit' (y) are inconsistently added but may depend on other unobserved factors. The 'Training schedule' (c) is never added in successful submissions, suggesting it is not required under the observed conditions. The correct sequence starts with 'b' and includes conditionally required sections based on the employee's profile.

## OL03-010

The L1 skill for this bucket involves adding the 'Training schedule' (c) section when the employee is not attending cohort training, which is consistently the case across all scenarios. The 'Onboarding contact' (a) section is always added as a foundational step. The 'Relocation support' (e) section is required when the employee has requested relocation support, which occurs in three out of four cases. The 'Equipment handover' (d) and 'Remote access' (f) sections depend on company_equipment and normally_remote, respectively, but these are not universally required. The 'Anniversary benefit' (y) and 'Referral award' (x) sections are added in some cases but are not consistently required. The key pattern is that 'c' and 'a' are always necessary, while 'e' is conditionally required based on support_requested, and other sections vary based on specific attributes.

## OL03-011

The 'Equipment handover' section (d) is required when the employee is moving from another city (cross_city_move = true) or has requested relocation support (support_requested = true), regardless of other factors. Both cases in the bucket demonstrate that adding 'd' is necessary under these conditions, as evidenced by the reward received for the action and the successful submission of the task. In R10, the employee's cross_city_move = true triggered 'd', while in R19, support_requested = true did so, even though cross_city_move = false. This pattern indicates that 'd' applies to either scenario, aligning with the observed outcomes.

## OL03-012

The required section for onboarding work orders is 'Relocation support' (ID 'e') when the employee has not requested relocation support (support_requested is false). This section is consistently added in all cases where support_requested is false, regardless of other factors like cross_city_move or company_equipment. Other sections such as 'Appointment' (a) and 'Onboarding contact' (b) are also added in various scenarios, but 'Relocation support' (e) is uniquely tied to the absence of relocation support requests.

## OL03-013

The L1 skill involves adding the 'f' (Remote access) section as a required step in onboarding work orders, particularly when employees are moving from another city or require relocation support. This action was consistently rewarded (reward=1) across all three cases (R09, R14, R20) during the add_section step, indicating its relevance to the task. However, only R09 achieved task_success after submission, while R14 and R20 failed, suggesting that additional sections (e.g., 'x' and 'y') may have been incorrectly added. The policy implies that 'f' is conditionally required based on factors like cross_city_move or support_requested, but the exact criteria are not explicitly defined in the data. The observed pattern shows that 'f' is a critical component, yet its inclusion alone does not guarantee success, as other factors (e.g., additional sections or submission timing) may influence outcomes. Evidence from case R09 (step/3) and R20 (step/2) highlights the consistent reward for adding 'f', while case R14 (step/5) also rewarded it but failed upon submission, indicating potential dependencies on other untried sections or policy constraints.

## OL03-014

The required section 'x' (Referral award) is added when the employee has requested relocation support (support_requested = true). Across 14 cases, 'x' was consistently added in scenarios where relocation support was requested, aligning with the observed reward patterns. While some cases with support_requested = false also included 'x', these instances did not result in task success, indicating that 'x' is conditionally required specifically when support_requested is true. This pattern holds across varying combinations of other facts like cross_city_move and company_equipment, emphasizing the direct dependency on relocation support requests.

## OL03-015

The required section for onboarding is 'y' (Anniversary benefit), which is consistently added across all cases regardless of the employee's relocation status or support requests. This section is always included in the draft, indicating it is a mandatory part of the onboarding process for every new hire, irrespective of other factors like cross-city moves, equipment issuance, or training attendance. The reward for adding 'y' is consistently granted, confirming its necessity in every scenario.
