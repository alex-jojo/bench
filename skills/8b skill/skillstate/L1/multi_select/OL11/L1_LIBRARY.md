# L1 Skill Library

## OL11-001

The L1 skill involves adding the 'Onboarding contact' section (ID 'b') as a consistent initial step across all cases, though it does not contribute to task success. Required sections depend on specific facts: 'Relocation support' (e) is added when support_requested is true, 'Equipment handover' (d) when company_equipment is true, 'Training schedule' (c) when cohort_training is true, and 'Remote access' (f) when normally_remote is true. However, in all cases, 'b' is added without reward, indicating it may not be required, while other sections vary based on the employee's attributes. The final submissions include additional sections like 'Referral award' (x) and 'Anniversary benefit' (y), but task success remains false, suggesting incomplete alignment with policy conditions.

## OL11-002

In the observed bucket, adding section 'c' (Training schedule) was attempted in both cases where cohort_training was explicitly stated as true. However, neither addition earned a reward (reward=0), indicating that 'c' alone does not suffice for task success. In Case R13 (cross_city_move=true, support_requested=true, company_equipment=false, normally_remote=true), 'c' was added but 'e' (Relocation support) was omitted, while in Case R18 (cross_city_move=false, support_requested=true, company_equipment=true, normally_remote=false), 'c' and 'e' were both added. The absence of reward suggests that 'c' may depend on additional conditions like company_equipment or normally_remote, but the exact dependency remains unclear due to incomplete task success in both cases.

## OL11-003

The L1 skill involves selecting the 'Equipment handover' (d) section when the employee is moving from another city (cross_city_move: true), regardless of company_equipment status, but this action was incorrectly applied in R13 where company_equipment was false. Additionally, 'Relocation support' (e) should be added when support_requested is true, which was missing in R13's final draft. The pattern shows that 'd' is frequently added for cross_city_move cases, but its necessity depends on company_equipment and relocation support requests, which were not consistently aligned with the policy in the observed outcomes.

## OL11-004

When an employee is moving from another city (cross_city_move: true), the 'Relocation support' (e) section is added to the onboarding workflow, regardless of whether they requested relocation support (support_requested). However, adding 'e' alone does not guarantee task success, as evidenced by cases R03 and R09 where the task failed despite including 'e' in the draft. This suggests that 'e' is a necessary but insufficient section, requiring additional sections like 'Appointment' (a) and 'Onboarding contact' (b) to be included for a complete onboarding plan.

## OL11-005

In the observed bucket, adding section 'f' (Remote access) was consistently attempted across all three cases (R03, R09, R10) despite varying conditions. However, none of the submissions achieved task success (task_success: false). Key patterns include: 1) All cases initially included 'a' (Appointment) and 'e' (Relocation support) in drafts, with 'f' added in subsequent steps. 2) The action of adding 'f' occurred when cross_city_move was true (R03, R09) or false (R10), but support_requested varied (false in R03, true in R09/R10). 3) Task success remained false despite these actions, indicating 'f' may not be required under these conditions or other sections were missing. 4) The reward for adding 'f' was 0 in all cases, suggesting it was not a required section for task completion.

## OL11-006

In the observed bucket, both cases added the 'x' (Referral award) section during the onboarding process, alongside 'y' (Anniversary benefit), despite differing conditions: one employee works remotely without company equipment, while the other works on-site with equipment. However, submissions failed (task_success: false), indicating that adding 'x' and 'y' alone was insufficient. The draft included 'a' (Appointment) and 'f' (Remote access) in both cases, with additional sections like 'b' (Onboarding contact) or 'd' (Equipment handover) depending on the scenario. The policy suggests 'x' may be conditionally applied, but the exact criteria for required sections remain unclear from the data, as the task outcomes did not confirm success even after these additions.

## OL11-007

In both cases (R10 and R15), the section 'y' (Anniversary benefit) was added to the draft when the employee requested relocation support, regardless of whether they worked remotely or on-site, or if company equipment was issued. However, neither case achieved task success, indicating that adding 'y' alone does not guarantee completion. The action was consistently taken in scenarios where relocation support was requested, aligning with the observed pattern of including 'y' in such contexts.

## OL11-008

The required section for all onboarding work orders is 'a' (Appointment), as it was consistently added in every initial step and rewarded across all cases. This section is mandatory regardless of other factors like relocation support or equipment issuance, as evidenced by its universal inclusion in successful submissions. Other sections (e.g., 'b', 'e', 'x', 'y') depend on specific conditions but 'a' is always required.

## OL11-009

The L1 skill for this bucket involves consistently adding the 'Onboarding contact' section (ID 'b') as a mandatory requirement across all cases. This section is always included in the draft, as evidenced by its presence in every initial step (e.g., cases R01-R19). Additional sections are conditionally added based on specific facts: 'Relocation support' (e) is required when the employee requests relocation support (support_requested = true), 'Equipment handover' (d) is needed if the company issues equipment (company_equipment = true), 'Training schedule' (c) is added if cohort training is required (cohort_training = true), and 'Remote access' (f) is included when the employee works remotely (normally_remote = true). The 'Anniversary benefit' (y) is occasionally added, but its inclusion varies and is not strictly tied to a single fact. The skill emphasizes that 'b' is always required, while other sections depend on combinations of the five facts provided in the work order.

## OL11-010

When an employee is moving from another city (cross_city_move is true), the Training schedule (section 'c') is required. This is evidenced by cases where adding 'c' was rewarded, such as in R01, R02, R09, R16, and R17. However, additional sections like 'e' (Relocation support) or 'y' (Anniversary benefit) may be added during submission, which can lead to task failure if not aligned with the required sections. The consistent requirement for 'c' aligns with the policy that sections depend on one or two facts, specifically cross_city_move, which is true in all these cases.

## OL11-011

Section 'd' (Equipment handover) is required when the company will not issue equipment (company_equipment = false), regardless of whether the employee is moving from another city or has requested relocation support. This is based on the observed cases where 'd' was added in both scenarios where company_equipment was false, indicating a consistent requirement when equipment is not provided.

## OL11-012

The required sections for onboarding work orders are determined by specific employee attributes. The 'Appointment' (a) section is always required. The 'Relocation support' (e) section is needed when the employee has requested relocation support (support_requested = true). The 'Training schedule' (c) is required if the employee attends cohort training (cohort_training = true). The 'Equipment handover' (d) is necessary when the company issues equipment (company_equipment = true). The 'Remote access' (f) section applies if the employee usually works remotely (normally_remote = true). These selections ensure alignment with the employee's specific circumstances and organizational policies.

## OL11-013

When an employee is moving from another city (cross_city_move is true), the 'f' (Remote access) section is required. The 'a' (Appointment) section is always added as part of the onboarding process. The 'd' (Equipment handover) section is included in the draft regardless of company_equipment status, but 'f' is consistently rewarded when cross_city_move is true, indicating its necessity for cross-city moves. The 'y' (Anniversary benefit) section is added in submissions but not explicitly tied to any fact, suggesting it may be a default or optional addition. The policy requires 'f' for cross-city moves, while other sections depend on additional factors not fully specified in the cases.

## OL11-014

The L1 skill for this bucket involves selecting the 'Appointment' (a) and 'Onboarding contact' (b) sections as mandatory for all onboarding work orders. The 'Referral award' (x) section is added when the employee has requested relocation support (support_requested = true), regardless of cross-city movement. The 'Relocation support' (e) section is included when the employee is moving from another city (cross_city_move = true). Additionally, the 'Anniversary benefit' (y) is added when the employee does not usually work remotely (normally_remote = false). These selections are based on observed patterns across multiple cases, ensuring alignment with the policy's conditional dependencies.

## OL11-015

The L1 skill for this bucket is to add the 'Relocation support' section (ID 'y') when the employee is moving from another city (cross_city_move is true) or has requested relocation support (support_requested is true). This section is consistently added in cases where either condition is met, though there are instances where it is added even when neither condition is explicitly stated, suggesting potential policy variations or additional factors not captured in the provided data. The decision to include 'y' aligns with scenarios requiring relocation assistance, regardless of whether the employee explicitly requested it, particularly when cross_city_move is true. However, the observed data includes exceptions, indicating the need for further clarification on the exact policy triggers for this section.
