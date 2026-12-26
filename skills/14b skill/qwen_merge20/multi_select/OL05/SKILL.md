

# Onboarding Section Selection Skill

## Application Procedure
1. **Initialize** an empty draft array.
2. **Evaluate** each of the five facts (`support_requested`, `cohort_training`, `company_equipment`, `cross_city_move`, `normally_remote`) to determine required sections.
3. **Add sections** one at a time using `add_section(section)` based on the conditional rules below.
4. **Submit** the draft when all required sections are added exactly once.

---

## Conditional Rules

### Mandatory Sections
- **e (Relocation Support)**  
  - **Required if**: `support_requested` is **true**  
  - *Evidence*: Consistently rewarded in R01, R02, R06, R11, R13, R17, R20 when `support_requested` was true.

- **c (Training Schedule)**  
  - **Required if**: `cohort_training` is **true**  
  - *Evidence*: R01, R04, R06, R11, R13, R20.  
  - *Conflict*: R02, R07, R09, R19 excluded `c` when `cohort_training` was true, leading to task failure.  
  - *Uncertainty*: Policy may require `c` only if `cohort_training` is true, but some trajectories excluded it despite this.

- **d (Equipment Handover)**  
  - **Required if**: `company_equipment` is **true**  
  - *Evidence*: R01, R02, R04, R11, R13, R17, R20.  
  - *Conflict*: R01, R07, R10, R14 added `d` even when `company_equipment` was false.  
  - *Uncertainty*: Policy may require `d` unconditionally or based on unstated factors (e.g., `cross_city_move`).

- **a (Appointment)**  
  - **Required if**: A start date is explicitly stated in the request  
  - *Evidence*: R01, R04, R06, R11, R13, R15, R17, R20.  
  - *Conflict*: R03, R05, R09, R19 excluded `a` without clear justification.  
  - *Uncertainty*: May be a universal requirement for all onboarding tasks.

- **f (Remote Access)**  
  - **Required if**: `normally_remote` is **true**  
  - *Evidence*: R01, R04, R06, R11, R13, R17, R20.  
  - *Conflict*: R01, R07, R09, R10, R14 added `f` when `normally_remote` was false.  
  - *Uncertainty*: Policy may require `f` regardless of `normally_remote` or based on other factors.

---

## Unresolved Cases

### Sections with Uncertain Conditions
- **b (Onboarding Contact)**  
  - *Evidence*: R03, R06, R11, R15 added `b` without clear fact linkage.  
  - *Conflict*: R05, R09, R17, R19 excluded `b` without evidence.  
  - *Uncertainty*: May be a universal requirement or conditional on unstated factors.

- **x (Referral Award)**  
  - *Evidence*: R01, R04, R10, R13, R15, R17, R20 added `x` without fact linkage.  
  - *Conflict*: R02, R03, R05, R06, R07, R09, R19 excluded `x` without evidence.  
  - *Uncertainty*: May be a default policy requirement or context-dependent.

- **y (Anniversary Benefit)**  
  - *Evidence*: R01, R04, R10, R13, R15, R17, R20 added `y` without fact linkage.  
  - *Conflict*: R02, R03, R05, R06, R07, R09, R19 excluded `y` without evidence.  
  - *Uncertainty*: May be a default policy requirement or context-dependent.

- **c (Training Schedule)**  
  - *Conflict*: Excluded in R02, R07, R09, R19 when `cohort_training` was true.  
  - *Uncertainty*: Policy may require `c` only if `cohort_training` is true, but some trajectories failed without it.

- **d (Equipment Handover)**  
  - *Conflict*: Added in R01, R07, R10, R14 when `company_equipment` was false.  
  - *Uncertainty*: Policy may require `d` unconditionally or based on unstated factors.

---

## Excluded Possibilities

- **Sections not added in successful trajectories**:  
  - `g`, `h`, etc. (not in catalog).  
  - `b`, `x`, `y` in some cases (see above).

- **Sections excluded by task failure**:  
  - `e` when `support_requested` was false (R05, R09, R17, R19).  
  - `f` when `normally_remote` was false (R05, R09, R10, R14).

---

## Final Notes
- **Task Success**: Requires all required sections (`a`, `c`, `d`, `e`, `f`) and avoids unrequired sections (`x`, `y`, `b` unless explicitly linked to facts).  
- **Uncertainties**:  
  - `b`, `x`, `y` may be required by default or based on unstated policy.  
  - `c` and `d` may have conditional dependencies not fully captured by the five facts.  
  - `f` may be required regardless of `normally_remote` status.  

Always verify sections against explicit facts and avoid assumptions about policy unless directly supported by evidence.