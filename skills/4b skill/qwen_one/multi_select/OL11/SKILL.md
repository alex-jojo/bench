

### Skill: Onboarding Section Selection Based on Employee Facts

**Rules Applied:**
1. **`a` (Appointment)**: Always added.  
   - Required for all cases as the initial step in every successful trajectory.

2. **`b` (Onboarding contact)**: Added if `cross_city_move` is true.  
   - Reflects the need for onboarding support when moving to a new city.

3. **`c` (Training schedule)**: Added if `cohort_training` is true.  
   - Training is explicitly required when the employee attends cohort training.

4. **`d` (Equipment handover)**: Added if `company_equipment` is true.  
   - Equipment issuance is a direct requirement when the company provides equipment.

5. **`e` (Relocation support)**: Added if `support_requested` is true.  
   - Relocation support is explicitly requested by the employee.

6. **`f` (Remote access)**: Added if `normally_remote` is true and `support_requested` is false.  
   - Remote access is required for remote work but only when relocation support is not needed.

7. **`y` (Anniversary benefit)**: Added if `normally_remote` is true.  
   - Remote work eligibility triggers the anniversary benefit.

**Unresolved Alternatives:**
- **`x` (Referral award)**: Added in some cases but not consistently.  
  - No clear rule exists for `x` in the provided trajectories, and its inclusion is not tied to any fact.  
  - **Note**: `x` may be a residual or optional addition, but it is not required by the policy.

**Examples from Trajectories:**
- **R05 (Success)**: `a`, `d`, `f`, `y` (normally_remote = true, company_equipment = true, support_requested = false).  
- **R07 (Success)**: `a`, `e`, `x`, `y` (normally_remote = true, support_requested = true).  
- **R03 (Failure)**: Incorrectly added `e` (support_requested = false).  
- **R01 (Failure)**: Missed `y` (normally_remote = true, support_requested = true).  

**Key Takeaway:**  
The policy prioritizes explicit facts (e.g., `support_requested`, `company_equipment`) over assumptions. Always verify that each section aligns with the employee’s specific facts and policy rules. Unresolved cases like `x` require further clarification but are not required by the policy.