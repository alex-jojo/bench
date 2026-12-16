# L1 Skill Library

## OL04-001

In the onboarding process, adding section 'b' (Onboarding contact) is consistently applied when the employee has requested relocation support (support_requested: true) and works remotely (normally_remote: true), regardless of whether they attend cohort training (cohort_training: true/false) or move cities (cross_city_move: true/false). However, this action alone does not ensure task success, as evidenced by both cases (R02 and R04) where 'b' was added but the final draft included additional sections (e.g., 'y', 'x', 'd', 'e', 'c') based on varying conditions like equipment issuance (company_equipment: true) and training attendance. The reward for adding 'b' is 0 in both cases, indicating it is not a required section under the policy, though it is commonly included in drafts. Task success depends on selecting a combination of sections that align with the employee's specific attributes, such as including 'e' (Relocation support) when cross_city_move is true and 'c' (Training schedule) when cohort_training is true.

## OL04-002

In the observed bucket, adding section 'c' (Training schedule) was attempted in both cases but resulted in zero reward, indicating it was not a required section. The task failed despite adding 'c', suggesting that the correct sections depend on specific facts: cross_city_move and support_requested trigger 'e' (Relocation support), normally_remote and company_equipment require 'f' (Remote access) and 'd' (Equipment handover), while cohort_training absence excludes 'c'. The draft included extraneous sections like 'x' (Referral award) and 'y' (Anniversary benefit), which were not task-relevant, highlighting the need to strictly apply policy-based dependencies rather than adding arbitrary sections.

## OL04-003

The L1 skill involves selecting sections based on specific employee attributes. When an employee is moving from another city (cross_city_move=true) and the company provides equipment (company_equipment=true), the 'Equipment handover' (d) section is added. If relocation support is requested (support_requested=true), the 'Relocation support' (e) section is included. However, in both cases, the task failed due to incorrect section selection, indicating that additional criteria or dependencies exist. The 'Onboarding contact' (b) and 'Appointment' (a) sections are consistently added, but other sections like 'Remote access' (f) or 'Anniversary benefit' (y) were included unnecessarily, leading to task failure. The policy requires careful alignment of section IDs with the five facts, ensuring no extraneous sections are added while covering all necessary ones based on the employee's specific circumstances.

## OL04-004

The L1 skill for this bucket involves selecting the 'e' (Relocation support) section when the employee has requested relocation support (support_requested = true), which is consistently true across all cases. However, task success was false, indicating additional sections may be required based on other facts. For instance, 'd' (Equipment handover) is needed when company_equipment = true (R04, R09), 'c' (Training schedule) when cohort_training = true (R09), and 'f' (Remote access) when normally_remote = true (R01, R04). The 'e' section is universally required due to support_requested, but other sections depend on specific combinations of facts like cross_city_move, company_equipment, and cohort_training. The draft submissions included extra sections ('x', 'y') not directly tied to the core facts, suggesting a need to strictly adhere to fact-based dependencies rather than adding unrelated sections.

## OL04-005

In all three cases (R05, R18, R19), the action of adding section 'f' (Remote access) was attempted, resulting in a reward of 0 and task_success false. While process_points increased (3, 3, 4 respectively), the draft included additional sections like 'a', 'b', 'd', 'e', 'x', 'y' but failed to meet the required criteria. The pattern shows that 'f' was consistently added, yet it did not suffice for task completion, indicating that other sections or conditions may be critical for success. The feedback highlights that the action was not required, as the reward remained 0 across all instances.

## OL04-006

In both cases (R02 and R19), the section 'x' (Referral award) was added despite varying conditions: R02 involved an employee staying in the same city with relocation support requested and company equipment provided, while R19 involved a cross-city move without relocation support and no equipment. However, neither submission achieved task success (task_success: false), indicating that adding 'x' does not guarantee completion. The action of adding 'x' occurred independently of factors like cross-city status or equipment issuance, but the policy’s outcome remains unsatisfactory, suggesting 'x' may not be a required section under these conditions.

## OL04-007

The L1 skill involves selecting onboarding sections based on employee attributes. In both cases, the draft initially included 'a' (Appointment), 'c' (Training schedule), 'd' (Equipment handover), and 'x' (Referral award). The 'e' (Relocation support) or 'f' (Remote access) sections were added based on the 'company_equipment' fact. The 'y' (Anniversary benefit) section was added in both cases but did not contribute to task success, indicating it is not required. The correct sections depend on the 'company_equipment' and 'normally_remote' facts, with 'e' or 'f' being conditionally required. The 'y' section was unnecessarily added, leading to failed submissions, highlighting the need to avoid including non-essential sections.

## OL04-008

The L1 skill for this bucket involves adding the 'Appointment' section (ID 'a') as the initial required section for all onboarding work orders. Subsequent sections depend on specific facts: 'Relocation support' (e) is added if the employee requests relocation support and is moving from another city; 'Onboarding contact' (b) is required for cross-city moves; 'Equipment handover' (d) is needed if the company provides equipment; 'Training schedule' (c) applies if cohort training is required; and 'Remote access' (f) is included if the employee usually works remotely. Sections like 'Referral award' (x) and 'Anniversary benefit' (y) are conditionally added based on task outcomes, but not universally required. The 'Appointment' section is consistently mandated, while others are contextually dependent on the employee's specific circumstances.

## OL04-009

Section 'b' (Onboarding contact) is required when the employee is moving from another city (cross_city_move is true), as evidenced by all six cases in the bucket where this condition was met. This section is consistently added in the initial steps and rewarded, indicating a direct dependency on the cross_city_move fact. Other sections like 'e' (Relocation support) depend on support_requested, and 'd' (Equipment handover) on company_equipment, but 'b' is universally mandated for cross_city_move true.

## OL04-010

The L1 skill for this bucket involves adding the 'Training schedule' (section c) when the employee is not attending cohort training, as evidenced by all cases where this section was rewarded. The 'Appointment' (section a) is consistently added first, indicating a universal requirement. Additional sections like 'Equipment handover' (d), 'Relocation support' (e), 'Remote access' (f), and 'Referral award' (x) are conditionally required based on factors such as company equipment issuance, relocation support requests, and remote work setup. Successful submissions included these sections when their respective conditions were met, highlighting the dependency of section selection on the employee's specific circumstances.

## OL04-011

The L1 skill for this bucket is to add the 'Equipment handover' (d) and 'Relocation support' (e) sections when the employee has requested relocation support (support_requested is true). Additionally, 'Remote access' (f) is required if the employee usually works remotely (normally_remote is true). The 'Training schedule' (c) is added if cohort training is required, and 'Onboarding contact' (b) is included when the employee is moving from another city (cross_city_move is true). These sections are consistently added in successful submissions where task_success is true, aligning with the observed patterns in the case outcomes.

## OL04-012

The required sections for the onboarding work order are 'a' (Appointment) and 'e' (Relocation support) when the employee hasn't requested relocation support. 'd' (Equipment handover) is required if the company will issue equipment, 'c' (Training schedule) is needed if the employee is attending cohort training, and 'b' (Onboarding contact) is required when the employee is moving from another city. These selections align with the observed patterns in the case outcomes, where 'e' was consistently added when support_requested was false, 'd' when company_equipment was true, 'c' when cohort_training was true, and 'b' when cross_city_move was true. The 'a' section is always included as a foundational requirement.

## OL04-013

The required sections for onboarding work orders are 'a' (Appointment) and 'f' (Remote access). These sections are consistently added across all cases, as evidenced by their inclusion in every successful submission. 'a' is always required to initiate the onboarding process, while 'f' is mandated due to the employees' usual on-site work arrangement. Additional sections like 'c' (Training schedule) and 'e' (Relocation support) are conditionally added based on specific factors: 'c' when the employee stays in the same city and requests relocation support, and 'e' when the employee moves from another city without requesting support. However, the core required sections remain 'a' and 'f' in all scenarios.

## OL04-014

The Referral award (section x) is required when the employee is moving from another city (cross_city_move is true), as evidenced by multiple cases where this section was added in response to cross_city_move being true. Relocation support (section e) is also added when the employee has requested relocation support (support_requested is true), though its inclusion varies across cases. The Appointment (a) is consistently included, and other sections like Equipment handover (d) or Remote access (f) depend on specific conditions like company_equipment or normally_remote. The exact required sections depend on the combination of facts, with x being a key addition for cross_city_move scenarios.

## OL04-015

The 'y' section (Anniversary benefit) is added in all cases where the employee has requested relocation support (support_requested = true), regardless of other factors like cross-city moves or remote work status. This action is consistently rewarded (reward = 1) and is part of the required onboarding steps when relocation support is requested, as observed across 14 cases. However, task_success varies, indicating additional dependencies not fully captured by the provided facts.
