# L1 Skill Library

## OL07-001

The section 'b' (Onboarding contact) is required only when cross_city_move is false, as explicitly stated in the policy. Other sections depend on distinct facts: 'd' (Equipment handover) when company_equipment is true, 'c' (Training schedule) when cohort_training is true, and 'f' (Remote access) when normally_remote is true. The policy's condition for 'b' is strictly enforced, but the feedback contains six counterexamples where 'b' was added when cross_city_move is true, contradicting the policy. These cases are invalid under the stated rule, but the skill remains grounded in the explicit policy, not the feedback. Required sections for the current work order are 'b', 'd', 'c', and 'f' based on the facts.

## OL07-002

The L1 skill for selecting onboarding sections requires evaluating five boolean facts: cohort_training, company_equipment, cross_city_move, support_requested, and normally_remote. Sections are added based on fixed policy, not just named attributes. For example, 'c' (Training schedule) is required only when cohort_training is true. 'e' (Relocation support) is needed if support_requested or cross_city_move is true. 'f' (Remote access) applies when normally_remote is true. 'd' (Equipment handover) is required if company_equipment is true. Sections are added independently based on these facts, with no automatic dependencies. The task requires selecting exactly one section per fact that applies, ensuring no duplicates or missing sections. The final draft must include all required IDs exactly once, as determined by the facts in the work order.

## OL07-003

The required sections are 'd' (Equipment handover) and 'e' (Relocation support). 'd' is added when company_equipment is true, and 'e' is added when support_requested is true. The policy mandates inclusion when the corresponding facts are true, regardless of other factors. Counterexamples show that adding sections when facts are false violates the policy. In this case, both facts are true, so 'd' and 'e' are required.

## OL07-004

The required sections for the onboarding work order are determined by the following facts: when cross_city_move is true, sections e (Relocation support), d (Equipment handover), and a (Appointment) are required. Additionally, if normally_remote is true and support_requested is true, section f (Remote access) is added. Sections x (Referral award) and y (Anniversary benefit) are included in all cases.

## OL07-005

The required sections are 'c' (Training schedule) and 'f' (Remote access). 'c' applies when cohort_training is true, and 'f' when normally_remote is true. 'e' (Relocation support) is excluded because support_requested is false, and 'd' (Equipment handover) is excluded because company_equipment is false. 'a' and 'b' are not explicitly required by the facts. The policy states sections apply based on explicit facts, not inferred conditions. Counterexamples in feedback show that 'f' is only required when normally_remote is true, which aligns with the current facts.

## OL07-006

The required sections are determined by explicit facts. 'a' (Appointment) is always required as it's part of onboarding. 'b' (Onboarding contact) is required when there's a need for contact, which is implied by the welcome letter. 'c' (Training schedule) is required when cohort_training is true. 'f' (Remote access) is required when normally_remote is true. 'x' (Referral award) is not required unless explicitly stated, which it isn't. 'e' (Relocation support) is only required when support_requested is true, which was false in the first case. 'd' (Equipment handover) is not required when company_equipment is false. 'y' (Anniversary benefit) is not required. The final required sections are 'a', 'b', 'c', and 'f' based on the explicit facts provided in the work order.

## OL07-007

The required sections are determined by explicit facts and a fixed policy. 'e' (Relocation support) is required when support_requested is true. 'f' (Remote access) is required when normally_remote is true. 'y' (Anniversary benefit) is always added as a fixed policy, regardless of facts. Other sections like 'a', 'b', 'd', 'x' may be added based on implicit rules not fully defined in the policy, but they are not explicitly required by the facts. 'y' is consistently added in all cases, indicating a fixed policy mandate.

## OL07-008

The required section ID for the onboarding work order is 'a' (Appointment), as it is always added in all cases. Additional sections are selected based on the employee's specific circumstances: 'd' (Equipment handover) when company_equipment is true, 'e' (Relocation support) when support_requested is true, and 'f' (Remote access) when normally_remote is true. Other sections like 'c' (Training schedule), 'x' (Referral award), and 'y' (Anniversary benefit) are not consistently required and depend on additional factors not explicitly tied to the provided facts.

## OL07-009

The required section IDs for the onboarding work order are 'a' (Appointment) and 'b' (Onboarding contact), as they are consistently added in all cases. Additional sections like 'c' (Training schedule), 'd' (Equipment handover), 'e' (Relocation support), and 'f' (Remote access) are added based on specific facts: cohort_training, company_equipment, cross_city_move, and normally_remote. 'x' (Referral award) and 'y' (Anniversary benefit) are not consistently required and depend on context not fully specified in the provided data.

## OL07-010

When the employee is moving from another city (cross_city_move is true), add section 'c' (Training schedule) to the draft. This is based on consistent patterns across cases where cross_city_move is true, regardless of other factors like support_requested or normally_remote. Section 'c' is always added in these scenarios, as evidenced by the task outcomes in cases R06, R09, R15, R17, and R18.

## OL07-011

The required section ID for the onboarding work order is 'd' (Equipment handover). This section is consistently added across multiple cases, regardless of the specific values of the facts, as indicated by the case outcomes. Despite varying conditions such as company_equipment status, cross_city_move, and normally_remote, the catalog entry 'd' is always included in the draft when the employee is working remotely or when other factors align with the policy's non-expected requirements. The policy emphasizes that the names of the options do not strictly dictate their necessity, leading to the consistent inclusion of 'd' in the final draft.

## OL07-012

The required section is 'e' (Relocation support) when support_requested is true, as evidenced by 7 cases where the condition was explicitly met. However, a counterexample shows a case where support_requested was true but 'e' was rejected, suggesting the policy may depend on additional factors (e.g., cross_city_move) not explicitly stated. Despite this, the majority of cases align with the rule that 'e' applies when support_requested is true, and no other section is required based on the given facts. The policy remains tentative due to the counterexample, but 'e' is the primary section to add when support_requested is true.

## OL07-013

The required sections for the onboarding work order are 'a' (Appointment) always, 'e' (Relocation support) when support_requested is true, 'd' (Equipment handover) when company_equipment is true, and 'f' (Remote access) when support_requested is true. 'b' (Onboarding contact) is included in some cases but not universally. 'x' (Referral award) and 'y' (Anniversary benefit) are added in some cases but not required. The policy states that 'f' is required only when support_requested is true, as evidenced by multiple successful submissions, despite a counterexample where 'f' was added when support_requested was false (reward 0). 'e' is required when support_requested is true, aligning with the policy that the section name does not necessarily indicate requirement but is applied based on facts.

## OL07-014

The required section for the onboarding work order is 'x' (Referral award). This is determined by the consistent addition of 'x' in all cases where the 'add_section' tool was called, regardless of specific facts like cross_city_move or support_requested. While the policy states that section names do not necessarily indicate requirements, the data shows that 'x' is always added in these scenarios. Other sections like 'y' (Anniversary benefit) are added in some submissions but are not consistently required. Thus, 'x' is the sole required section based on the provided evidence.

## OL07-015

The required sections are determined by the five facts. 'Appointment' (a) and 'Onboarding contact' (b) are always required. 'Training schedule' (c) is required if cohort_training is true. 'Equipment handover' (d) is required if company_equipment is true. 'Relocation support' (e) is required if cross_city_move or support_requested is true. 'Remote access' (f) is required if normally_remote is true. 'Anniversary benefit' (y) is never required based on the policy and examples, as adding it was consistently rejected (reward: 0) despite being in drafts.
