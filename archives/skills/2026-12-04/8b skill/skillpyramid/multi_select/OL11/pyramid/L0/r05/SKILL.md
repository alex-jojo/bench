---
name: multi-select-ol11-r05
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules:**  
1. **Section "a" (Position and Start Date)** is always included.  
   - *Evidence:* Present in all successful attempts (trajectory R05).  
   - *Applicability:* Required regardless of attributes (e.g., `normally_remote` or `cross_city_move`).  

2. **Section "b" (Contact Information)** is always included.  
   - *Evidence:* Present in all successful attempts (trajectory R05).  
   - *Applicability:* Required regardless of attributes.  

3. **Section "e" (Relocation Contact and Deadline)** is included **if** `cross_city_move` is true.  
   - *Evidence:* Trajectory R05 includes section "e" because `cross_city_move: true`.  
   - *Excluded Alternative:* `support_requested: false` does not override this rule (e.g., relocation info is still required for cross-city moves).  

4. **Section "f" (Access Slot)** is included **if** `normally_remote` is false.  
   - *Evidence:* Trajectory R05 includes section "f" because `normally_remote: false`.  
   - *Unresolved Alternative:* Could `company_equipment` or `support_requested` influence this? Not tested here.  

**Untested Possibilities:**  
- Whether `company_equipment` affects inclusion of sections (e.g., equipment details).  
- Whether `support_requested` modifies relocation section requirements (e.g., deadlines).  

**Caveats:**  
- This rule set is derived from a single successful trajectory (R05).  
- Attributes like `support_requested` or `company_equipment` may influence other sections in different contexts.  

**Cited Evidence:**  
- Trajectory R05: `cross_city_move: true` → section "e" included; `normally_remote: false` → section "f" included.  
- All attempts included sections "a" and "b" regardless of attributes.
