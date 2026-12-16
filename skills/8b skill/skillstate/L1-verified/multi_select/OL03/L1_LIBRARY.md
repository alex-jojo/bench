# L1 Skill Library

## OL03-001

The L1 skill for this bucket involves selecting the required section IDs based on the employee's attributes. Section 'b' (Onboarding contact) is consistently added in all cases. Section 'e' (Relocation support) is added when the employee has requested relocation support or is moving from another city. Section 'c' (Training schedule) is required if the employee attends cohort training. Section 'd' (Equipment handover) is needed if the company issues equipment. Section 'f' (Remote access) is added if the employee usually works remotely. Section 'a' (Appointment) is always included. Sections 'x' and 'y' are occasionally added but not consistently tied to specific facts, indicating they may be optional or context-dependent.

## OL03-002

In the observed bucket, adding 'c' (Training schedule) was rewarded 0 in R06 and R11 but 1 in cross_feedback, where support_requested and company_equipment were both true. This suggests 'c' may depend on these attributes, but inconsistent outcomes leave conditions uncertain. Task success required additional sections beyond 'c', but no definitive rules for section selection are specified in the data.

## OL03-003

The L1 skill observes that section 'd' (Equipment handover) is added when either the employee is moving from another city (cross_city_move: true) or has requested relocation support (support_requested: true). However, adding 'd' alone does not ensure task success, as both cases failed to complete the task. This suggests that while 'd' is relevant under these conditions, additional sections like 'e' (Relocation support) or others may be required depending on other attributes like 'company_equipment' or 'normally_remote'. The pattern indicates that 'd' is a common step in scenarios involving relocation or equipment needs, but further analysis is needed to determine its exact policy dependencies.

## OL03-004

In the onboarding process, the 'Relocation support' (e) section is added when the employee is moving from another city (cross_city_move: true), as evidenced by multiple counterexamples where 'e' was rewarded despite support_requested: false. However, the policy does not explicitly link 'e' to support_requested, and its dependency on other facts like cross_city_move remains uncertain. While 'e' is consistently added for cross_city_move: true, task success often requires additional sections, indicating 'e' alone is insufficient. The reward for adding 'e' (1) occurs regardless of support_requested, contradicting initial assumptions and highlighting the need to prioritize cross_city_move as the primary condition.

## OL03-005

The L1 skill involves adding 'Onboarding contact' (b) always. 'Training schedule' (c) when cohort_training is true. 'Equipment handover' (d) when company_equipment is true. 'Relocation support' (e) when support_requested is true. 'Remote access' (f) when cross_city_move is true. These conditions align with the examples where 'e' is added for support_requested, 'd' for company_equipment, and 'c' for cohort_training. 'f' is tied to cross_city_move, not support_requested, as adding it in cases with support_requested but no cross_city_move resulted in zero reward. Task_success remains false, but required sections are determined by these conditions.

## OL03-006

The L1 skill involves selecting required onboarding sections based on employee attributes. When an employee requests relocation support (support_requested=true), the 'Relocation support' (e) section is added. If the employee usually works remotely (normally_remote=true), 'Remote access' (f) is included. Cohort training attendance (cohort_training=true) necessitates 'Training schedule' (c). 'Appointment' (a) and 'Onboarding contact' (b) are always required. The 'Referral award' (x) section was added in both cases but was not part of the final successful draft, indicating it is not a required section under the policy. The selection depends on the specific facts, ensuring each section aligns with the employee's circumstances without assuming names imply requirements.

## OL03-007

The policy requires 'a' (Appointment) and 'c' (Training schedule) in all cases. 'f' (Remote access) is required when company_equipment is true. 'e' (Relocation support) is required when support_requested is true. 'd' (Equipment handover) is required when company_equipment is true. 'y' (Anniversary benefit) is inconsistently added, with no clear rule, but appears to be added in some cases despite no explicit trigger. Based on the initial request (company_equipment: true), required sections are 'a', 'c', and 'f'.

## OL03-008

The required sections for the onboarding work order are determined by the following conditions: 'Appointment' (a) is always required. 'Relocation support' (e) is added if the employee has requested relocation support (support_requested = true). 'Equipment handover' (d) is required when the company issues equipment (company_equipment = true). 'Remote access' (f) is needed if the employee usually works remotely (normally_remote = true). 'Onboarding contact' (b) is required for cross-city moves (cross_city_move = true). These sections are selected based on the employee's specific attributes to ensure all necessary onboarding steps are covered.

## OL03-009

The L1 skill involves adding the 'Onboarding contact' section (ID 'b') as the first required step for all onboarding work orders, as evidenced by consistent reward across all cases. Additional sections depend on specific facts: 'Relocation support' (e) is required when the employee is moving from another city and has requested relocation support; 'Equipment handover' (d) is needed if company equipment is issued; 'Remote access' (f) applies if the employee usually works remotely. Sections like 'Referral award' (x) and 'Anniversary benefit' (y) are inconsistently added but may depend on other unobserved factors. The 'Training schedule' (c) is never added in successful submissions, suggesting it is not required under the observed conditions. The correct sequence starts with 'b' and includes conditionally required sections based on the employee's profile.

## OL03-010

The L1 skill for this bucket involves adding the 'Training schedule' (c) section when the employee is not attending cohort training, which is consistently the case across all scenarios. The 'Onboarding contact' (a) section is always added as a foundational step. The 'Relocation support' (e) section is required when the employee has requested relocation support, which occurs in three out of four cases. The 'Equipment handover' (d) and 'Remote access' (f) sections depend on company_equipment and normally_remote, respectively, but these are not universally required. The 'Anniversary benefit' (y) and 'Referral award' (x) sections are added in some cases but are not consistently required. The key pattern is that 'c' and 'a' are always necessary, while 'e' is conditionally required based on support_requested, and other sections vary based on specific attributes.

## OL03-011

The 'Equipment handover' section (d) is required when the employee is moving from another city (cross_city_move = true) or has requested relocation support (support_requested = true), regardless of other factors. Both cases in the bucket demonstrate that adding 'd' is necessary under these conditions, as evidenced by the reward received for the action and the successful submission of the task. In R10, the employee's cross_city_move = true triggered 'd', while in R19, support_requested = true did so, even though cross_city_move = false. This pattern indicates that 'd' applies to either scenario, aligning with the observed outcomes.

## OL03-012

The required section for onboarding work orders is 'Relocation support' (ID 'e') exclusively when the employee has not requested relocation support (support_requested is false). This rule is validated by consistent reward 1 in all examples where support_requested is false, while reward 0 occurs when support_requested is true (counterexample). Other sections like 'Appointment' (a) or 'Onboarding contact' (b) are added based on independent factors, but 'e' depends solely on the absence of relocation support requests. No other conditions or exceptions are supported by the evidence.

## OL03-013

The L1 skill involves adding the 'f' (Remote access) section as a required step in onboarding work orders, particularly when employees are moving from another city or require relocation support. This action was consistently rewarded (reward=1) across all three cases (R09, R14, R20) during the add_section step, indicating its relevance to the task. However, only R09 achieved task_success after submission, while R14 and R20 failed, suggesting that additional sections (e.g., 'x' and 'y') may have been incorrectly added. The policy implies that 'f' is conditionally required based on factors like cross_city_move or support_requested, but the exact criteria are not explicitly defined in the data. The observed pattern shows that 'f' is a critical component, yet its inclusion alone does not guarantee success, as other factors (e.g., additional sections or submission timing) may influence outcomes. Evidence from case R09 (step/3) and R20 (step/2) highlights the consistent reward for adding 'f', while case R14 (step/5) also rewarded it but failed upon submission, indicating potential dependencies on other untried sections or policy constraints.

## OL03-014

The required section 'x' (Referral award) is added exclusively when support_requested = true, as evidenced by 8 consistent cases where it was rewarded (prediction 1/expected 1) in such scenarios. Contradicted cases (2 instances) where support_requested = false still included 'x' but failed task success, confirming the conditional dependency. No other facts (cross_city_move, company_equipment, normally_remote, cohort_training) influence this rule. The reward is guaranteed only when support_requested is true, aligning with the observed 14-case pattern where 'x' was consistently added in scenarios matching this condition.

## OL03-015

The required section for onboarding is 'y' (Anniversary benefit), which is consistently added across all cases regardless of the employee's relocation status or support requests. This section is always included in the draft, indicating it is a mandatory part of the onboarding process for every new hire, irrespective of other factors like cross-city moves, equipment issuance, or training attendance. The reward for adding 'y' is consistently granted, confirming its necessity in every scenario.
