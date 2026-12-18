---
name: multi-select-ol09-r07
description: |
  Provisional Skill: Onboarding Sections for Relocating Employees
---

### Provisional Skill: Onboarding Sections for Relocating Employees  
**Supported Rules:**  
1. **[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]**  
2. **Onboarding contact (b)** is required for all onboarding workflows, regardless of specific conditions.  
3. **Anniversary benefit (y)** is required when the employee has requested relocation support (`support_requested = true`).  

**Applicability:**  
- **Confirmed by evidence:** The trajectory includes `cross_city_move = true` and `support_requested = true`, leading to the inclusion of sections `a`, `b`, and `y`.  
- **Excluded:** Section `e` (Relocation support) was not added, suggesting it is not required under these conditions (e.g., company equipment issuance or policy overrides).  

**Unresolved Alternatives:**  
- **Possibility:** Section `e` might be required in other scenarios (e.g., if `company_equipment = false`).  
- **Evidence rules out:** In this case, `company_equipment = true` and `support_requested = true` do not mandate `e`.  

**Citation:**  
- Trajectory `R07` (steps 1–4) confirms `a`, `b`, and `y` as required under `cross_city_move = true` and `support_requested = true`.  
- Submission success (`task_success = true`) validates these selections as correct for the given conditions.  

**Note:** This skill applies to the specific conditions in this instance and does not generalize to all cases (e.g., `company_equipment = false` might trigger different rules).
