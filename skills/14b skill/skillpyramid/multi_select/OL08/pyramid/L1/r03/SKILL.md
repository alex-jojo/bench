---
name: multi-select-ol08-r03
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (from trajectory R03):**  
- **Sections `a` and `b`** were included regardless of flag states. These likely correspond to **mandatory baseline sections** (e.g., position/start date and contact details).  
- **Section `e`** (relocation support details) was included because `support_requested` was **true**.  

**Policy Alignment:**  
- **Always required:** Sections `a` and `b` (basic employee info).  
- **Conditionally required:** Section `e` when `support_requested` is **true**.  

**Unresolved Alternatives:**  
- The absence of sections for `company_equipment` (true) or `cross_city_move` (false) suggests these flags may not directly trigger section inclusion in this policy. However, this case does not test whether other flags (e.g., `company_equipment`) might require additional sections.  
- No evidence confirms whether `normally_remote` or `cohort_training` affect section inclusion.  

**Evidence-Based Rules:**  
- ✅ **Include `e`** if `support_requested` is **true** (observed in R03).  
- ❌ **Exclude `e`** if `support_requested` is **false** (not tested here).  
- ⚠️ **Do not assume** other flags (e.g., `company_equipment`) require sections; this case does not confirm or refute such links.  

**Limitations:**  
This single example cannot establish **always/never** rules for other flags. Alternative explanations (e.g., `cross_city_move` influencing `e`) remain possible but untested.

# Provisional Skill: Onboarding Section Inclusion Rules

## Purpose
Determine required onboarding letter sections using predefined flag-to-section mappings, with baseline sections always included.

## When to Use
When analyzing work order flags to identify mandatory and conditional sections for the onboarding letter draft.

## Inputs / Expected Context
- Work order with attribute flags (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)
- Section inclusion policy rules (always-required sections and conditional triggers)

## Workflow
1. [reuse skill: evaluate-flags-for-section-inclusion | when: flag evaluation needed | provides: section inclusion list]
2. Validate output includes always-required sections `a` and `b` regardless of flag states
3. Confirm conditional sections (e.g., `e` for `support_requested`=true) are included as per policy
4. Verify no duplicate sections are present in the evaluated list

## Verification
Cross-reference the evaluated section list with work order flags and policy rules to ensure completeness and accuracy.

## Constraints / Guardrails
- Always-required sections (`a`, `b`) must be explicitly included in the evaluation output
- Conditional sections must align with documented policy rules
- No duplicate sections allowed in final output

## Output
List of required section IDs (a, b, c, d, e, f) determined through flag evaluation, with baseline sections guaranteed to be included
