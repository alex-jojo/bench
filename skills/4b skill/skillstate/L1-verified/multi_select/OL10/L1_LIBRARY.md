# L1 Skill Library

## OL10-001

The required sections are 'b' (Onboarding contact), 'e' (Relocation support), 'f' (Remote access), and 'd' (Equipment handover). 'b' is added when both cross_city_move and company_equipment are true. 'e' applies when support_requested is true. 'f' is required when normally_remote is true. 'd' is needed when company_equipment is true. 'c', 'x', and 'y' are not required based on the facts. The policy explicitly mandates 'b' only under the dual condition of cross_city_move and company_equipment, with no exceptions.

## OL10-002

The required sections are determined by the following facts: 'Appointment' (a) is always added. 'Training schedule' (c) is added when cross_city_move is true. 'Relocation support' (e) is added when support_requested is true. 'Remote access' (f) is added when normally_remote is true. 'Equipment handover' (d) is added when company_equipment is false. 'Referral award' (x) and 'Anniversary benefit' (y) are always added. These patterns are derived from the provided examples, where sections are selected based on specific fact conditions, with 'a', 'x', and 'y' consistently included regardless of other attributes. The rule for 'c' was corrected based on counterexamples showing it is added when cross_city_move is true, not cohort_training.

## OL10-003

The section 'd' (Equipment handover) is required when the employee is moving from another city (cross_city_move is true) or when the company issues equipment (company_equipment is true). This is based on observed cases where 'd' was added in scenarios with either of these conditions, aligning with the policy that sections apply based on fact-driven criteria rather than named attributes. In all three cases, 'd' was included when cross_city_move or company_equipment was true, indicating a direct correlation between these facts and the addition of 'd'.

## OL10-004

The L1 skill requires adding 'e' (Relocation support) when cross_city_move is true or support_requested is true. 'c' (Training schedule) is added when cohort_training is true. 'd' (Equipment handover) is added when company_equipment is true. 'f' (Remote access) is added when normally_remote is true. 'a' (Appointment) is added when the start date is present, even though it's not a fact, as per observed examples. 'x' and 'y' are not required based on the given facts. The skill is contradicted by two counterexamples where 'e' was added when both cross_city_move and support_requested were false, indicating the policy may require 'e' only when cross_city_move is true, not when support_requested is true. However, the skill as described aligns with the initial examples, but the cross_feedback shows inconsistencies, leaving the exact conditions uncertain.

## OL10-005

The required sections are determined by the following facts: if support_requested is true, add 'e' (Relocation support); if company_equipment is true, add 'd' (Equipment handover); if cohort_training is true, add 'c' (Training schedule); if normally_remote is true, add 'f' (Remote access); and if cross_city_move is true, add 'a' (Appointment) and 'b' (Onboarding contact). In both cases, 'e', 'd', 'c', and 'f' are consistently added, while 'a' and 'b' are included when cross_city_move is true. The selection is based on the provided facts and the observed patterns in the catalog entries.

## OL10-006

The required section IDs are determined by fixed and conditional rules. 'a' (Appointment) and 'x' (Referral award) are always included. 'b' (Onboarding contact) is added only when cross_city_move is true. 'c' (Training schedule) is required only if cohort_training is true. 'e' (Relocation support) is added only if support_requested is true. 'f' (Remote access) is included only if normally_remote is true. These rules align with observed patterns, though some edge cases (e.g., 'd' and 'y' in counterexamples) are not explicitly covered by the policy. The skill ensures 'x' is always added, while other sections are conditionally applied based on the provided facts.

## OL10-007

The L1 skill requires selecting sections based on fixed policies and facts. 'a' (Appointment) is consistently required across all examples, as confirmed by rewards and feedback. 'y' (Anniversary benefit) is not always required, as evidenced by cases where it was added without explicit anniversary conditions in the request. 'd' (Equipment handover) and 'e' (Relocation support) depend on company_equipment and support_requested, respectively. 'b' (Onboarding contact) and 'f' (Remote access) are context-dependent. The final draft must include 'a' as mandatory, with 'y' added only if the request includes an anniversary. 'x' (Referral award) is not always added, as shown by counterexamples. 'c' (Training schedule) is not always required, as evidenced by cases where it was omitted.

## OL10-008

The onboarding work order requires selecting sections based on the employee's specific circumstances. The 'Appointment' (a) is always added as a mandatory step. 'Training schedule' (c) is added when cohort_training is true. 'Equipment handover' (d) is added when company_equipment is true. 'Relocation support' (e) is added when support_requested is true. 'Remote access' (f) is added when normally_remote is true. Additional sections like 'Referral award' (x) and 'Anniversary benefit' (y) are added based on other factors, but their inclusion depends on the specific case details and policies not strictly tied to the listed facts.

## OL10-009

The required section ID is 'b' (Onboarding contact) in all cases where the task was completed, as evidenced by the consistent addition in in_bucket examples. However, the cross_feedback reveals a counterexample where adding 'b' resulted in a reward of 0, contradicting the policy's assertion of universal requirement. This suggests 'b' is not always required, but it remains the most consistently added section. Other sections like 'e' (Relocation support) depend on 'support_requested', 'd' (Equipment handover) on 'company_equipment', and 'c' (Training schedule) on 'cohort_training'. 'f' (Remote access) depends on 'normally_remote'. 'x' and 'y' are not required based on evidence. 'b' is the only section universally added, but its requirement is uncertain due to the counterexample.

## OL10-010

The required section 'c' (Training schedule) is added when the employee is staying in the same city (cross_city_move: false), has requested relocation support (support_requested: true), works remotely (normally_remote: true), and receives company equipment (company_equipment: true). 'e' (Relocation support) is added when support is requested. 'd' (Equipment handover) is added when company equipment is issued. 'f' (Remote access) is added when the employee usually works remotely. 'a' (Appointment) and 'b' (Onboarding contact) are not explicitly required by the facts. The policy allows exceptions, but the given facts align with the criteria for 'c', 'e', 'd', and 'f'.

## OL10-011

The required sections for the onboarding work order are **a (Appointment)** and **d (Equipment handover)**, which are consistently added in all cases. Additionally, **x (Referral award)** is required when the employee has requested relocation support (support_requested = true), as seen in cases where this condition is met. These sections are selected based on the provided facts, with **a** always included and **d** added when company_equipment is false. The policy indicates that section selection depends on the facts, not just the option names, and the evidence from case outcomes confirms these patterns.

## OL10-012

The section 'e' (Relocation support) is required when cross_city_move is false, company_equipment is true, and support_requested is false, based on observed cases where these conditions were met. The policy states that section application depends on provided facts, not section names. A counterexample exists where cross_city_move is false, company_equipment is true, and support_requested is true, but 'e' was not added (reward 0), suggesting the condition depends on all three facts. However, the policy allows unobserved cases to remain open, so the applicable condition is cross_city_move false, company_equipment true, and support_requested false.

## OL10-013

The required sections are 'a' (Appointment), 'b' (Onboarding contact), and 'f' (Remote access). 'f' is required when support_requested is true, as per the policy. 'a' and 'b' are consistently added across all scenarios. 'e' (Relocation support) is not required in observed cases, even when support is requested. 'f' is required for support_requested, but in one cross-feedback case, it was rejected when the employee was normally_remote (true), indicating an unobserved condition. The policy mandates 'f' for support_requested, but the system may reject it if other factors (like normally_remote) are present, which remains uncertain.

## OL10-014

The required section ID for the onboarding work order is 'x' (Referral award). This section is consistently added in all cases, regardless of the employee's specific circumstances, as evidenced by the frequent inclusion of 'x' in successful submissions. While the policy does not explicitly tie 'x' to any specific fact, the data shows that it is always added, indicating a fixed requirement. Other sections (e.g., 'a', 'd', 'e', 'f') are conditionally added based on the employee's attributes, but 'x' is universally required.

## OL10-015

The section 'y' (Referral award) is added in 8 out of 14 cases. It is consistently included when the employee is moving from another city (cross_city_move: true) and has requested relocation support (support_requested: true), but also in cases where the employee is moving from another city and has not requested support, or is staying in the same city but has requested support. The addition of 'y' appears to be a general policy that applies across varying combinations of the facts, with no strict dependency on a single condition. The section is always added when the employee is moving from another city and has requested support, and in some cases where the employee is moving from another city without requesting support. This pattern suggests that 'y' is a required section in scenarios involving cross-city moves, particularly when relocation support is requested, but its inclusion is not strictly tied to any single fact.
