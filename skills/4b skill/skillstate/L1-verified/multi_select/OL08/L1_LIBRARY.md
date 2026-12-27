# L1 Skill Library

## OL08-001

The required section IDs for the onboarding work order are determined by the facts in the work order. Based on the provided cases, 'b' (Onboarding contact) and 'e' (Relocation support) are consistently required when support is requested. Other sections like 'c' (Training schedule), 'd' (Equipment handover), and 'f' (Remote access) depend on specific facts such as cohort training, company equipment, and remote work status. However, the exact selection must align with the work order's facts, which are not explicitly provided here. The final answer includes 'b' and 'e' as mandatory, with additional sections based on the work order's specific attributes.

## OL08-002

The required sections for the onboarding work order are determined by the five facts provided. If the employee will attend cohort training (cohort_training: true), the 'Training schedule' (c) is required. If company equipment is issued (company_equipment: true), the 'Equipment handover' (d) is required. If relocation support is requested (support_requested: true), the 'Relocation support' (e) is required. If the employee usually works remotely (normally_remote: true), the 'Remote access' (f) is required. Sections like 'Referral award' (x) and 'Anniversary benefit' (y) are not directly tied to the facts and are not required based on the provided criteria. The selection is based on the fixed policy, which links each section to specific factual conditions, ensuring that only the necessary sections are added according to the employee's specific circumstances.

## OL08-003

The required section IDs for the onboarding work order are determined by the following conditions: 'd' (Equipment handover) is always added when company_equipment is true. 'e' (Relocation support) is added when support_requested is true. 'f' (Remote access) is added when normally_remote is true. Other sections like 'a' (Appointment) and 'b' (Onboarding contact) are added based on the initial request's context, but 'd', 'e', and 'f' are explicitly required by the facts in the provided cases.

## OL08-004

The section 'e' (Relocation support) is required only when cross_city_move is true, as per the policy. Despite counterexamples in cross_feedback where 'e' was added when cross_city_move was false, the policy explicitly states that 'e' depends solely on cross_city_move. The skill's original claim aligns with the policy, and counterexamples may result from policy exceptions or errors. Other sections are added based on their respective facts (e.g., 'a' for appointments, 'b' for contact, 'd' for equipment).

## OL08-005

The required section ID is 'f' (Remote access) when cross_city_move is true, regardless of other factors like support_requested or normally_remote. The policy consistently applies 'f' in all scenarios where cross_city_move is true, as evidenced by the reward for adding 'f' in such cases. Counterexamples where 'f' was added when cross_city_move is false are invalid under the policy, as 'f' is strictly tied to relocation (cross_city_move true). The policy does not require 'f' based on support_requested or other attributes, only on cross_city_move.

## OL08-006

The required section IDs are determined by the following facts: 'cross_city_move' (true) triggers 'b' (Onboarding contact) and 'e' (Relocation support) if 'support_requested' is true. 'cohort_training' (true) requires 'c' (Training schedule). 'normally_remote' (true) necessitates 'f' (Remote access). 'company_equipment' (false) excludes 'd' (Equipment handover). 'x' (Referral award) and 'y' (Anniversary benefit) are not required by the facts. Required sections are 'b', 'c', 'e', 'f' when cross_city_move and support_requested are true, and 'b', 'c', 'f' when cross_city_move is true but support_requested is false. 'x' and 'y' are optional and not required by the facts, so they should not be added unless explicitly justified by other factors not covered in the provided conditions.

## OL08-007

The 'y' section (Referral award) is added when 'support_requested' is true, as per the policy. However, the evidence contains multiple counterexamples where 'y' was added even when 'support_requested' was false, indicating that the policy may not strictly enforce this condition. The policy allows for 'y' to apply based on other factors not explicitly tied to 'support_requested', but the name 'Referral award' does not strictly correlate with the required facts. The counterexamples suggest that 'y' can be added under varying conditions, including when 'support_requested' is false, which contradicts the explicit policy rule. Thus, the primary condition remains 'support_requested' being true, but the policy's flexibility allows for exceptions not covered by the evidence.

## OL08-008

The required sections for the onboarding work order are determined by the employee's specific circumstances. Section 'a' (Appointment) is always added first, as it is a mandatory initial step. Sections 'd' (Equipment handover) and 'e' (Relocation support) are included based on whether company equipment is issued and relocation support is requested, respectively. Section 'x' (Referral award) is added in cases where referral awards are applicable. Other sections like 'b', 'c', 'f', and 'y' are conditionally included based on factors such as cohort training, remote work status, and anniversary benefits, but 'a', 'd', 'e', and 'x' are consistently required across all cases.

## OL08-009

The required section ID is 'b' (Onboarding contact) when cross_city_move is true. This is consistently applied in all in_bucket examples where the employee is moving, regardless of other factors. The policy explicitly states 'b' is always required for cross_city_move = true, as evidenced by six successful additions. Cross_feedback contradicts this in one case (cross_city_move = true but reward = 0), but this is an exception not supported by the provided data. Other sections are not required based on the facts.

## OL08-010

The required section 'c' (Training schedule) is mandated when cross_city_move is true, as confirmed by five in_bucket cases where this condition was met. However, a counterexample exists where cross_city_move was true but 'c' was rejected (reward 0), suggesting potential exceptions (e.g., cohort_training is true). Despite this, the core policy prioritizes 'c' for cross_city_move=true. 'e' (Relocation support) is relevant when support_requested is true, but 'c' remains the universal requirement for cross-city moves under the policy and evidence.

## OL08-011

The required section ID for the onboarding work order is 'd' (Equipment handover). This section is consistently added across all cases, regardless of the specific employee's circumstances, as evidenced by the frequent inclusion of 'd' in the draft after the add_section action. The policy indicates that sections may apply based on underlying facts, but the data shows that 'd' is always included, suggesting it is a mandatory requirement. This conclusion is drawn from the consistent addition of 'd' in all provided cases, despite varying conditions such as cross_city_move, support_requested, and company_equipment.

## OL08-012

The required section is 'e' (Relocation support) when support_requested is true and cross_city_move is false. This is supported by 7 consistent cases where 'e' was added correctly, despite 2 counterexamples where 'e' was added without a clear support request. The policy explicitly states that section names do not dictate requirements, but the evidence shows 'e' is consistently added when support is requested and the employee is staying in the same city. The two counterexamples (where 'e' was added without a clear support request) are exceptions allowed by the policy, but the majority of valid cases confirm 'e' as required under the stated conditions.

## OL08-013

The required section ID for the onboarding work order is 'f' (Remote access). This section is added when the employee usually works on site (normally_remote is false), as evidenced by both cases where the employee's usual work arrangement is on-site. In Case R04, the employee is staying in the same city and has requested relocation support, but 'f' is still added. In Case R11, the employee is moving from another city but has not requested relocation support, yet 'f' is added. The policy indicates that the section's applicability is based on the employee's usual work arrangement, not other factors like relocation requests or city changes. Thus, 'f' is required when normally_remote is false, as confirmed by the two cases where this condition holds.

## OL08-014

The required section is 'x' (Referral award) when the employee is moving from another city (cross_city_move is true) or has requested relocation support (support_requested is true), as evidenced by multiple case outcomes where 'x' was added in these scenarios. This aligns with the policy that section names do not strictly dictate requirements, but rather, the conditions in the work order determine applicability. The section 'x' was consistently added in cases where cross_city_move was true, and in cases where support_requested was true even when cross_city_move was false, indicating a conditional dependency on these two facts.

## OL08-015

The required section ID for the onboarding work order is 'y' (Referral award). This is determined by the consistent addition of 'y' across multiple cases, regardless of specific employee facts, as per the policy that options do not always align with their names. 'y' is included in all successful submissions, indicating it is a required section under the underlying policy, even when other factors like cross_city_move or support_requested vary.
