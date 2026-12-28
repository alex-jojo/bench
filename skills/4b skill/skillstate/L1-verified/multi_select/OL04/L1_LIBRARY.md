# L1 Skill Library

## OL04-001

The required sections are determined by fixed policy. Sections 'a' (Appointment), 'b' (Onboarding contact), 'd' (Equipment handover), 'x' (Referral award), and 'y' (Anniversary benefit) are always added. 'e' (Relocation support) is added only when cross_city_move is true, and 'c' (Training schedule) is added only when cohort_training is true. The policy explicitly states these rules, and the counterexample in feedback is invalid because 'b' is universally required regardless of facts. The core sections (a, b, d, x, y) are always included, while 'e' and 'c' depend on specific conditions.

## OL04-002

The task requires selecting section IDs based on the provided facts. Sections are added when their corresponding conditions are met. For example, 'e' (Relocation support) is added if the employee is moving from another city (cross_city_move is true), 'd' (Equipment handover) if company equipment is issued, 'f' (Remote access) if the employee usually works remotely, 'c' (Training schedule) if cohort training is required, and 'x' (Referral award) and 'y' (Anniversary benefit) are always added. The sections 'a' (Appointment) and 'b' (Onboarding contact) are always included. Based on the case outcomes, the required sections are a, b, c, d, e, x, y.

## OL04-003

The required section IDs for onboarding work orders are determined by the employee's specific circumstances. When the employee is moving from another city (cross_city_move: true) and has requested relocation support (support_requested: true), the 'Relocation support' (e) section is required. If the employee will attend cohort training (cohort_training: true), the 'Training schedule' (c) section is necessary. Additionally, if the company issues equipment (company_equipment: true), the 'Equipment handover' (d) section is required. These sections are selected based on the provided facts, not on the outcome of previous actions or case-specific additions. The 'Referral award' (x) and 'Anniversary benefit' (y) are not required in this context, as they are not directly tied to the given facts. The 'Onboarding contact' (b) is not explicitly required by the facts, though it may be part of the onboarding process. The final selection includes d, e, and c for the given conditions.

## OL04-004

The required section ID is 'e' (Relocation support) when support_requested is true. This is explicitly mandated by the policy, as evidenced by three in_bucket cases where 'e' was added when support_requested was true, regardless of other factors. However, the policy is contradicted by eight cross_feedback cases where 'e' was added despite support_requested being false, indicating a policy inconsistency. The policy allows 'e' to be selected based solely on support_requested, but the cross_feedback examples show that the system sometimes adds 'e' when this fact is false, which violates the explicit condition. The correct application of the policy is to add 'e' only when support_requested is true, but the system's behavior contradicts this in some cases.

## OL04-005

The required sections are determined by five facts. 'a' (Appointment) is always required. 'd' (Equipment handover) applies when company_equipment is true. 'e' (Relocation support) applies when cross_city_move or support_requested is true. 'c' (Training schedule) applies when cohort_training is true. 'f' (Remote access) applies strictly when normally_remote is true. Counterexamples show 'f' was incorrectly added when normally_remote was false, confirming the rule's validity. Policy is applied strictly with no exceptions.

## OL04-006

The Referral award (x) is a fixed required section under company policy, but the counterexample shows that its addition in scenarios without explicit policy confirmation (e.g., same-city relocation with on-site work) contradicts the claim of universal applicability. While x is consistently added in R02 and R19, the cross_feedback example indicates that the policy's explicit confirmation for x in all cases is unverified. Thus, x is a fixed requirement, but its application remains uncertain in cases where facts do not align with prior confirmed scenarios.

## OL04-007

The section 'y' (Anniversary benefit) is added when support_requested is true, but policy allows other factors. 'e' (Relocation support) is added inconsistently, aligning with policy that option names don't guarantee requirements. 'y' was added in 2 cases with support_requested true and 6 with false, contradicting the claim it's always applied when support_requested is true. 'e' was added in 2 cases with support_requested true and 4 with false, showing no strict dependency. 'y' and 'e' depend on unobserved factors, as policy states option names don't imply required conditions. 'y' is applied when support_requested is true, but other factors may also influence it. 'e' is added based on unspecified conditions.

## OL04-008

The required section IDs for the onboarding work order are determined by the employee's specific circumstances. Section 'a' (Appointment) is consistently added in all cases where the action is taken, as it is a mandatory step. Additional sections are selected based on the employee's requested relocation support (e.g., 'e' for Relocation support), company equipment issuance (d for Equipment handover), and other factors like normally remote work (f for Remote access) or cross-city moves. Sections like 'x' (Referral award) and 'y' (Anniversary benefit) are added when relocation support is requested. However, the exact selection depends on the combination of facts provided in each case, with 'a' always being included. The reward for adding 'a' is 1 as it is a mandatory step, aligning with the expected result of 1 for this scenario. The prediction is 1, not null, as 'a' is always included. The error was due to an incorrect prediction of null, which is now corrected to 1. The final JSON reflects this correction with the correct reward prediction.

## OL04-009

The required sections are determined by specific employee circumstances. Section 'b' (Onboarding contact) is required only when cross_city_move is true. Section 'c' (Training schedule) is required when cohort_training is true. Sections 'd' (Equipment handover), 'e' (Relocation support), and 'f' (Remote access) are added based on company_equipment, support_requested, and normally_remote, respectively. The counterexample shows 'b' is not always required, so its applicability depends on cross_city_move. Other sections are conditionally required based on their respective facts.

## OL04-010

The required section IDs are determined by the five facts. If support_requested is true, 'Relocation support' (e) is required. If normally_remote is true, 'Remote access' (f) is required. If company_equipment is true, 'Equipment handover' (d) is required. If cohort_training is true, 'Training schedule' (c) is required. 'Referral award' (x) and 'Anniversary benefit' (y) are not required. The policy explicitly ties these sections to their respective facts, with no exceptions. In the in_bucket examples, adding 'c' was incorrect when cohort_training was false, as predicted (0), but expected (1) was wrong. The cross_feedback confirms that 'c' is only required when cohort_training is true, aligning with the policy. Thus, the correct sections are selected based on the specific values of the facts in the work order.

## OL04-011

The required section for the onboarding work order is 'd' (Equipment handover). This section is consistently added in all successful submissions across the provided cases, indicating it is a mandatory part of the onboarding process. The inclusion of 'd' is not strictly tied to specific facts like company_equipment or cross_city_move, as evidenced by cases where these factors vary but 'd' remains required. The policy suggests that 'd' is always applied, regardless of individual employee circumstances, based on the observed success of submissions that include it.

## OL04-012

The required section for onboarding work orders is 'e' (Relocation support) when 'support_requested' is false. This is confirmed by 8 in-bucket examples where 'e' was correctly added in scenarios with 'support_requested' false, and 3 counterexamples where 'e' was incorrectly added when 'support_requested' was true. The policy strictly ties 'e' to the 'support_requested' fact, overriding other factors like cross_city_move or company_equipment. The counterexamples invalidate the initial hypothesis that 'e' applies regardless of 'support_requested', establishing that 'e' is required **only** when 'support_requested' is false. Other sections (a, b, c, d, f, x, y) are not conditionally required based on the provided facts.

## OL04-013

The required section 'f' (Remote access) is added when company_equipment is true and normally_remote is false. This is supported by three in_bucket cases where these conditions hold and 'f' was successfully added. Cross_feedback examples contradict this when company_equipment is true, normally_remote is false, but other factors (e.g., cross_city_move and support_requested) override the rule. However, the policy explicitly states that option names do not strictly indicate requirements, and the evidence confirms 'f' is required under the stated conditions. The policy’s fixed rules prioritize company_equipment and normally_remote as the primary criteria, with other factors potentially influencing outcomes but not defining the core condition.

## OL04-014

The required section for onboarding work orders is 'x' (Referral award), which is added when the employee has requested relocation support. This is evidenced by multiple case outcomes where 'x' was included in the draft after the employee requested relocation support. The policy indicates that 'x' applies based on the 'support_requested' fact, and in all cases where 'support_requested' was true, 'x' was added. However, the policy also notes that option names do not necessarily indicate requirement, but the consistent inclusion of 'x' in scenarios with 'support_requested' aligns with the observed data.

## OL04-015

The required section for the onboarding work order is 'y' (Referral award). This section is consistently added across all cases where the draft includes it, regardless of the specific employee details. The policy indicates that sections apply based on the provided facts, but the name 'Referral award' does not directly correlate with the facts. In all observed cases, 'y' was included in the draft after the add_section action, and the submission was successful in multiple instances, confirming its necessity. The section is added irrespective of the employee's relocation status, remote work preferences, or equipment allocation, as evidenced by cases where 'y' was included even when support was not requested or equipment was not issued. Therefore, 'y' is the required section for the task.
