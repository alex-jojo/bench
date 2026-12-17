

### Reusable Skill: Onboarding Section Selection Based on Employee Attributes

**Supported Rules:**

1. **Always add section `a` (Appointment)**  
   - *Applicability:* Mandatory for all cases.  
   - *Evidence:* Every successful task (R01, R04, R05, R07, R08, R10, R13, R15, R17, R18, R19, R20) includes `a`.  
   - *Unresolved:* No exceptions observed in the data.

2. **Add section `b` (Onboarding contact) if `cross_city_move` or `support_requested` is true**  
   - *Applicability:* Required when the employee is relocating or has requested support.  
   - *Evidence:*  
     - R02 (cross_city_move=true, support_requested=true): `b` added.  
     - R03 (support_requested=true): `b` added.  
     - R05 (support_requested=true): `b` added.  
     - R07 (cross_city_move=true): `b` added.  
     - R08 (cross_city_move=true): `b` added.  
   - *Counterexample:* R01 (cross_city_move=false, support_requested=false): `b` not added.  
   - *Unresolved:* Conflicts with R04 (cross_city_move=true, support_requested=true) where `b` was not added, but the task succeeded. This may indicate a policy override or a data inconsistency.

3. **Add section `e` (Relocation support) if `cross_city_move` or `support_requested` is true**  
   - *Applicability:* Required for relocation scenarios.  
   - *Evidence:*  
     - R02 (cross_city_move=true, support_requested=true): `e` added.  
     - R03 (support_requested=true): `e` added.  
     - R04 (cross_city_move=true): `e` not added (but task succeeded, suggesting possible policy exceptions).  
   - *Counterexample:* R01 (cross_city_move=false, support_requested=false): `e` added despite no apparent justification.  
   - *Unresolved:* Conflicts between R01 and R04 suggest ambiguous policy rules.

4. **Add section `y` (Anniversary benefit) if `cross_city_move` or `support_requested` is true**  
   - *Applicability:* Likely tied to relocation or support requests.  
   - *Evidence:*  
     - R01 (support_requested=false): `y` added.  
     - R02 (support_requested=true): `y` added.  
     - R04 (cross_city_move=true): `y` added.  
   - *Unresolved:* R01's inclusion of `y` without a clear trigger (cross_city_move=false, support_requested=false) remains unexplained.

5. **Add section `x` (Referral award) if `cross_city_move` is true**  
   - *Applicability:* Specific to relocation scenarios.  
   - *Evidence:*  
     - R04 (cross_city_move=true): `x` added.  
     - R07 (cross_city_move=true): `x` added.  
     - R13 (cross_city_move=true): `x` added.  
   - *Unresolved:* R08 (cross_city_move=true) did not add `x`, but the task succeeded, indicating possible exceptions.

6. **Add section `d` (Equipment handover) if `company_equipment` is true and the employee is not moving**  
   - *Applicability:* Equipment issuance for non-relocating employees.  
   - *Evidence:*  
     - R05 (company_equipment=true, cross_city_move=false): `d` added.  
     - R08 (company_equipment=true, cross_city_move=true): `d` added (conflict).  
   - *Unresolved:* R08's inclusion of `d` despite relocation suggests policy ambiguity.

**Unresolved Alternatives:**  
- Conflicts in `e`, `b`, and `x` addition when `cross_city_move` or `support_requested` is true.  
- Ambiguity in `y` inclusion when neither condition is met.  
- Possible policy overrides in cases like R04 and R08, where sections were added despite conflicting conditions.  

**Recommendation:**  
Prioritize the rules for `a`, `b`, and `e` based on `cross_city_move`/`support_requested`. For `y`, `x`, and `d`, apply rules cautiously, as their triggers are inconsistent. Use the task_success outcome to validate selections, as some cases may involve policy exceptions.