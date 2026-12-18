---
name: ol01-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Required sections

- **a** (Appointment): Required for all onboarding cases (OL01/R03, OL01/R08, OL01/R14). Always add section a.
- **b** (Onboarding contact): Required for all onboarding cases (OL01/R03, OL01/R08, OL01/R14). Always add section b.
- **c** (Training schedule): Required if cohort_training is true OR normally_remote is true (OL01/R01, OL01/R02, OL01/R07, OL01/R13, OL01/R19).
- **d** (Equipment handover): Required only when both cross_city_move is true AND company_equipment is true (OL01/R13, OL01/R10, OL01/R16, OL01/R18).
- **e** (Relocation support): Required only when support_requested is true (OL01/R02, OL01/R05, OL01/R17, OL01/R20).
- **f** (Remote access): Required if normally_remote is true (OL01/R01, OL01/R02, OL01/R07, OL01/R12, OL01/R19).

### Excluded sections

- **x** (Referral award) and **y** (Anniversary benefit): Excluded as they lack direct policy linkage to the provided facts (OL01/R06, OL01/R10, OL01/R11, OL01/R12, OL01/R16, OL01/R17, OL01/R19).

### Conditions

- Add section **a** and **b** unconditionally.
- Add section **c** if cohort_training is true OR normally_remote is true.
- Add section **d** only when cross_city_move is true AND company_equipment is true.
- Add section **e** only when support_requested is true.
- Add section **f** if normally_remote is true.

### Key observations

- **OL01/R05**: Section a was rewarded, confirming it is required for all cases. Section c was rewarded despite no cohort training, suggesting training schedule is needed for remote employees.
- **OL01/R13**: Confirmed that equipment handover (d) is required when both cross_city_move and company_equipment are true.
- **OL01/R02**: Relocation support (e) is excluded when support_requested is false, aligning with policy.
- **OL01/R19**: Confirmed that remote access (f) is required when normally_remote is true.

