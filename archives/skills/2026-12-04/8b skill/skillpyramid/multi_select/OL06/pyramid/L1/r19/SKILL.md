---
name: multi-select-ol06-r19
description: |
  Provisional Skill: Section Inclusion Based on Flags with Core Employee Details Reused
---

### Provisional Skill: Section Inclusion Based on Flags with Core Employee Details Reused  
**Supported Rule**:  
- **Section 'a' (Position/Start Date)** and **section 'b' (Contact Info)** are always required and delegated to [reuse skill: core-employee-details | when: employee onboarding | provides: core employee details].  
- **Section 'e' (Relocation Details)** is required if relocation support is requested (`support_requested: true`).  
- **Section 'f' (Access Slot)** is required if the employee has a defined access slot.  
- **Section 'd' (Handover Details)** is required if company equipment is issued (`company_equipment: true`).  

**Evidence**:  
- The successful writes for sections **a, b, d, e, f** align with the flags (`normally_remote: true`, `support_requested: true`, `company_equipment: true`).  
- The **duplicate section 'a'** (reward: 0) confirms that sections must be included **only once**, now enforced via reuse.  
- The **missing section 'c'** remains unresolved; its inclusion depends on untested conditions (e.g., cross-city moves or cohort training).  

**Unresolved Alternative**:  
- **Section 'c'** (possibly related to equipment or training) might be required if `cross_city_move: true` or `cohort_training: true`, but these flags are false here.  

**Excluded Possibility**:  
- **Section 'g'** (if it exists) is not referenced in the trajectory and is irrelevant to this instance.  

**Citation**:  
- Trajectory ID: `R19` (duplicate section 'a' with reward 0, successful writes for a, b, d, e, f).  
- Policy: Sections are required based on at most two attributes (e.g., `support_requested` for 'e', `company_equipment` for 'd').  

# Onboarding Section Inclusion with Reuse  

## Purpose  
Includes mandatory sections for all onboarding letters while delegating core details to a reusable skill.  

## When to Use  
When preparing an onboarding letter for any employee, regardless of their attributes.  

## Inputs / Expected Context  
- Employee's position and start date (handled by reused skill)  
- Contact name and email address (handled by reused skill)  
- Flags for conditional sections: `support_requested`, `company_equipment`, and access slot availability  

## Workflow  
[reuse skill: core-employee-details | when: preparing onboarding letter | provides: core employee details]  
1. Always include section "a" (Position & Start Date) with correct fields via reuse  
2. Always include section "b" (Contact Information) with correct fields via reuse  
3. If `support_requested: true`, include section "e" (Relocation Details)  
4. If company equipment is issued (`company_equipment: true`), include section "d" (Handover Details)  
5. If access slot is defined, include section "f" (Access Slot)  
6. Ensure sections a and b are included exactly once in the draft  

## Verification  
Confirm:  
- Sections a and b are present with correct fields via reuse  
- Conditional sections d, e, f are included based on flag values  
- No duplicate sections are included  
- Required fields for sections a, b, d, e, f are properly populated  

## Constraints / Guardrails  
- Must include sections a and b exactly once via reuse  
- Conditional sections d, e, f must follow their respective flag logic  
- No duplicate sections allowed in the final draft  
- Cannot conditionally exclude sections a and b based on any employee attributes  

## Output  
A complete onboarding letter containing:  
- Section a (Position & Start Date) with position and start date fields (via reuse)  
- Section b (Contact Information) with contact name and email fields (via reuse)  
- Conditional sections d, e, f based on flag values
