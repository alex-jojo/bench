---
name: multi-select-ol08-r11
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules (Delegated Evaluation)
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules:**  
[reuse skill: evaluate-flags-for-section-inclusion | when: evaluating work order flags against section inclusion rules | provides: determine required sections for the onboarding letter]  

**Citations:**  
- Trajectory R11 (task_success: true) confirms inclusion of sections a, b, c, e, f under the observed flags.  
- No conflicting evidence found in this episode.  

**Note:** Section inclusion logic is now delegated to the shared `evaluate-flags-for-section-inclusion` skill, which applies predefined policies to flag states. This skill retains contextual workflows for rule application but relies on the shared capability for core evaluation.  

**Unresolved Alternatives:**  
- The role of `referral_code` or `handover_method` in section inclusion remains unspecified and requires further policy clarification.  

**Constraints:**  
- Section inclusion depends on at most two attributes per section (as enforced by the shared skill).  
- Always-required sections (a, b) must be included regardless of flags (handled by shared logic).  

---  
# Onboarding Letter Section Inclusion Rules (Delegated Evaluation)

## Purpose  
Delegate evaluation of work order flags against predefined section inclusion policies to determine required sections for the onboarding letter.

## When to Use  
During onboarding letter generation when evaluating which sections to include based on the employee's work order attributes.

## Inputs / Expected Context  
- Work order with attribute flags (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)  
- Section inclusion policy rules mapping flags to required sections (managed by shared skill)  

## Workflow  
1. Delegate flag evaluation to `evaluate-flags-for-section-inclusion` skill  
2. Accept output list of required sections (a, b, c, d, e, f) with their corresponding fields  
3. Validate draft for completeness and duplicate sections  
4. Finalize letter with required sections  

## Verification  
Confirm all required sections are included without duplicates by cross-referencing flag states with policy rules enforced by the shared skill.  

## Constraints / Guardrails  
- Sections must be determined strictly by policy rules and flag states (enforced by shared skill)  
- No duplicate sections allowed in final draft  
- Always-required sections (a, b) must be included regardless of flags (handled by shared logic)  

## Output  
List of required section IDs (a, b, c, d, e, f) with their corresponding fields populated from the work order, based on evaluated flag states and inclusion rules enforced by the shared skill.
