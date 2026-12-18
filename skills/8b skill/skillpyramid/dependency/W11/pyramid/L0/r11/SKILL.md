---
name: dependency-w11-r11
description: |
  Provisional Skill: Core Formation Dependency
---

### Provisional Skill: Core Formation Dependency  
**Supported Rule**: The `form_core` tool requires the `treat_core` output as a prerequisite.  
**Applicability**: This rule applies when the target is to produce `output:form_core` and the `treat_core` output has not been generated prior to attempting `form_core`.  
**Observed Evidence**:  
- The trajectory failed at `form_core` with a `missing_processing_prerequisite` error, despite having `output:shape_joint`, `output:calibrate_bench`, and `output:tune_unit` available.  
- The `treat_core` output was not completed in the sequence, suggesting it is a required input for `form_core`.  
**Unresolved Cases**:  
- The dependency chain between `treat_core` and `form_core` is inferred but not explicitly documented in the tool descriptions. Other untested possibilities (e.g., `assemble_unit` or `package_unit` as prerequisites) remain unresolved.  
**Alternative Explanations**:  
- The failure might stem from unobserved resource constraints (e.g., work units) or hidden dependencies not captured in the tool's stated rules.  
- The `form_core` tool could require additional outputs not listed in the trajectory (e.g., `activate_joint` or `calibrate_bench`), though the current evidence points to `treat_core` as the critical missing prerequisite.  

This skill is provisional and should be validated against further instances to confirm the necessity of `treat_core` for `form_core`.
