---
name: multi-select-ol04-r14
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules (Evidence from R14):**
1. **Section a (Position/Start Date)** is always required.  
   - ✅ Included in draft with correct fields (reward=1).  
   - No conditions observed to exclude it.

2. **Section b (Contact Info)** is always required.  
   - ✅ Included with correct fields (reward=1).  
   - No conditions observed to exclude it.

3. **Section c (Training Session/Date)** is required if `cohort_training=true`.  
   - ✅ Included with correct fields (reward=1).  
   - `cohort_training=true` in this case.

4. **Section e (Relocation Contact/Deadline)** is required if `support_requested=true`.  
   - ✅ Included with correct fields (reward=1).  
   - `support_requested=true` in this case.

5. **Section f (Access Slot)** is required if `normally_remote=true`.  
   - ✅ Included with correct fields (reward=1).  
   - `normally_remote=true` in this case.

**Untested Possibilities:**  
- Whether sections depend on `company_equipment` or `cross_city_move` (no evidence for/against in this case).  
- Whether other sections (e.g., d, g, h) are required under different flag combinations.

**Excluded by Evidence:**  
- **Section x (Referral Code)** is not required when `support_requested=true` and `normally_remote=true`.  
  - ❌ Included in draft but earned reward=0, indicating it was unnecessary.  
  - No flag combination in this case justifies its inclusion.

**Unresolved Alternatives:**  
- The policy allows up to two attribute dependencies per section. For example, a section might require both `support_requested=true` and `cross_city_move=true` (not tested here).  
- The absence of `benefit_name` in the draft suggests it may be conditionally required, but no flags in this case trigger its inclusion.  

**Actionable Rule:**  
Include sections **a, b, c, e, f** when:  
- `cohort_training=true` (c),  
- `support_requested=true` (e),  
- `normally_remote=true` (f).  
Exclude **x** in this configuration.  

**Caveat:**  
A single episode cannot confirm universal rules. Test edge cases (e.g., `support_requested=false`, `cross_city_move=true`) to validate dependencies.
