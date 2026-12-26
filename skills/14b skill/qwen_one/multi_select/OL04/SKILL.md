

### Reusable Skill for Onboarding Section Selection

#### **Rules and Applicability**
1. **Always add "a" (Appointment)**  
   - *Evidence*: "a" is included in every successful submission (e.g., R03, R06, R07, R08, R10, R13, R14, R16, R18). Even in failed cases where "a" was added, it was rewarded (e.g., R01, R02).  
   - *Counterexamples*: None observed. "a" is mandatory.

2. **Add "e" (Relocation support) if `cross_city_move` is true**  
   - *Evidence*:  
     - R06 (cross_city_move = true): "e" added.  
     - R04 (cross_city_move = true): "e" added.  
     - R09 (cross_city_move = true): "e" added.  
   - *Counterexamples*:  
     - R01 (cross_city_move = false): "e" added despite false condition.  
     - R03 (cross_city_move = false): "e" not added.  
   - *Unresolved*: Inconsistent inclusion of "e" when `cross_city_move` is false. May depend on other factors like `support_requested` (see below).

3. **Add "d" (Equipment handover) if `company_equipment` is true**  
   - *Evidence*:  
     - R02 (company_equipment = true): "d" added.  
     - R03 (company_equipment = true): "d" not added.  
   - *Counterexamples*:  
     - R03 contradicts this rule.  
   - *Unresolved*: "d" may be conditionally added based on other factors (e.g., `normally_remote`).

4. **Add "x" (Referral award) and "y" (Anniversary benefit) if `support_requested` is true**  
   - *Evidence*:  
     - R01 (support_requested = true): "x" and "y" added.  
     - R06 (support_requested = false): "x" and "y" added.  
   - *Counterexamples*:  
     - R03 (support_requested = true): "x" added, "y" not added.  
     - R06 (support_requested = false): "x" and "y" added.  
   - *Unresolved*: "x" and "y" are inconsistently tied to `support_requested`. May depend on other factors (e.g., `cross_city_move`).

5. **Add "f" (Remote access) if `normally_remote` is true**  
   - *Evidence*:  
     - R03 (normally_remote = false): "f" added.  
     - R06 (normally_remote = true): "f" not added.  
   - *Counterexamples*:  
     - R03 contradicts this rule.  
   - *Unresolved*: "f" may be conditionally added regardless of `normally_remote`.

#### **Unresolved Alternatives**
- **"e" (Relocation support)**: Added in some cases where `cross_city_move` is false (e.g., R01), but not in others (e.g., R03).  
- **"d" (Equipment handover)**: Added in R02 (company_equipment = true), but not in R03 (company_equipment = true).  
- **"x" and "y" (Referral/Anniversary)**: Added in R06 (support_requested = false), but not in R03 (support_requested = true).  
- **"f" (Remote access)**: Added in R03 (normally_remote = false), but not in R06 (normally_remote = true).

#### **Conclusion**
The core rule is to **always include "a"**. Other sections ("e", "d", "x", "y", "f") are conditionally added based on the facts, but their inclusion is inconsistent across cases. For unresolved conflicts, prioritize "a" and evaluate remaining sections by checking for **`cross_city_move` (for "e")**, **`company_equipment` (for "d")**, and **`support_requested` (for "x" and "y")** as primary triggers, while acknowledging exceptions.