

### Reusable Skill for Section Selection in Onboarding Work Orders

**Rules and Applicability:**

1. **Appointment (a)** is **always required**.  
   - *Evidence*: Every successful case includes "a" as the first added section.  
   - *Counterexample*: None. All trajectories that succeeded included "a".

2. **Training schedule (c)** is added **if cohort_training is true**.  
   - *Evidence*: In R01, R02, R03, R07, R09, R13, R15, and R17, "c" was added when `cohort_training` was true.  
   - *Counterexample*: R08 (cohort_training = true but "c" was not added, yet the task succeeded).  
   - *Unresolved*: "c" may not be strictly required when `cohort_training` is true, but its inclusion is common in successful cases.

3. **Relocation support (e)** is added **if support_requested is true**.  
   - *Evidence*: All successful cases where `support_requested` was true included "e" (e.g., R01, R02, R06, R07, R10, R15).  
   - *Counterexample*: None. "e" was excluded in cases where `support_requested` was false (e.g., R03, R12).

4. **Remote access (f)** is added **if normally_remote is true**.  
   - *Evidence*: In R04, R05, R06, R08, R10, R19, and R20, "f" was added when `normally_remote` was true.  
   - *Counterexample*: None. "f" was excluded when `normally_remote` was false.

5. **Onboarding contact (b)** is added **if cross_city_move is true**.  
   - *Evidence*: In R03, R06, R07, R13, R15, and R17, "b" was added when `cross_city_move` was true.  
   - *Counterexample*: R08 (cross_city_move = true, but "b" was not added, yet the task succeeded).  
   - *Unresolved*: "b" may not be strictly required when `cross_city_move` is true, but its inclusion is common in successful cases.

6. **Equipment handover (d)** is added **if company_equipment is true**.  
   - *Evidence*: In R02, R07, R13, and R17, "d" was added when `company_equipment` was true.  
   - *Counterexample*: R01 (company_equipment = false, but "d" was added, and the task succeeded).  
   - *Unresolved*: "d" may not be strictly tied to `company_equipment`, but its inclusion is frequent.

7. **Referral award (x)** and **Anniversary benefit (y)** are added **in some cases**, but their inclusion is not strictly determined by the five facts.  
   - *Evidence*: "x" and "y" were added in R01, R07, R08, R10, R13, R15, R19, but not in R12 or R14.  
   - *Unresolved*: These sections may depend on other unobserved factors or be optional.

---

**Summary of Resolved Rules:**

- **Always add**: `a` (Appointment).  
- **Add if**:  
  - `cohort_training` → `c` (Training schedule).  
  - `support_requested` → `e` (Relocation support).  
  - `normally_remote` → `f` (Remote access).  
  - `cross_city_move` → `b` (Onboarding contact).  
  - `company_equipment` → `d` (Equipment handover).  

**Unresolved Cases:**  
- `c`, `b`, and `d` may not be strictly required in all cases where their conditions are met (e.g., R08, R01).  
- `x` and `y` lack clear dependency on the five facts.  

**Cited Trajectories:**  
- R01, R02, R03, R07, R08, R10, R13, R15, R17, R19.