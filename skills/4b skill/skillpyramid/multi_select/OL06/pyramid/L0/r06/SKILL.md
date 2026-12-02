---
name: multi-select-ol06-r06
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Included Sections**  
The trajectory confirms that sections **a–f** are required based on the work order flags:  
- **cohort_training** (true) → **section c** (training details).  
- **cross_city_move** (true) → **section e** (relocation details).  
- **normally_remote** (true) → **section f** (access slot).  
- **company_equipment** (true) → **section d** (handover method).  
- **support_requested** (false) → **section e** (relocation deadline).  

**Excluded Section**  
Section **x** (referral code) is **not required** despite the reference sheet including it. The reward for writing it was **0**, and the draft included it without being marked as necessary. This suggests the policy excludes it unless explicitly tied to a flag (e.g., referral_code).  

### Unresolved Alternatives  
1. **Section x** may be required if the **referral_code** is a mandatory field per policy, but the evidence does not confirm this. The reward of 0 implies it is **not required** in this case.  
2. **Section e** (relocation) is included despite **support_requested** being false, as the employee is moving (**cross_city_move** is true). This aligns with the policy of including relocation details for cross-city moves, even without explicit support requests.  

### Evidence Rules  
- **Included**: Sections a–f are required based on flags (e.g., training, relocation, access slot).  
- **Excluded**: Section x is not required, as no flag directly ties to the referral code.  
- **Unverified**: Whether referral codes (section x) are universally required or context-dependent.  

### Key Trajectory ID:  
- **R06** (steps 7–12).
