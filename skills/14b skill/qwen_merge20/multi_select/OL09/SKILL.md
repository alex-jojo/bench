

# Onboarding Section Selection Skill

## Application Procedure
1. **Initialize draft** as an empty list.
2. **Check each fact** (`company_equipment`, `support_requested`, `cohort_training`, `normally_remote`, `cross_city_move`) to determine required sections.
3. **Add sections** one at a time using `add_section(section)` based on the rules below.
4. **Submit** the draft when all required sections are included exactly once.

---

## Conditional Rules

### Always Required
- **`a` (Appointment)**: Mandatory for all onboarding tasks (observed in all successful trajectories).
- **`b` (Onboarding contact)**: Required for all onboarding tasks (standard requirement, though not explicitly tested in all cases).

### Conditional Inclusion
- **`d` (Equipment handover)**:  
  - **Include** if `company_equipment = true`.  
  - **Exclude** if `company_equipment = false` (observed in R01, R03, R12).
- **`e` (Relocation support)**:  
  - **Include** if `support_requested = true` (R15, R19).  
  - **Exclude** if `support_requested = false` (R01, R03, R08).
- **`c` (Training schedule)**:  
  - **Include** if `cohort_training = true` (R03, R04, R19).  
  - **Exclude** if `cohort_training = false` (R01, R17).
- **`f` (Remote access)**:  
  - **Include** if `normally_remote = true` (R01, R03, R15).  
  - **Exclude** if `normally_remote = false` (R09, R17).

### Exclusions
- **`x` (Referral award)** and **`y` (Anniversary benefit)**:  
  - **Exclude** unless explicitly tied to unobserved factors (e.g., tenure, referrals).  
  - **Never required** based on the provided facts (R01, R03, R12, R16).

---

## Unresolved Cases
- **`a` and `b`**: While observed in all successful trajectories, their universal requirement is not explicitly stated in the policy (R03, R17).
- **`c` when `cohort_training = false`**: Some trajectories include `c` despite `cohort_training = false`, but this may be an error (R17).
- **`e` when `cross_city_move = false`**: Policy explicitly requires `e` if `support_requested = true`, regardless of `cross_city_move` (R19).
- **`x` and `y`**: Their inclusion in some successful trajectories (R05, R09, R18) lacks clear policy linkage to the provided facts.

---

## Example Workflow
**Given**:  
- `company_equipment = false`  
- `support_requested = true`  
- `cohort_training = true`  
- `normally_remote = true`  
- `cross_city_move = false`  

**Steps**:  
1. Add `a` (Appointment) → Reward: 1.  
2. Add `b` (Onboarding contact) → Reward: 1.  
3. Add `c` (Training schedule) → Reward: 1.  
4. Add `e` (Relocation support) → Reward: 1.  
5. Add `f` (Remote access) → Reward: 1.  
6. Submit → Task success: true.  

**Invalid Actions**:  
- Adding `d` (Equipment handover) → Excluded due to `company_equipment = false`.  
- Adding `x`/`y` → Unrelated to facts, excluded.