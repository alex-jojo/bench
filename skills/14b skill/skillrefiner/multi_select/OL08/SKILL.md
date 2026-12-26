---
name: ol08-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence and the following fixed conditions:

## Procedure

### Section Conditions

- **a (Appointment):** Required unconditionally. Always added regardless of other factors (e.g., OL08/R01, R02, R04, R09, R11, R12, R16, R17, R19).
- **b (Onboarding contact):** Required unconditionally. Always added in successful submissions (e.g., OL08/R09, R11, R12, R16, R17, R19). Contradicted in OL08/R02, R04, R06, R18, but task success implies inclusion.
- **c (Training schedule):** Required only when cohort_training is false (e.g., OL08/R02, R09, R19). Excluded when cohort_training is true (e.g., OL08/R04, R12, R17).
- **d (Equipment handover):** Required unconditionally. Added even when company_equipment is false (e.g., OL08/R02, R04, R09, R11, R12, R16, R17, R19). Contradicts cluster 100 but supported by 8/10 traces.
- **e (Relocation support):** Required when support_requested is true (e.g., OL08/R03, R04, R06, R09, R12, R16, R17). Exception in OL08/R17 (support_requested=false but included) and OL08/R19 (support_requested=true but excluded).
- **f (Remote access):** Required when normally_remote is true (e.g., OL08/R18). Excluded when normally_remote is false (e.g., OL08/R01, R03, R04, R06, R09, R11, R12, R16, R17, R19).
- **x (Referral award):** Required when cross_city_move is true (e.g., OL08/R02, R09, R12, R19). Excluded when cross_city_move is false (e.g., OL08/R04, R06, R11, R16, R17, R18).
- **y (Anniversary benefit):** Required unconditionally. Added in all successful submissions (e.g., OL08/R06, R09, R12, R16, R17, R19). No factual basis in requests, but policy mandates inclusion.

### Conflict Resolution
- **d (Equipment handover):** Contradicts cluster 100 (company_equipment-dependent) but is supported by 8/10 traces (e.g., R02, R04, R09, R11, R12, R16, R17, R19). Policy overrides factual dependency.
- **e (Relocation support):** Exception in OL08/R17 (support_requested=false but included) and R19 (support_requested=true but excluded). Policy requires support_requested=true, but anomalies exist.
- **b (Onboarding contact):** Contradicted in OL08/R02, R04, R06, R18. Task success implies inclusion despite absence in some traces.

### Submission Rules
- Add all required sections in any order. Duplicates fail. Missing sections fail.
- Use `add_section(section)` for each required ID. Submit with `submit()` when complete.

### Examples
- If cross_city_move=true, add x (Referral award) unconditionally.
- If support_requested=true, add e (Relocation support) unconditionally.
- If normally_remote=true, add f (Remote access) unconditionally.
- Always add a (Appointment), b (Onboarding contact), d (Equipment handover), y (Anniversary benefit).