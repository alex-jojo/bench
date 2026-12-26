

### Reusable Skill for Section Selection in Onboarding Work Orders

**Core Rule:**  
The **Appointment** section (`a`) is **always required** and must be added first.  

**Conditional Rules:**  
1. **Relocation Support (`e`)** is added **if** `support_requested` is **true**.  
2. **Remote Access (`f`)** is added **if** `normally_remote` is **true**.  
3. **Equipment Handover (`d`)** is added **if** `company_equipment` is **true**.  
4. **Training Schedule (`c`)** is added **if** `cohort_training` is **true**.  
5. **Referral Award (`x`)** and **Anniversary Benefit (`y`)** are added **if** either `cross_city_move` or `support_requested` is **true**.  

**Unresolved Alternatives:**  
- **Onboarding Contact (`b`)** appears in some successful cases (e.g., R03, R13) for "Office Coordinator" roles but lacks a clear policy trigger. It may be role-specific or optional.  
- **Equipment Handover (`d`)** is inconsistently added when `company_equipment` is **false** (e.g., R01), suggesting it may not be strictly tied to this fact.  

**Evidence:**  
- `a` is present in all successful outcomes (R01–R15, R17–R20).  
- `x` and `y` are added when `cross_city_move` or `support_requested` is true (R01, R02, R08, R12, R13).  
- `f` is added when `normally_remote` is true (R03, R20).  
- `d` is added when `company_equipment` is true (R05, R19).  
- `c` is added when `cohort_training` is true (R03, R19).  
- `e` is added when `support_requested` is true (R09).  

**Counterexamples:**  
- R01: `d` is added despite `company_equipment` being false.  
- R02: `y` is omitted despite `support_requested` being true.  
- R06: `x` and `y` are added when both `cross_city_move` and `support_requested` are false, but the task fails.  

**Conclusion:**  
Add `a`, and apply the conditional rules based on the five facts. If conflicts arise (e.g., `d` without `company_equipment`), prioritize observed patterns over strict logic.