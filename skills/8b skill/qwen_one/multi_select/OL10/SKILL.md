

### Reusable Skill: Onboarding Section Selection Rules

**Supported Rules:**
1. **Always Add:**  
   - `a` (Appointment)  
   - `x` (Referral award)  
   - `y` (Anniversary benefit)  

2. **Conditional Additions:**  
   - **`d` (Equipment handover):** If `company_equipment` is **false**.  
   - **`c` (Training schedule):** If `support_requested` is **true** and `cohort_training` is **false**.  
   - **`b` (Onboarding contact):** If `normally_remote` is **false**.  
   - **`f` (Remote access):** If `normally_remote` is **true**.  

**Unresolved Alternatives:**  
- **`e` (Relocation support):** Added inconsistently across cases (e.g., R06, R09). No clear rule derived from successful outcomes.  
- **`c` (Training schedule):** Conflicting in R04 (added despite `cohort_training` being **true**, leading to failure).  

**Citations:**  
- **R01:** `a`, `d`, `x`, `y` (cross_city_move=true, company_equipment=false).  
- **R02:** `a`, `c`, `x` (support_requested=true, cohort_training=false).  
- **R03:** `a`, `b`, `f`, `y` (normally_remote=false).  
- **R05:** `a`, `c`, `d`, `x` (support_requested=true, company_equipment=false).  
- **R07:** `a`, `d`, `x` (company_equipment=false).  

**Notes:**  
- Rules are derived from successful cases (task_success=true).  
- Counterexamples (e.g., R04) highlight potential conflicts, but rules are prioritized based on consistent patterns.  
- Unresolved cases (e.g., `e`) require further policy clarification.