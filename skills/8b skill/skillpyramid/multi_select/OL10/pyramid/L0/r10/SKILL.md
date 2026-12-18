---
name: multi-select-ol10-r10
description: |
  Provisional Skill: Onboarding Section Selection Based on Employee Attributes
---

### Provisional Skill: Onboarding Section Selection Based on Employee Attributes

**Supported Rules:**  
1. **Relocation Support (e)** is required when `support_requested` is true.  
   - *Evidence:* The employee explicitly requested relocation support.  
   - *Excluded:* Section `e` was not added in the trajectory, likely due to untested policy assumptions.  

2. **Equipment Handover (d)** is required when `company_equipment` is true.  
   - *Evidence:* The company will issue equipment.  
   - *Excluded:* Section `d` was omitted, suggesting a policy gap or untested dependency.  

3. **Remote Access (f)** may be required if `normally_remote` is true.  
   - *Evidence:* The employee usually works remotely.  
   - *Unresolved:* Section `f` was not added, but its necessity depends on undefined policy.  

**Unresolved Alternatives:**  
- **Section `x` (Referral Award)** and **`y` (Anniversary Benefit)** were added despite no explicit policy linkage to the facts.  
  - *Untested Possibility:* These sections might be optional or context-dependent (e.g., referral programs, anniversary dates).  
  - *Evidence Rules Out:* No facts mention referrals or anniversaries, so their inclusion is speculative.  

**Key Takeaway:**  
The trajectory incorrectly included sections `x` and `y` while omitting `d` and `e`, which align with explicit facts. Future tasks should prioritize sections tied directly to stated conditions (e.g., `e` for relocation support, `d` for equipment) and avoid untested additions.
