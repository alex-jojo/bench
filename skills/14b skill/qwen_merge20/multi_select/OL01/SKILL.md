

# Onboarding Section Selection Skill

**Application Procedure**  
1. **Add Section `a` (Appointment)** always, as it is required for all new hires.  
2. **Add Section `f` (Remote access)** if `normally_remote` is true.  
3. **Add Section `c` (Training schedule)** if `cohort_training` is true.  
4. **Add Section `d` (Equipment handover)** if `company_equipment` is true.  
5. **Add Section `e` (Relocation support)** if `support_requested` is true **and** `cross_city_move` is false.  
6. **Add Section `b` (Onboarding contact)** as a standard requirement for all onboarding tasks.  
7. **Exclude Sections `x` (Referral award) and `y` (Anniversary benefit)** unless explicitly stated in the request.  

**Conditional Rules**  
- **Section `d` (Equipment handover):**  
  - **Include** if `company_equipment` is true.  
  - **Exclude** if `company_equipment` is false (evidence rules out inclusion in such cases).  
  - *Uncertainty:* Some trajectories show `d` added when `company_equipment` is false, but this may be policy exceptions or errors.  

- **Section `e` (Relocation support):**  
  - **Include** if `support_requested` is true **and** `cross_city_move` is false.  
  - **Exclude** if `cross_city_move` is true (evidence rules out inclusion in such cases).  
  - *Uncertainty:* Conflicting trajectories suggest `e` may be required when `support_requested` is true regardless of `cross_city_move`.  

- **Section `c` (Training schedule):**  
  - **Include** if `cohort_training` is true.  
  - **Exclude** if `cohort_training` is false (evidence rules out inclusion in such cases).  
  - *Uncertainty:* Some trajectories include `c` even when `cohort_training` is false, suggesting policy exceptions.  

- **Section `x` (Referral award) and `y` (Anniversary benefit):**  
  - **Exclude** unless explicitly mentioned in the request.  
  - *Uncertainty:* Some trajectories include `x`/`y` without factual justification, indicating potential policy requirements not tied to the given facts.  

**Unresolved Cases**  
- **Section `d` (Equipment handover):** Whether it is required when `company_equipment` is true (evidence is mixed: some trajectories include it, others fail when it's missing).  
- **Section `e` (Relocation support):** Whether it is required when `support_requested` is true regardless of `cross_city_move` (evidence conflicts: some trajectories include it, others exclude it).  
- **Section `c` (Training schedule):** Whether it is required when `cohort_training` is false (some trajectories include it, others exclude it).  
- **Sections `x` and `y`:** Whether they are required by fixed policy (e.g., always included) or depend on unobserved conditions.  

**Excluded Possibilities**  
- **Section `x` (Referral award):** Excluded unless explicitly stated in the request.  
- **Section `y` (Anniversary benefit):** Excluded unless explicitly stated in the request.  
- **Section `d` (Equipment handover):** Excluded if `company_equipment` is false.  
- **Section `e` (Relocation support):** Excluded if `cross_city_move` is true.  

**Final Note**  
This skill prioritizes sections with clear factual dependencies (e.g., `a`, `f`, `b`) and applies conditional rules for `c`, `d`, and `e`. Unresolved cases are documented to avoid assumptions based on section names or untested policies.