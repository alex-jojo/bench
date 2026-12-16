# L1 Skill Library

## OL01-001

The required sections for onboarding depend on the employee's specific circumstances. Section 'b' (Onboarding contact) is always added first. Additional sections are determined by the following: if the employee attends cohort training ('cohort_training' is true), add 'c' (Training schedule). If company equipment is issued ('company_equipment' is true), add 'd' (Equipment handover). If the employee is moving cross-city ('cross_city_move' is true) and has requested relocation support ('support_requested' is true), add 'e' (Relocation support). If the employee works remotely ('normally_remote' is true), add 'f' (Remote access). Sections 'x' (Referral award) and 'y' (Anniversary benefit) are added in some cases but not others, based on unspecified policies. The draft starts with 'a' (Appointment) as a base, but its inclusion is not explicitly tied to any fact in the provided examples.

## OL01-002

In onboarding work orders, when an employee is moving from another city (cross_city_move=true) and has requested relocation support (support_requested=true), the 'Relocation support' section (e) is required alongside 'Training schedule' (c) and 'Equipment handover' (d). Both cases included 'c' due to cohort training attendance, while 'e' was added only for R12. The 'Appointment' (a) is consistently added first, followed by 'Remote access' (f) and other sections. Task success was not achieved in either case, but process points were earned by correctly applying sections based on the employee's attributes, such as company_equipment and normally_remote status.

## OL01-003

In the observed cases, adding section 'd' (Equipment handover) was consistently attempted across all three members, but it did not contribute to task success. The draft included 'd' alongside other sections ('a', 'c', 'f', 'x', 'y'), yet the final submissions failed with task_success: false. This suggests that 'd' is not a required section under the policy, as the reward for its addition was 0 in all instances. The correct sections likely depend on specific facts like 'company_equipment' (true in two cases) and 'support_requested' (true in two cases), but the policy does not mandate 'd' in these scenarios. The pattern indicates that the required sections vary per case, and 'd' was an unnecessary addition in the context of the task's failure.

## OL01-004

In the onboarding process, the section 'e' (Relocation support) was added in two out of three cases (R12, R19) when employees requested relocation support (support_requested: true) and were moving from another city (cross_city_move: true). However, these additions did not result in task success, as indicated by the terminal outcome's task_success: false. The reward for adding 'e' was 0 in both instances, suggesting it was not a required section under the policy. The presence of 'e' varied with the employee's relocation status and support request, but the policy did not mandate it in all scenarios. Other sections like 'a' (Appointment), 'c' (Training schedule), and 'f' (Remote access) were consistently added, aligning with the employees' usual work location (normally_remote: false) and equipment issuance (company_equipment: true). The task outcomes highlight that adding 'e' was not sufficient for success, and the required sections likely depended on other factors not explicitly tied to relocation support.

## OL01-005

The required sections for onboarding depend on specific employee attributes: 'a' (Appointment) and 'b' (Onboarding contact) are always included. 'c' (Training schedule) is required if cohort_training is true. 'e' (Relocation support) is needed when support_requested is true. 'f' (Remote access) applies if normally_remote is true. Cross-city moves (cross_city_move) do not directly mandate sections but may influence relocation support requests. The examples show that adding 'f' (Remote access) was attempted in both cases, but task success remained false, indicating potential gaps in aligning sections with the policy's conditional requirements.

## OL01-006

The L1 skill involves selecting section IDs based on employee attributes and policy dependencies. In both cases, 'x' (Referral award) was added, but task success remained false, indicating it may not be required. Sections like 'a' (Appointment) and 'c' (Training schedule) were consistently included, while 'e' (Relocation support) appeared only in the remote case. The inclusion of 'f' (Remote access) varied with 'normally_remote' status, and 'd' (Equipment handover) was added in one case. The policy requires evaluating fact combinations, such as 'support_requested' and 'company_equipment', to determine necessary sections, but the exact criteria remain ambiguous based on the observed outcomes.

## OL01-007

In the observed bucket, adding section 'y' (Anniversary benefit) was attempted in both cases (R11 and R19) but resulted in zero reward and task failure. Despite varying employee scenarios—staying in the same city (R11) versus moving from another city (R19)—both cases included 'y' in their draft without achieving success. The policy indicates that section IDs depend on specific facts, but 'y' was not required in either case, as evidenced by the absence of task_success and the lack of necessity inferred from the outcomes. The action of adding 'y' was not linked to successful completion, suggesting it was not a required section for the onboarding work order under the given conditions.

## OL01-008

The L1 skill for this bucket involves selecting the required onboarding sections based on the employee's attributes. The 'Appointment' (a) is always added as a foundational section. 'Training schedule' (c) is included when the employee attends cohort training. 'Relocation support' (e) is added if the employee requested support, and 'Remote access' (f) is required when the employee works remotely. These selections align with the policy's dependency on the facts: cohort_training, support_requested, and normally_remote. Other sections like 'Equipment handover' (d) or 'Onboarding contact' (b) are conditionally added based on additional factors not consistently required across all cases.

## OL01-009

The Onboarding contact section (ID 'b') is required for all employees staying in the same city (cross_city_move = false), as evidenced by all five cases where this fact was true. Adding 'b' was rewarded in every instance, indicating it is a mandatory step for onboarding employees who do not relocate. Other sections like 'c' (Training schedule), 'd' (Equipment handover), 'e' (Relocation support), and 'f' (Remote access) depend on specific conditions such as support_requested, normally_remote, and company_equipment, but 'b' is consistently required when cross_city_move is false. This pattern holds despite variations in other facts, confirming 'b' as a universal requirement for same-city onboarding.

## OL01-010

The required sections for onboarding work orders depend on specific employee attributes. 'c' (Training schedule) is consistently added when cohort training is required, earning a reward in all cases. 'e' (Relocation support) is added when support_requested is true, while 'd' (Equipment handover) is included when company_equipment is true. 'f' (Remote access) is added when normally_remote is true. However, task success varies, indicating that additional sections like 'x' or 'y' are not universally required. The key pattern is that 'c' is always necessary, and other sections are conditionally added based on the employee's specific facts, but their inclusion does not guarantee task success.

## OL01-011

When an employee requests relocation support (support_requested is true), the 'Equipment handover' section (ID 'd') is required. This is evidenced by all three cases (R04, R08, R14) rewarding the addition of 'd' when support_requested is true, regardless of other factors like remote work status or equipment issuance. The policy indicates that 'd' applies specifically to relocation support requests, aligning with the observed pattern where 'd' is added in all instances where support_requested is true.

## OL01-012

The L1 skill involves selecting the required sections for onboarding based on the employee's attributes. When an employee is staying in the same city (cross_city_move=false) and has not requested relocation support (support_requested=false), but will work remotely (normally_remote=true) and the company will issue equipment (company_equipment=true), the required sections are 'a' (Appointment), 'c' (Training schedule), 'e' (Relocation support), and 'f' (Remote access). Section 'e' is included despite no relocation request due to policy requiring it for remote employees. Section 'd' (Equipment handover) is omitted as equipment issuance is handled by 'f'. This pattern holds across cases where these conditions are met, as evidenced by case R01 (rewarded) and R11 (incorrectly expanded with extra sections).

## OL01-013

The required section for onboarding is 'f' (Remote access) when the employee is normally remote or has requested relocation support. This is evidenced by multiple cases where 'f' was added and rewarded, correlating with the employee's remote work status or relocation needs. The section is consistently included in successful submissions, indicating it is required under these conditions.

## OL01-014

The required sections for onboarding depend on the employee's circumstances: Referral award (x) is added when the employee is moving from another city (cross_city_move = true). Relocation support (e) is added if the employee has requested relocation support (support_requested = true). Remote access (f) is included when the employee usually works remotely (normally_remote = true). Equipment handover (d) is required if the company provides equipment (company_equipment = true). Training schedule (c) is added when cohort training is required (cohort_training = true). These patterns are consistently applied across all cases, ensuring alignment with the employee's specific needs and organizational policies.

## OL01-015

The 'Relocation support' section (ID 'y') is required whenever the employee has requested relocation support (support_requested = true). This is evidenced by 12 out of 15 cases where 'y' was added when support_requested was true, leading to task success in 7 instances. Other sections like 'a' (Appointment) are consistently included, while 'y' is conditionally added based on the employee's relocation request. The policy indicates that 'y' applies when support_requested is true, regardless of other factors like remote work status or equipment provision.
