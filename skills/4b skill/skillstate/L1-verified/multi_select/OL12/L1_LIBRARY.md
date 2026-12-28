# L1 Skill Library

## OL12-001

The required sections for onboarding work orders are determined by the employee's specific circumstances. 'Onboarding contact' (b) is always required, as it is added in both cases. 'Equipment handover' (d) is required when company equipment is issued. 'Relocation support' (e) is added in both cases, despite varying factors like cross-city moves or support requests. 'Referral award' (x) and 'Anniversary benefit' (y) are consistently included. 'Appointment' (a) is always required. 'Remote access' (f) is added when the employee usually works on-site (normally_remote is false). The sections 'a', 'b', 'd', 'e', 'x', and 'y' are universally required, while 'f' is conditionally added based on work location.

## OL12-002

The required sections are 'a' (Appointment), 'c' (Training schedule), 'x' (Referral award), and 'y' (Anniversary benefit), always included per policy. 'f' (Remote access) is added when normally_remote is true. 'd' (Equipment handover) is added when company_equipment is true and cross_city_move is false. 'b' (Onboarding contact) is added when cross_city_move is true. 'e' (Relocation support) is added when support_requested is false. 'c' is always included, reflecting the policy's flexibility in associating training schedules with onboarding needs regardless of cohort_training status. All cases consistently include 'a', 'c', 'x', and 'y', with variations in other sections based on the employee's specific circumstances.

## OL12-003

The required section for the onboarding work order is 'd' (Equipment handover). This is evidenced by three cases where 'd' was added regardless of varying facts. In all three scenarios, the section was included in the draft after the action, indicating it is consistently required. The policy suggests that 'd' is always applied, even when company_equipment is false (as in case R09), implying the section is a fixed requirement. The evidence from case outcomes confirms 'd' is added in all three cases, making it the mandatory section ID.

## OL12-004

The required section IDs for the onboarding work order are determined by the facts provided. 'e' (Relocation support) is always added when 'support_requested' is true, as seen in both cases where relocation support was requested. 'a' (Appointment) is consistently added in all scenarios, indicating it is a mandatory section. Other sections like 'c' (Training schedule) and 'd' (Equipment handover) are conditionally added based on specific facts, but 'e' and 'a' are universally required. Thus, the required sections are 'a' and 'e'.

## OL12-005

The required section ID is 'f' (Remote access). This is determined by the policy that 'f' applies when the employee usually works remotely (normally_remote is true) or has requested relocation support (support_requested is true). In both cases analyzed, 'f' was added when either of these conditions were met, as evidenced by the case outcomes where 'f' was included in the draft for both scenarios. The policy does not require 'f' based on the name alone, but the evidence from the catalog entries and case outcomes confirms its application under these specific conditions.

## OL12-006

The required section IDs for the onboarding work order are determined by the employee's attributes: moving from another city (cross_city_move: true), not requesting relocation support (support_requested: false), attending cohort training (cohort_training: true), receiving company equipment (company_equipment: true), and working remotely (normally_remote: true in one case, on-site in another). Sections 'a' (Appointment), 'b' (Onboarding contact), 'd' (Equipment handover), 'e' (Relocation support), 'f' (Remote access), and 'x' (Referral award) are consistently added across both cases, though 'y' (Anniversary benefit) is not required. The policy allows 'x' based on the employee's training participation, while 'e' is included despite the lack of relocation support request, indicating that section inclusion depends on the underlying policy rather than direct attribute matching.

## OL12-007

The required sections are determined by the five facts. 'b' (Onboarding contact) applies when cross_city_move is false. 'c' (Training schedule) applies when cohort_training is true. 'd' (Equipment handover) applies when company_equipment is true. 'e' (Relocation support) applies when support_requested is true. 'f' (Remote access) applies when normally_remote is true. 'y' (Anniversary benefit) is not required based on the evidence. 'a' (Appointment) and 'x' (Referral award) are untested and not required. The final draft must include exactly 'b', 'c', 'd', 'e', 'f' when their respective facts are true.

## OL12-008

The required section IDs are determined by the employee's specific circumstances. 'Appointment' (a) is always required as it is a foundational onboarding step. 'Relocation support' (e) is added when the employee has requested relocation support (support_requested: true). 'Remote access' (f) is included if the employee usually works remotely (normally_remote: true). 'Equipment handover' (d) is required when company equipment is issued (company_equipment: true). 'Training schedule' (c) is added if the employee attends cohort training (cohort_training: true). Sections like 'Referral award' (x) and 'Anniversary benefit' (y) are not directly tied to the provided facts and are included based on additional, unspecified criteria.

## OL12-009

The required section ID for the onboarding work order is 'b' (Onboarding contact), as it is consistently added in all cases. Additional sections like 'e' (Relocation support) are included when the employee is moving from another city (cross_city_move: true), regardless of whether relocation support is requested. Other sections such as 'c' (Training schedule) are added based on cohort training attendance, but their inclusion is not universally mandated. The section 'b' is always required, while other sections depend on specific conditions outlined in the work order's facts.

## OL12-010

The required section IDs are determined by the employee's circumstances. 'a' (Appointment) is always added. 'c' (Training schedule) is added when cohort_training is false. 'e' (Relocation support) is added when cross_city_move is true, regardless of support_requested. 'x' (Referral award) and 'y' (Anniversary benefit) are added only when cross_city_move and support_requested are both true. 'f' (Remote access) is added when normally_remote is true. These selections align with the policy and observed patterns, ensuring accuracy based on the provided facts.

## OL12-011

In the given cases, the section 'd' (Equipment handover) was consistently added in both scenarios, regardless of the employee's city movement status or relocation support requests. While 'd' was added in both cases, other sections like 'e' (Relocation support) and 'x' (Referral award) were added conditionally based on specific factors, though the exact dependencies are not fully clear from the data. The 'a' (Onboarding contact) was always included, and additional sections like 'f' (Remote access) and 'y' (Anniversary benefit) were added in one case but not the other, suggesting varied application based on individual circumstances. The policy indicates that sections apply based on facts, but the observed outcomes highlight that some sections may be added irrespective of direct factual matches, requiring further clarification on the underlying criteria.

## OL12-012

The required section is 'e' (Relocation support) when the employee is moving from another city (cross_city_move: true) and has not requested relocation support (support_requested: false). This is evidenced by multiple cases where these conditions were met, and 'e' was added to the draft. However, the policy indicates that section application depends on facts, not submission outcomes, so 'e' is required in these scenarios regardless of subsequent submission success or failure.

## OL12-013

The required section IDs are determined by the employee's circumstances. 'a' (Appointment) is always required. 'b' (Onboarding contact) is required when normally_remote = false. 'd' (Equipment handover) is required when company_equipment = true. 'e' (Relocation support) is required when support_requested = false. 'c' (Training schedule) is required when cohort_training = true. 'f' (Remote access) is required only when cross_city_move = true and normally_remote = false. These conditions align with the policy and counterexamples, ensuring accuracy.

## OL12-014

The required section ID is 'x' (Referral award) when the employee has requested relocation support (support_requested is true). This is evidenced by multiple case outcomes where 'x' was added in scenarios with support_requested, such as cases R01, R02, R03, R07, R08, R11, R13, R14, R15, and R17. The policy indicates that 'x' is added based on the presence of support_requested, as seen in the consistent inclusion of 'x' in these cases. Other sections like 'a' (Appointment) are added in all cases, but the task specifically requires selecting 'x' when support is requested.

## OL12-015

The 'y' section (Referral award) is required in all valid cases, as evidenced by its consistent inclusion in 10/13 scenarios despite varying conditions. While a counterexample exists where 'y' was rejected (R06), the policy explicitly states it applies independently of specific facts. The overwhelming pattern indicates 'y' is a fixed policy requirement, not conditional on any fact. Other sections (e.g., 'a' for Appointment) are always added as a base requirement, while 'e' (Relocation support) is added when support_requested is true. 'd' (Equipment handover) is added when company_equipment is true. 'c' (Training schedule) is added when cohort_training is true. 'f' (Remote access) is added when normally_remote is true. 'x' (Referral award) is always added, but the counterexample suggests exceptions may exist under untestable policy patterns.
