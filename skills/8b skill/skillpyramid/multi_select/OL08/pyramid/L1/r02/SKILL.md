---
name: multi-select-ol08-r02
description: |
  Provisional Skill: Section Inclusion Based on Flags with Shared Parts
---

**Provisional Skill: Section Inclusion Based on Flags with Shared Parts**  
**Supported Rules:**  
- [reuse skill: always-required-sections | when: employee onboarding | provides: foundational sections a and b]  
- **Section e** (Relocation Contact, Deadline): Required if `cross_city_move` is true.  
- **Section f** (Access Slot): Required if `normally_remote` is true.  

**Observations:**  
- The draft previously included sections a, b, e, f, and x. However, section x was unneeded (reward 0) and has been removed.  
- Flags `cross_city_move` (true), `support_requested` (true), and `normally_remote` (true) justify sections e and f.  
- The shared part (sections a and b) is now delegated to the canonical skill `always-required-sections`.  

**Workflow:**  
1. [reuse skill: always-required-sections | when: employee onboarding | provides: foundational sections a and b]  
2. Write section "e" with relocation contact and deadline fields if `cross_city_move` is true  
3. Write section "f" with access slot field if `normally_remote` is true  

**Verification:**  
Confirm sections a and b are provided by the reused skill, and sections e/f are present with correct values when conditions are met.  

**Constraints / Guardrails:**  
- Sections a and b must be delegated via reuse reference  
- Sections e and f require explicit flag evaluation  
- Section x is permanently excluded as unneeded
