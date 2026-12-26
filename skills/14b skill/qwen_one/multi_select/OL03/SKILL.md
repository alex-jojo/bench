

### Reusable Skill for Onboarding Section Selection

**Key Rules and Applicability:**

1. **Always Add "Appointment" (a):**  
   - *Evidence:* Every successful task (e.g., R01, R04, R15) starts with `add_section("a")` and receives a reward.  
   - *Unresolved:* No counterexamples found where `a` was omitted in a successful case.

2. **Add "Anniversary benefit" (y) if Task Success is Achieved:**  
   - *Evidence:* `y` is present in all successful drafts (e.g., R01, R04, R15).  
   - *Unresolved:* Not explicitly tied to a fact, but consistently included in successful outcomes.

3. **Add "Relocation support" (e) if `support_requested` is true:**  
   - *Evidence:* In R01 (support_requested: true), `e` was added and succeeded. In R15 (support_requested: true), `e` was omitted but the task still succeeded.  
   - *Unresolved:* Contradictory cases (e.g., R15) suggest `e` may not be strictly required, though it often contributes to success.

4. **Add "Referral award" (x) if `cross_city_move` is true:**  
   - *Evidence:* R04 (cross_city_move: true) added `x` and succeeded; R15 (cross_city_move: true) added `x` and succeeded.  
   - *Unresolved:* R13 (cross_city_move: true) omitted `x` but succeeded, indicating `x` may not be mandatory.

**Unresolved Alternatives:**  
- The inclusion of `b` (Onboarding contact), `c` (Training schedule), `d` (Equipment handover), or `f` (Remote access) does not consistently correlate with success or failure. For example:  
  - R16 (successful) added `c` and `x` despite `cohort_training: false`.  
  - R02 (unsuccessful) added `b` and `f` but failed.  
- `y` appears mandatory, but its dependency on facts (e.g., `normally_remote`, `company_equipment`) is unclear.

**Final Rule Summary:**  
- **Mandatory:** Add `a` (Appointment) and `y` (Anniversary benefit) in all cases.  
- **Conditional:** Add `e` (Relocation support) if `support_requested` is true, and `x` (Referral award) if `cross_city_move` is true.  
- **Unresolved:** Other sections (`b`, `c`, `d`, `f`) are not strictly required and may depend on unstated policy rules or job-specific requirements.  

**Cited Trajectories:**  
- R01, R04, R15 (support for `a` and `y`).  
- R04, R15 (support for `x` with `cross_city_move`).  
- R15 (contradiction for `e` with `support_requested`).  
- R16, R13 (contradictions for `x` and `c`).