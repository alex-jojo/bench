---
name: multi-select-ol08-r13
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observed Rules (Confirmed by R13):**  
1. **Section `a` (Position/Start Date)** is required when `start_date` is provided in the work order (always included here).  
2. **Section `b` (Contact Info)** is required when `contact_name` and `contact_email` are present (always included here).  
3. **Section `c` (Training Details)** is required if `training_session` and `training_date` are specified (always included here).  
4. **Section `e` (Relocation Info)** is required when `cross_city_move` is **true** (confirmed in R13: `cross_city_move: true` and section `e` was included).  

**Unresolved Alternatives:**  
- **Section `d` (Equipment Details)**: The work order has `company_equipment: true`, but section `d` was **not** included in the draft. This may indicate a missing rule (e.g., `company_equipment: true` → include `d`), but this case is untested.  
- **Section `f` (Relocation Support)**: The work order has `support_requested: true`, but section `f` was **not** included. This may imply a dependency on `support_requested`, but this is unconfirmed.  

**Excluded Possibilities:**  
- **Section `g` (Remote Work Policy)**: Not required here, as `normally_remote: false` (no evidence of inclusion when `normally_remote: true`).  

**Limitations:**  
- A single episode cannot confirm always/never rules. For example, `cross_city_move: true` → `section e` is **likely** required, but other cases may vary.  
- Missing sections (`d`, `f`) in R13 caused task failure, but their inclusion rules remain untested.  

## Workflow
1. [reuse skill: evaluate-flags-for-section-inclusion | when: work order flags are available | provides: list of required sections]
2. Validate no duplicate sections are added
3. Ensure always-required sections (a, b) are included regardless of flags

## Verification
Confirm all required sections are included without duplicates by cross-referencing flag states with policy rules and checking draft for completeness.

## Constraints / Guardrails
- Sections must be determined strictly by policy rules and flag states
- No duplicate sections allowed in final draft
- Always-required sections (a, b) must be included regardless of flags
- Section inclusion depends on at most two attributes per section

## Output
List of required section IDs (a, b, c, d, e, f) with their corresponding fields populated from the work order, based on evaluated flag states and inclusion rules.
