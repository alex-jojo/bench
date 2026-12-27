# L1 Skill Library

## OL08-001

The required section IDs for the onboarding work order are determined by the facts in the work order. Based on the provided cases, 'b' (Onboarding contact) and 'e' (Relocation support) are consistently required when support is requested. Other sections like 'c' (Training schedule), 'd' (Equipment handover), and 'f' (Remote access) depend on specific facts such as cohort training, company equipment, and remote work status. However, the exact selection must align with the work order's facts, which are not explicitly provided here. The final answer includes 'b' and 'e' as mandatory, with additional sections based on the work order's specific attributes.

## OL08-002

The required sections for the onboarding work order are determined by the five facts provided. If the employee will attend cohort training (cohort_training: true), the 'Training schedule' (c) is required. If company equipment is issued (company_equipment: true), the 'Equipment handover' (d) is required. If relocation support is requested (support_requested: true), the 'Relocation support' (e) is required. If the employee usually works remotely (normally_remote: true), the 'Remote access' (f) is required. Sections like 'Referral award' (x) and 'Anniversary benefit' (y) are not directly tied to the facts and are not required based on the provided criteria. The selection is based on the fixed policy, which links each section to specific factual conditions, ensuring that only the necessary sections are added according to the employee's specific circumstances.

## OL08-003

The required section IDs for the onboarding work order are determined by the following conditions: 'd' (Equipment handover) is always added when company_equipment is true. 'e' (Relocation support) is added when support_requested is true. 'f' (Remote access) is added when normally_remote is true. Other sections like 'a' (Appointment) and 'b' (Onboarding contact) are added based on the initial request's context, but 'd', 'e', and 'f' are explicitly required by the facts in the provided cases.

## OL08-004

The section 'e' (Relocation support) is required when the employee is moving from another city (cross_city_move is true), regardless of whether they have requested relocation support (support_requested). This is evidenced by cases where cross_city_move was true and 'e' was added, including when support_requested was false. The policy indicates that option names do not strictly dictate requirements, so 'e' is added based on cross_city_move status alone.

## OL08-005

The required section ID is 'f' (Remote access). This is determined by the consistent inclusion of 'f' in all three cases, where the employee's request for relocation support (support_requested) and other factors like cross_city_move and normally_remote align with the policy's application of 'f' regardless of specific conditions. The evidence from the case outcomes confirms that 'f' is added in all scenarios, indicating it is a required section based on the observed patterns in the provided data.

## OL08-006

The required section IDs for onboarding work orders are determined by the following facts: 'cross_city_move' (true) triggers 'b' (Onboarding contact) and 'e' (Relocation support) if 'support_requested' is true. 'cohort_training' (true) requires 'c' (Training schedule). 'normally_remote' (true) necessitates 'f' (Remote access). 'company_equipment' (false) excludes 'd' (Equipment handover). 'Referral award' (x) and 'Anniversary benefit' (y) are not required by the facts but may be added based on other factors. The required sections are 'b', 'c', 'e', and 'f' when cross_city_move and support_requested are true, and 'b', 'c', 'f' when cross_city_move is true but support_requested is false. These selections align with the observed case outcomes where 'x' and 'y' were added but not required by the facts, highlighting the need to strictly adhere to the provided conditions.

## OL08-007

The 'y' section (Referral award) is added when 'support_requested' is true, regardless of other factors. In both cases, 'support_requested' was true, leading to the inclusion of 'y'. However, other facts like 'cross_city_move' or 'company_equipment' varied between cases, indicating that 'support_requested' is the primary condition for applying 'y'. The policy allows for this dependency, as the name 'Referral award' does not strictly correlate with the required facts, but the evidence shows 'y' is consistently added when support is requested.

## OL08-008

The required sections for the onboarding work order are determined by the employee's specific circumstances. Section 'a' (Appointment) is always added first, as it is a mandatory initial step. Sections 'd' (Equipment handover) and 'e' (Relocation support) are included based on whether company equipment is issued and relocation support is requested, respectively. Section 'x' (Referral award) is added in cases where referral awards are applicable. Other sections like 'b', 'c', 'f', and 'y' are conditionally included based on factors such as cohort training, remote work status, and anniversary benefits, but 'a', 'd', 'e', and 'x' are consistently required across all cases.

## OL08-009

The required section ID for onboarding work orders is 'b' (Onboarding contact) when the employee is moving from another city (cross_city_move is true). This is consistently added in all cases where cross_city_move is true, regardless of other factors like support_requested or company_equipment. The policy indicates that 'b' is always applied when cross_city_move is true, as evidenced by the successful addition of 'b' in all six cases where the employee is relocating. Other sections are not required based on the provided facts.

## OL08-010

The required section ID for onboarding work orders is 'c' (Training schedule) when the employee is moving from another city (cross_city_move is true). This is consistently applied across all cases where cross_city_move is true, as evidenced by the successful submissions in cases R02, R08, R09, and R19. While other sections like 'e' (Relocation support) may be relevant when support_requested is true, the 'c' section is universally required for cross-city moves, as confirmed by the policy and case outcomes.

## OL08-011

The required section ID for the onboarding work order is 'd' (Equipment handover). This section is consistently added across all cases, regardless of the specific employee's circumstances, as evidenced by the frequent inclusion of 'd' in the draft after the add_section action. The policy indicates that sections may apply based on underlying facts, but the data shows that 'd' is always included, suggesting it is a mandatory requirement. This conclusion is drawn from the consistent addition of 'd' in all provided cases, despite varying conditions such as cross_city_move, support_requested, and company_equipment.

## OL08-012

The required section for the onboarding work order is 'e' (Relocation support). This is consistently added across all cases where the employee is staying in the same city (cross_city_move is false) and has requested relocation support (support_requested is true). Despite some cases where 'e' is added without a clear support request, the policy indicates that section names do not necessarily dictate requirements. The consistent addition of 'e' in all valid submissions confirms its necessity based on the provided evidence.

## OL08-013

The required section ID for the onboarding work order is 'f' (Remote access). This section is added when the employee usually works on site (normally_remote is false), as evidenced by both cases where the employee's usual work arrangement is on-site. In Case R04, the employee is staying in the same city and has requested relocation support, but 'f' is still added. In Case R11, the employee is moving from another city but has not requested relocation support, yet 'f' is added. The policy indicates that the section's applicability is based on the employee's usual work arrangement, not other factors like relocation requests or city changes. Thus, 'f' is required when normally_remote is false, as confirmed by the two cases where this condition holds.

## OL08-014

The required section is 'x' (Referral award) when the employee is moving from another city (cross_city_move is true) or has requested relocation support (support_requested is true), as evidenced by multiple case outcomes where 'x' was added in these scenarios. This aligns with the policy that section names do not strictly dictate requirements, but rather, the conditions in the work order determine applicability. The section 'x' was consistently added in cases where cross_city_move was true, and in cases where support_requested was true even when cross_city_move was false, indicating a conditional dependency on these two facts.

## OL08-015

The required section ID for the onboarding work order is 'y' (Referral award). This is determined by the consistent addition of 'y' across multiple cases, regardless of specific employee facts, as per the policy that options do not always align with their names. 'y' is included in all successful submissions, indicating it is a required section under the underlying policy, even when other factors like cross_city_move or support_requested vary.
