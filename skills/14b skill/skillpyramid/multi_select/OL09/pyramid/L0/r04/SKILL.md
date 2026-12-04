---
name: multi-select-ol09-r04
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Evidence from R04):**
- **Section e (Relocation Details)** is included when `cross_city_move` is **true** (observed in this case).  
- **Section c (Training Details)** is included when `cohort_training` is **true** (observed here).  
- **Sections a, b, d** (Position/Start Date, Contact Info, Handover Details) are included regardless of attribute values, suggesting they are **always required**.  

**Untested Possibilities:**  
- Whether `company_equipment` (true here) affects inclusion of equipment-related sections (none present in this draft).  
- Whether `normally_remote` (false here) excludes or requires remote-work-specific sections (not observed).  

**Excluded Possibilities:**  
- No evidence supports that `support_requested` (false here) would exclude or require sections related to relocation support (e.g., no section for support requests was included).  

**Reservations:**  
- A single episode cannot confirm if sections a, b, d are universally required or if they depend on untested attributes.  
- The absence of sections for `company_equipment` or `normally_remote` does not rule out their inclusion under different conditions.  

**Actionable Rule (Provisional):**  
Include **section e** when `cross_city_move` is true, and **section c** when `cohort_training` is true. Always include sections a, b, and d.
