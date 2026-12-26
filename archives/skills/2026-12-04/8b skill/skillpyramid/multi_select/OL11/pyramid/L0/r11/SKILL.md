---
name: multi-select-ol11-r11
description: |
  Provisional Skill: Section Inclusion Based on Flags and Reference Data
---

### Provisional Skill: Section Inclusion Based on Flags and Reference Data  

**Supported Rules:**  
1. **Section 'a' (Position & Start Date):** Always required. The trajectory confirms its inclusion in the draft, and its fields match the reference data.  
2. **Section 'b' (Contact Details):** Always required. The trajectory includes it with correct fields.  
3. **Section 'd' (Handover Details):** Required if `company_equipment` is true. The trajectory includes it, aligning with the flag value (`true`).  
4. **Section 'f' (Access Slot):** Required if `normally_remote` is true. The trajectory includes it, matching the flag value (`true`).  

**Unresolved Alternatives:**  
- **Section 'e' (Relocation Support):** The flag `support_requested` is true, suggesting inclusion, but the trajectory omits it. The evidence does not confirm whether this section is required under this condition.  
- **Duplicate Sections:** The trajectory includes a duplicate of section 'a', which violates the policy. This error was detected (reward 0), but the policy does not explicitly state whether duplicates are allowed or penalized beyond the reward system.  

**Evidence Cited:**  
- Trajectory R11: The draft includes sections a, b, d, f, and a duplicate of a. The reward for the second 'a' was 0, confirming duplicates are invalid.  
- The flag `support_requested` is true, but section 'e' is absent. This could indicate an untested possibility (section 'e' may or may not be required).  

**Conclusion:**  
The skill supports including sections a, b, d, and f based on flags and reference data. Section 'e' remains unresolved due to insufficient evidence, and duplicates are explicitly invalid.
