---
name: dependency-w04-r17
description: |
  Provisional Skill: `package_unit_requires_tune_unit` with core preparation prerequisite
---

### Provisional Skill: `package_unit_requires_tune_unit` with core preparation prerequisite

**Purpose**  
Ensure `package_unit` execution by first completing core preparation and tuning steps, then verifying prerequisites before attempting packaging.

**When to Use**  
- When `package_unit` fails due to missing `tune_unit` output.  
- When workflows require core preparation as a prerequisite for tuning and packaging.  

**Inputs / Expected Context**  
- Starting stock with raw core material (no prior processing).  
- No pre-existing `output:treat_core` or `output:form_core`.  
- No `output:tune_unit` available for packaging.  

**Workflow**  
1. [reuse skill: core-preparation-sequence | when: core not treated/formed | provides: treated and formed core]  
2. Execute `tune_unit` to produce `output:tune_unit`.  
3. Confirm `tune_unit` is available via `inspect` before attempting `package_unit`.  
4. Execute `package_unit` using the tuned unit.  

**Verification**  
- `inspect` confirms `output:tune_unit` and `output:form_core` are present.  
- `episode_completed_operations` lists `core-preparation-sequence`, `tune_unit`, and `package_unit` as completed.  

**Constraints / Guardrails**  
- Core preparation must complete before tuning; no shortcuts.  
- Reusing `core-preparation-sequence` avoids redundant core processing.  
- Does not include calibration or joint activation steps.  

**Output**  
- `output:package_unit` as final product, requiring prior core treatment, formation, and tuning.
