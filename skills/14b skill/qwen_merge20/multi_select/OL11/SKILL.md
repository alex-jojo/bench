

# Onboarding Section Selection Skill for OL11

## Application Procedure
1. **Evaluate facts** from the work order: `support_requested`, `normally_remote`, `company_equipment`, `cross_city_move`, and `cohort_training`.
2. **Add sections** one at a time using `add_section(section)` based on the rules below.
3. **Submit** when all required sections are added (no duplicates, no missing required sections).

---

## Conditional Rules

### Required Sections
- **e (Relocation support)**:  
  - Always include if `support_requested = true` (confirmed in R01, R07, R11, R13, R15, R18).  
  - Also include if `cross_city_move = true` (R04, R17, R19), **regardless of `support_requested`** (R04).  

- **f (Remote access)**:  
  - Always include if `normally_remote = true` (R01, R03, R04, R13).  

- **d (Equipment handover)**:  
  - Always include if `company_equipment = true` (R02, R06, R08, R13, R15, R18).  

- **c (Training schedule)**:  
  - Always include if `cohort_training = true` (R01, R03, R04, R13, R15, R18).  

- **a (Appointment)**:  
  - Likely required for all onboarding tasks (R01, R03, R08, R11, R13, R17).  
  - **Exception**: If `cross_city_move = false` and `support_requested = false`, uncertainty remains (R19).  

- **b (Onboarding contact)**:  
  - Likely required for all onboarding tasks (R03, R13, R17), but **not explicitly confirmed** by the policy (R02, R06, R08).  

---

### Excluded Sections
- **x (Referral award)** and **y (Anniversary benefit)**:  
  - Never include unless explicitly tied to facts not present here (e.g., referrals, anniversaries).  
  - Observed in R01, R02, R03, R08, R13, R15, R16, R19, but **no evidence supports their inclusion** in this context.  

- **c (Training schedule)**:  
  - Exclude if `cohort_training = false` (R01, R03, R06, R15).  

- **e (Relocation support)**:  
  - Exclude if `support_requested = false` **and** `cross_city_move = false` (R03, R06, R13, R15).  

- **d (Equipment handover)**:  
  - Exclude if `company_equipment = false` (R01, R03, R06, R13, R15).  

---

## Unresolved Cases
- **a (Appointment)** and **b (Onboarding contact)**:  
  - Policy does not clarify if they are universally required (R02, R06, R08, R19).  
  - Observed in most trajectories but not explicitly tied to any fact.  

- **c (Training schedule)**:  
  - Conflict in R13: `cohort_training = true` but `c` was added but not rewarded.  
  - Unclear if this is a policy edge case or reward misalignment.  

- **f (Remote access)**:  
  - R06 and R16 suggest `f` may be included when `normally_remote = false`, but this contradicts R01, R03, R04.  

- **y (Anniversary benefit)**:  
  - Included in R17 and R19 when `cross_city_move = true`, but no policy link to this condition.  

---

## Example Workflow
Given:  
- `support_requested = true`  
- `normally_remote = true`  
- `company_equipment = false`  
- `cross_city_move = false`  
- `cohort_training = true`  

**Steps**:  
1. Add **e** (Relocation support) → `support_requested = true`.  
2. Add **f** (Remote access) → `normally_remote = true`.  
3. Add **c** (Training schedule) → `cohort_training = true`.  
4. Add **a** (Appointment) → Likely required.  
5. Add **b** (Onboarding contact) → Likely required.  
6. Exclude **d** (Equipment handover) → `company_equipment = false`.  
7. Exclude **x** and **y** → No factual triggers.  
8. Submit.  

**Final Draft**: `[e, f, c, a, b]`