---
name: multi-select-ol02-r18
description: |
  Skill: Onboarding Section Selection Rules with atomic reuse
---

### Skill: Onboarding Section Selection Rules  
**Supported Rules:**  
1. **Relocation Support (e)** is required when `support_requested` is true.  
2. **Remote Access (f)** is required when `normally_remote` is true.  
3. **Equipment Handover (d)** is **excluded** when `company_equipment` is false.  

**Unresolved Alternatives:**  
- **Appointment (a)**: Handled via atomic skill  
- **Referral Award (x)** and **Anniversary Benefit (y)**: Not supported by policy  

**Evidence-Ruled Out:**  
- `d` (Equipment Handover) is excluded due to `company_equipment` being false.  
- `x` and `y` lack policy linkage.  

**Trajectory Observations:**  
- `e` remains critical for relocation support.  
- `d`, `x`, and `y` are excluded per policy.  

**Workflow:**  
[reuse skill: appointment-remote-access | when: cross_city_move or normally_remote | provides: a and f]  
1. If `support_requested = true`, add "e" (Relocation Support)  
2. If `company_equipment = false`, exclude "d" (Equipment Handover)  
3. Ensure no other sections are included  

**Verification:**  
Confirm "a" is present when cross_city_move is true  
Confirm "f" is present when normally_remote is true  
Ensure "e" is present when support_requested is true  
Exclude "d" when company_equipment is false  

**Constraints / Guardrails:**  
- Must use atomic skill for "a" and "f" logic  
- Does not handle conditional requirements for other sections  
- Must be used in conjunction with other section rules

## Output  
Set containing "e" (when support_requested), "a" (via atomic skill), "f" (via atomic skill), and excludes "d" (when company_equipment is false)
