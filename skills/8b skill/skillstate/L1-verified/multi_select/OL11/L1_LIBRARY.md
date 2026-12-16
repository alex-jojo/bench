# L1 Skill Library

## OL11-001

The required sections depend on specific facts: 'Onboarding contact' (b) is always required and contributes to task success. 'Relocation support' (e) is added when support_requested is true. 'Equipment handover' (d) when company_equipment is true. 'Training schedule' (c) when cohort_training is true. 'Remote access' (f) when normally_remote is true. The initial claim that 'b' was added without reward was incorrect, as counterexamples show adding 'b' rewards 1. Other sections vary based on employee attributes. The final required sections are b, c, d, e, f depending on the facts.

## OL11-002

In the observed cases, adding 'c' (Training schedule) was attempted when cohort_training was true, but neither addition earned a reward, indicating 'c' alone is insufficient. In R13 (cross_city_move=true, support_requested=true, company_equipment=false, normally_remote=true), 'c' was added without 'e' (Relocation support), while in R18 (cross_city_move=false, support_requested=true, company_equipment=true, normally_remote=false), 'c' and 'e' were both added. The lack of reward suggests 'c' may depend on factors like company_equipment or normally_remote, but the exact dependency remains unclear due to incomplete task success in both cases. The policy allows sections to depend on one or two facts, but the specific conditions for 'c' are uncertain without further examples.

## OL11-003

The L1 skill involves adding 'Training schedule' (c) when cohort_training is true, 'Equipment handover' (d) when cross_city_move and company_equipment are both true, and 'Relocation support' (e) when support_requested is true. These conditions align with observed patterns where 'd' was correctly applied when cross_city_move and company_equipment were both true, and 'e' was required when support_requested was true. The initial incorrect application in R13 (company_equipment: false) highlights that 'd' depends on company_equipment being true, not just cross_city_move. 'c' is consistently required for cohort_training, while 'e' is conditional on support_requested. No other sections are consistently required based on the evidence.

## OL11-004

When an employee is moving from another city (cross_city_move: true), the 'Appointment' (a) and 'Onboarding contact' (b) sections are required. The 'Relocation support' (e) section is needed only when relocation support is explicitly requested (support_requested: true), not solely based on cross_city_move. The 'Training schedule' (c) is required if cohort training is attended (cohort_training: true). These conditions are consistent across examples, with no exceptions observed. Adding 'e' alone is insufficient; it must be paired with 'a' and 'b' when applicable. The exact interdependencies remain partially uncertain, but the core rule is that 'a' and 'b' are mandatory for cross_city_move, and 'e' is conditional on support_requested.

## OL11-005

In the observed bucket, adding section 'f' (Remote access) was consistently attempted across all three cases (R03, R09, R10) despite varying conditions. However, none of the submissions achieved task success (task_success: false). Key patterns include: 1) All cases initially included 'a' (Appointment) and 'e' (Relocation support) in drafts, with 'f' added in subsequent steps. 2) The action of adding 'f' occurred when cross_city_move was true (R03, R09) or false (R10), but support_requested varied (false in R03, true in R09/R10). 3) Task success remained false despite these actions, indicating 'f' may not be required under these conditions or other sections were missing. 4) The reward for adding 'f' was 0 in all cases, suggesting it was not a required section for task completion.

## OL11-006

In the observed cases, 'x' (Referral award) was added alongside 'y' (Anniversary benefit) but did not ensure task success, indicating it is not a required section. Required sections include 'a' (Appointment) and 'f' (Remote access) in all cases. 'e' (Relocation support) is added when the employee moves from another city, regardless of relocation support request. 'b' (Onboarding contact) or 'd' (Equipment handover) depends on whether the employee works remotely or on-site. 'x' may be conditionally applied but lacks explicit policy criteria, making its necessity uncertain. Task success hinges on combinations of these sections, but no single section is definitively required beyond 'a', 'f', and 'e'.

## OL11-007

Section 'y' (Anniversary benefit) is added inconsistently across scenarios, with no reliable condition linking it to specific facts. The reward for adding 'y' occurs regardless of support_requested, cross_city_move, or other facts, showing no consistent rule. Evidence shows 'y' is added regardless of relocation support requests, cohort training, equipment issuance, or remote work status, making its applicability uncertain. The lack of a clear rule means 'y' cannot be reliably tied to any defined fact.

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

When an employee is moving from another city (cross_city_move is true), the 'f' (Remote access) section is required. The 'a' (Appointment) section is always added as part of the onboarding process. The 'd' (Equipment handover) section is included in the draft regardless of company_equipment status. The 'y' (Anniversary benefit) section is added in submissions but not explicitly tied to any fact, suggesting it may be a default or optional addition. The policy requires 'f' for cross-city moves, while other sections depend on additional factors not fully specified in the cases.

## OL11-014

The L1 skill for this bucket involves selecting the 'Appointment' (a) and 'Onboarding contact' (b) sections as mandatory for all onboarding work orders. The 'Referral award' (x) section is added when the employee has requested relocation support (support_requested = true), regardless of cross-city movement. The 'Relocation support' (e) section is included when the employee is moving from another city (cross_city_move = true). Additionally, the 'Anniversary benefit' (y) is added when the employee does not usually work remotely (normally_remote = false). These selections are based on observed patterns across multiple cases, ensuring alignment with the policy's conditional dependencies.

## OL11-015

The L1 skill for this bucket is to add the 'Relocation support' section (ID 'y') when the employee is moving from another city (cross_city_move is true) or has requested relocation support (support_requested is true). This section is consistently added in cases where either condition is met, though there are instances where it is added even when neither condition is explicitly stated, suggesting potential policy variations or additional factors not captured in the provided data. The decision to include 'y' aligns with scenarios requiring relocation assistance, regardless of whether the employee explicitly requested it, particularly when cross_city_move is true. However, the observed data includes exceptions, indicating the need for further clarification on the exact policy triggers for this section.
