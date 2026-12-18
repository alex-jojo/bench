---
name: multi-select-ol09-r05
description: |
  **Skill:**
---

**Skill:**  
Based on the trajectory, the required sections for the onboarding work order are **a (Appointment)**, **d (Equipment handover)**, **x (Referral award)**, and **y (Anniversary benefit)**.  

**Observations:**  
1. **Section a (Appointment):** Added first, aligning with the need for a welcome letter. The reward confirms its necessity.  
2. **Section d (Equipment handover):** Added despite `company_equipment` being false. This suggests a policy requiring it for cross-city moves, even if equipment is not issued.  
3. **Section x (Referral award) and y (Anniversary benefit):** Added without direct fact linkage. These may depend on untested policies (e.g., default inclusion for new hires) or contextual factors not explicitly tied to the five facts.  

**Unresolved Alternatives:**  
- **Section e (Relocation support):** Not added, but the employee requested relocation support. This could reflect an untested possibility (e.g., the policy excludes it for remote roles) or an oversight. The evidence does not definitively rule it out.  
- **Section f (Remote access):** Not added, though `normally_remote` is true. This might align with a policy that assumes remote access is standard or omitted due to untested rules.  

**Rule Applicability:**  
- **Always/never rules:** None established. The inclusion of sections like d and x contradicts direct fact-based expectations, indicating reliance on untested policies.  
- **Dependent rules:** Sections a and d are tied to the task's core (welcome letter and cross-city move), while x and y may depend on unverified assumptions.  

**Trajectory Evidence:**  
- The successful submission (task_success: true) validates the selected sections.  
- The absence of reward for section e and f suggests they are not required in this scenario, though alternative explanations persist.  

This skill highlights the need to prioritize sections with explicit task linkage (e.g., a, d) while remaining cautious about untested policies for optional sections (x, y, e, f).

## Purpose
Determines required onboarding sections based on policy and contextual factors.

## When to Use
When processing an onboarding work order with the five defined facts.

## Inputs / Expected Context
- `cohort_training`: Whether the employee will attend cohort training
- `company_equipment`: Whether the company will issue equipment
- `cross_city_move`: Whether the employee is moving from another city
- `support_requested`: Whether the employee has requested relocation support
- `normally_remote`: Whether the employee usually works remotely

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
Add section "d" (Equipment handover) if `cross_city_move` is true, regardless of `company_equipment`.
Add section "x" (Referral award) and "y" (Anniversary benefit) by default for new hires.
Skip sections "e" (Relocation support) and "f" (Remote access) unless explicitly required by policy.

## Verification
Confirm sections "a", "d", "x", and "y" are included in the draft before proceeding.

## Constraints / Guardrails
- Section "a" (Appointment) is always required
- Section "d" (Equipment handover) is required for cross-city moves
- Sections "x" and "y" are assumed for new hires unless policy specifies otherwise

## Output
Sections "a" (Appointment), "d" (Equipment handover), "x" (Referral award), and "y" (Anniversary benefit) added to the onboarding work order
