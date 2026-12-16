# L1 Skill Library

## OL06-001

The L1 skill involves adding the 'Onboarding contact' section (ID 'b') as an initial step, which is consistently rewarded (reward=0) across all cases. However, task_success remains false, indicating that additional sections are required. The required sections depend on specific conditions: 'Training schedule' (c) is added when cohort_training is true, 'Relocation support' (e) when support_requested is true, and 'Equipment handover' (d) when company_equipment is true. Despite these patterns, the exact combination of required sections across all cases remains unresolved, as task_success is not achieved, suggesting missing or incorrect section selections based on the observed facts.

## OL06-002

The L1 skill involves adding the 'Training schedule' (section c) when the employee attends cohort training, which is consistently required across all cases. However, the task success was not achieved, indicating additional sections may be necessary. Observations show that 'Relocation support' (e) is added when support_requested is true, and 'Equipment handover' (d) is added when company_equipment is true. The pattern indicates that sections depend on specific facts: 'c' is always required for cohort_training, while 'e' and 'd' are conditionally added based on support_requested and company_equipment, respectively. The initial action of adding 'c' was rewarded, but the final submission included other sections, suggesting the required set depends on multiple factors not fully captured by the initial steps.

## OL06-003

The L1 skill involves selecting required sections based on specific employee attributes. Section 'd' (Equipment handover) is always required when company_equipment is true, as both cases had this flag set. Section 'e' (Relocation support) is required only when cross_city_move is true (R16) or support_requested is true (neither case). Section 'c' (Training schedule) applies when cohort_training is true (R16). Section 'f' (Remote access) is needed if normally_remote is true (R13). Sections 'a' (Appointment) and 'b' (Onboarding contact) are consistently included. However, adding unnecessary sections like 'e' in R13 or 'f' in R16 led to submission failures, indicating that sections depend strictly on their defined conditions. The observed patterns show that each section's inclusion is tied to specific facts, with no overlaps beyond their defined dependencies.

## OL06-004

The L1 skill involves adding the 'Relocation support' section (ID 'e') when the employee has requested relocation support (support_requested = true), as observed in both cases R01 and R14. However, the task_success remained false in both instances, indicating that additional sections (e.g., 'f', 'x', 'y') were also required, even though their inclusion was not directly tied to the relocation support request. The policy emphasizes that section requirements depend on multiple facts, and while 'e' is conditionally required based on support_requested, other sections may be necessary regardless of individual attributes. The reward for adding 'e' was zero in both cases, suggesting that its inclusion alone does not guarantee task success, and further analysis of other factors (e.g., remote work status or equipment issuance) may be needed to determine the complete set of required sections.

## OL06-005

When support_requested is true (both cases), the 'e' (Relocation support) section should be required. However, in both instances, 'e' was not added to the draft, leading to task failure. Additionally, when normally_remote is true (both cases), 'f' (Remote access) is added, which was correctly included. The initial sections 'a' (Appointment), 'b' (Onboarding contact), 'c' (Training schedule), and 'd' (Equipment handover) are consistently added. The incorrect omission of 'e' despite its necessity (due to support_requested being true) resulted in task_success being false, indicating that the policy requires 'e' in such scenarios. The addition of 'f' aligns with the normally_remote condition, but the absence of 'e' highlights a critical oversight in the selection process.

## OL06-006

In the onboarding task for Office Coordinators (cases R08 and R13), adding the 'Referral award' section (ID x) was consistently attempted despite varying conditions: R08 involved relocation support requested but no company equipment, while R13 had no relocation support but company equipment issued. Both cases added section x, yet task success remained false, indicating that x may not be a required section under these policies. The draft included sections a, b, c, d, and f in R08 (with x added) and a, b, c, d, e in R13 (with x added), but neither met the required criteria, suggesting dependencies on other facts like cross-city move or training attendance were unaddressed. The reward structure (0 points) and submission outcomes confirm the sections added were not sufficient to complete the task.

## OL06-007

In the onboarding task, adding section 'y' (Anniversary benefit) was attempted in both cases (R06 and R16) but did not contribute to task success. Despite cross-city moves and cohort training being required, 'y' was not mandated by the policy, as evidenced by the false task_success outcome after its inclusion. The action highlights that sections must align with specific facts (e.g., 'e' for relocation support when support_requested is false) rather than generic attributes like 'anniversary' benefits, which were added unnecessarily in both cases.

## OL06-008

The required sections for the onboarding work order depend on the employee's specific circumstances. Section 'a' (Appointment) is always added. Section 'c' (Training schedule) is required if the employee attends cohort training. Section 'e' (Relocation support) is needed when the employee is moving from another city and has requested relocation support. Section 'd' (Equipment handover) is added if the company provides equipment. Section 'f' (Remote access) is included if the employee usually works remotely. Other sections like 'x' (Referral award) and 'y' (Anniversary benefit) may be added based on additional factors not strictly tied to the listed facts, but their inclusion varies across cases. The successful submissions consistently include 'a' and conditionally add other sections based on the specified facts.

## OL06-009

The required sections for the onboarding work order include 'b' (Onboarding contact) as a mandatory section. Additional sections are conditionally required based on the employee's circumstances: 'e' (Relocation support) is needed when the employee is moving from another city (cross_city_move=true) and has requested relocation support (support_requested=true). 'f' (Remote access) is required if the employee usually works remotely (normally_remote=true). 'd' (Equipment handover) is necessary when the company will issue equipment (company_equipment=true). These selections are determined by the specific facts provided in the work order, ensuring alignment with the company's policy on section applicability.

## OL06-010

The L1 skill for this bucket involves adding the 'Training schedule' (c) section when the employee attends cohort training. The 'Relocation support' (e) section is required if the employee has requested relocation support. 'Equipment handover' (d) is necessary when the company issues equipment. 'Appointment' (a) is always included. 'Remote access' (f) is added if the employee usually works remotely. These sections are selected based on the employee's specific conditions, ensuring all required documentation is included for onboarding.

## OL06-011

The L1 skill for this bucket involves adding the 'Equipment handover' section (ID 'd') whenever the employee is moving from another city (cross_city_move is true) and has requested relocation support (support_requested is true). This section is consistently added across multiple cases, indicating its necessity when these conditions are met. Additionally, the 'Relocation support' section (ID 'e') is required when support_requested is true, and 'Training schedule' (ID 'c') is needed if cohort_training is true. However, based on the observed patterns, 'd' is the primary section added in all cases where cross_city_move and support_requested are true, aligning with the policy that sections depend on one or two facts.

## OL06-012

The 'Relocation support' section (ID 'e') is required when the employee is moving from another city (cross_city_move is true), regardless of whether they requested relocation support (support_requested). This is evidenced by multiple cases where cross_city_move was true and 'e' was added, while cases with cross_city_move false did not include 'e' in the draft. The policy indicates that the name of the section does not directly determine requirement, but the observed pattern shows that cross_city_move being true consistently triggers the inclusion of 'e'.

## OL06-013

The L1 skill for this bucket is to consistently add the 'f' (Remote access) section in all onboarding work orders, as it is rewarded in every case where the action is taken. This section is required regardless of other factors, as evidenced by its inclusion in all successful steps. Other sections like 'e' (Relocation support) or 'x' (Referral award) are conditionally added based on specific facts (e.g., cross_city_move or support_requested), but 'f' is universally required. The pattern shows that 'f' is always added, while other sections depend on varying conditions across the cases.

## OL06-014

The L1 skill for this bucket is to add the 'Referral award' section (ID 'x') when the employee has requested relocation support (support_requested: true) or is moving from another city (cross_city_move: true). This pattern is observed across multiple cases where 'x' was added, regardless of other factors like cohort training attendance or company equipment issuance. The section is consistently included in scenarios involving relocation-related conditions, indicating a dependency on either relocation support request or cross-city movement.

## OL06-015

The L1 skill involves adding the 'Anniversary benefit' section (ID 'y') when the employee has requested relocation support (support_requested is true). This is consistently observed across multiple cases where the reward was granted, indicating that the section is required in scenarios involving relocation support requests. However, there are exceptions where 'y' was added even when support_requested was false, suggesting additional factors may influence its inclusion. The primary pattern aligns with relocation support requests, but the exact conditions remain nuanced based on the provided data.
