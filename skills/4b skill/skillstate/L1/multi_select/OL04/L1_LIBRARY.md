# L1 Skill Library

## OL04-001

The required section IDs for the onboarding work order are determined by the employee's specific circumstances. Sections 'a' (Appointment), 'b' (Onboarding contact), 'd' (Equipment handover), 'x' (Referral award), and 'y' (Anniversary benefit) are consistently added across all cases. 'e' (Relocation support) is included only when the employee is moving from another city (cross_city_move: true), and 'c' (Training schedule) is added when cohort_training is true. However, the core required sections that apply universally based on the provided facts and case outcomes are a, b, d, x, and y. These sections are always added, regardless of additional factors, as evidenced by their presence in both case scenarios.

## OL04-002

The task requires selecting section IDs based on the provided facts. Sections are added when their corresponding conditions are met. For example, 'e' (Relocation support) is added if the employee is moving from another city (cross_city_move is true), 'd' (Equipment handover) if company equipment is issued, 'f' (Remote access) if the employee usually works remotely, 'c' (Training schedule) if cohort training is required, and 'x' (Referral award) and 'y' (Anniversary benefit) are always added. The sections 'a' (Appointment) and 'b' (Onboarding contact) are always included. Based on the case outcomes, the required sections are a, b, c, d, e, x, y.

## OL04-003

The required section IDs for onboarding work orders are determined by the employee's specific circumstances. When the employee is moving from another city (cross_city_move: true) and has requested relocation support (support_requested: true), the 'Relocation support' (e) section is required. If the employee will attend cohort training (cohort_training: true), the 'Training schedule' (c) section is necessary. Additionally, if the company issues equipment (company_equipment: true), the 'Equipment handover' (d) section is required. These sections are selected based on the provided facts, not on the outcome of previous actions or case-specific additions. The 'Referral award' (x) and 'Anniversary benefit' (y) are not required in this context, as they are not directly tied to the given facts. The 'Onboarding contact' (b) is not explicitly required by the facts, though it may be part of the onboarding process. The final selection includes d, e, and c for the given conditions.

## OL04-004

The required section ID is 'e' (Relocation support), which applies when the employee has requested relocation support (support_requested is true). This is evidenced by three cases where 'e' was added in scenarios involving relocation support requests, regardless of other factors like city movement or remote work status. The policy allows 'e' to be selected based on the explicit 'support_requested' fact, even if other conditions vary. The section is always added when this fact is true, as seen in all three cases, and is not dependent on other attributes like cohort training or equipment issuance.

## OL04-005

The required section IDs are determined by the five facts provided in the work order. Section 'a' (Appointment) is always required. Section 'd' (Equipment handover) is added when company_equipment is true. Section 'e' (Relocation support) is added when cross_city_move is true or support_requested is true. Section 'f' (Remote access) is added when normally_remote is true. Section 'c' (Training schedule) is added when cohort_training is true. These selections are based on the facts and the observed patterns in the cases, where 'a' is consistently included, and other sections are added according to their respective conditions.

## OL04-006

The Referral award (x) is added in both cases, as evidenced by the successful addition in R02 and R19. In R02, the employee requested relocation support and received company equipment, while in R19, the employee moved from another city but did not request support. Despite differing facts, 'x' was accepted in both scenarios, indicating it is a required section under the company's policy. The policy allows 'x' to apply independently of specific facts, as demonstrated by the accepted additions in both cases.

## OL04-007

The section 'y' (Anniversary benefit) is selected when the employee has requested relocation support (support_requested is true). This is observed in both cases where 'y' was added despite varying other conditions, indicating that 'y' is consistently applied when support_requested is true, regardless of other factors like company_equipment or cross_city_move. However, 'e' (Relocation support) is added in one case but not the other, suggesting that its inclusion depends on additional context not explicitly tied to the provided facts, as per the policy that option names do not necessarily indicate required conditions.

## OL04-008

The required section IDs for the onboarding work order are determined by the employee's specific circumstances. Section 'a' (Appointment) is consistently added in all cases where the action is taken, as it is a mandatory step. Additional sections are selected based on the employee's requested relocation support (e.g., 'e' for Relocation support), company equipment issuance (d for Equipment handover), and other factors like normally remote work (f for Remote access) or cross-city moves. Sections like 'x' (Referral award) and 'y' (Anniversary benefit) are added when relocation support is requested. However, the exact selection depends on the combination of facts provided in each case, with 'a' always being included.

## OL04-009

The required section IDs for onboarding are determined by the employee's specific circumstances. Section 'b' (Onboarding contact) is always required because the employee is moving from another city (cross_city_move: true). Section 'c' (Training schedule) is required as the employee attends cohort training (cohort_training: true). Additional sections like 'd' (Equipment handover), 'e' (Relocation support), and 'f' (Remote access) are added based on company_equipment, support_requested, and normally_remote, but 'b' and 'c' are consistently required across all cases.

## OL04-010

The required section IDs for the onboarding work order are determined by the five facts provided in the work order. If the employee has requested relocation support (support_requested: true), the 'Relocation support' (e) section is required. If they usually work remotely (normally_remote: true), the 'Remote access' (f) section is required. If company equipment is issued (company_equipment: true), the 'Equipment handover' (d) section is required. If cohort training is attended (cohort_training: true), the 'Training schedule' (c) section is required. The 'Referral award' (x) and 'Anniversary benefit' (y) sections are not directly tied to the facts and are not required based on the provided policy. The correct sections are selected based on the specific values of these facts in the work order.

## OL04-011

The required section for the onboarding work order is 'd' (Equipment handover). This section is consistently added in all successful submissions across the provided cases, indicating it is a mandatory part of the onboarding process. The inclusion of 'd' is not strictly tied to specific facts like company_equipment or cross_city_move, as evidenced by cases where these factors vary but 'd' remains required. The policy suggests that 'd' is always applied, regardless of individual employee circumstances, based on the observed success of submissions that include it.

## OL04-012

The required section for onboarding work orders is 'e' (Relocation support). This is determined by the fact that the employee has not requested relocation support (support_requested is false), which triggers the inclusion of 'e' regardless of other factors like cross_city_move. Across multiple cases, 'e' is added when support_requested is false, aligning with the policy that section names do not strictly dictate requirements but are based on factual conditions. The section is consistently selected in scenarios where relocation support is not requested, even when other factors vary.

## OL04-013

The required section ID is 'f' (Remote access). This is determined by the consistent addition of 'f' in all three cases where company_equipment is true. Despite varying conditions such as cross_city_move and support_requested, the policy allows 'f' to be applied when company_equipment is true, as evidenced by the successful addition of 'f' in all three cases. The policy emphasizes that option names do not strictly indicate requirements, and the evidence from the cases confirms that 'f' is required when company_equipment is true.

## OL04-014

The required section for onboarding work orders is 'x' (Referral award), which is added when the employee has requested relocation support. This is evidenced by multiple case outcomes where 'x' was included in the draft after the employee requested relocation support. The policy indicates that 'x' applies based on the 'support_requested' fact, and in all cases where 'support_requested' was true, 'x' was added. However, the policy also notes that option names do not necessarily indicate requirement, but the consistent inclusion of 'x' in scenarios with 'support_requested' aligns with the observed data.

## OL04-015

The required section for the onboarding work order is 'y' (Referral award). This section is consistently added across all cases where the draft includes it, regardless of the specific employee details. The policy indicates that sections apply based on the provided facts, but the name 'Referral award' does not directly correlate with the facts. In all observed cases, 'y' was included in the draft after the add_section action, and the submission was successful in multiple instances, confirming its necessity. The section is added irrespective of the employee's relocation status, remote work preferences, or equipment allocation, as evidenced by cases where 'y' was included even when support was not requested or equipment was not issued. Therefore, 'y' is the required section for the task.
