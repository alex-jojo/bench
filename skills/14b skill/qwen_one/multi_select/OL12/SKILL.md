

### Reusable Skill for Onboarding Section Selection

**Rules and Applicability:**

1. **Section `a` (Appointment)** is **always required** in all cases.  
   - *Evidence*: All successful tasks (e.g., R01, R04, R08, R10, R13, R17, R20) include `a` in their drafts.  
   - *Counterexample*: None observed; `a` is never omitted in successful cases.

2. **Sections `x` (Referral award) and `y` (Anniversary benefit)** are **added when `support_requested` is true**.  
   - *Evidence*: In R01, R08, R13, R15, R17, and R19, `support_requested = true` and `x`/`y` are included.  
   - *Unresolved Case*: R04 (`support_requested = false`) includes `y`, suggesting an exception.  
   - *Counterexample*: R02 (`support_requested = true`) adds `x` but not `y`, indicating `y` may not be strictly required.

3. **Section `b` (Onboarding contact)** is **added when `cross_city_move` is true**.  
   - *Evidence*: R02, R04, R13, R16, R19 all have `cross_city_move = true` and include `b`.  
   - *Counterexample*: R01 (`cross_city_move = false`) omits `b`.

4. **Section `e` (Relocation support)** is **added when `cross_city_move` is true and `support_requested` is false**.  
   - *Evidence*: R04 (`cross_city_move = true`, `support_requested = false`) includes `e`.  
   - *Unresolved Case*: R02 (`cross_city_move = true`, `support_requested = true`) omits `e`.

5. **Section `d` (Equipment handover)** is **added when `company_equipment` is true and `cross_city_move` is false**.  
   - *Evidence*: R01 (`company_equipment = true`, `cross_city_move = false`) includes `d`.  
   - *Unresolved Case*: R10 (`company_equipment = true`, `cross_city_move = false`) omits `d`.

6. **Section `c` (Training schedule)** is **added when `cohort_training` is true**.  
   - *Evidence*: R02, R04, R13, R18 include `c` when `cohort_training = true`.  
   - *Counterexample*: R15 (`cohort_training = true`) omits `c`.

7. **Section `f` (Remote access)** is **added when `normally_remote` is true**.  
   - *Evidence*: R01, R02, R08, R15 include `f` when `normally_remote = true`.  
   - *Unresolved Case*: R13 (`normally_remote = true`) omits `f`.

**Unresolved Alternatives:**  
- `d` and `f` may not be strictly required even when their conditions are met (e.g., `company_equipment = true` in R10, `normally_remote = true` in R13).  
- `e` may be conditionally added in some cases where `cross_city_move = true` regardless of `support_requested`.  
- `c` and `y` show inconsistent inclusion despite meeting their apparent conditions.  

**Conclusion:**  
Always include `a`. Use the above rules for other sections, but verify against unresolved cases where conditions are met but sections are omitted.