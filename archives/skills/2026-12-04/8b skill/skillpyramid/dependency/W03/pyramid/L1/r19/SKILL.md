---
name: dependency-w03-r19
description: |
  Provisional Skill: Core Formation and Treatment with Direct Tool Execution for Product-Luma Acceptance
---

### Provisional Skill: Core Formation and Treatment with Direct Tool Execution for Product-Luma Acceptance

**Purpose**  
Execute core formation and treatment operations using direct tool execution, while identifying missing steps for product-luma acceptance.

**When to Use**  
For tasks requiring core formation, treatment, and joint preparation, followed by validation of missing acceptance criteria.

**Inputs / Expected Context**  
- Available tools: `form_core`, `treat_core`, `shape_joint`, `activate_joint`, `tune_unit`  
- No prerequisites required for direct tool execution steps  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: form_core | provides: form_core output]  
2. [reuse skill: direct-tool-execution | when: treat_core | provides: treat_core output]  
3. [reuse skill: direct-tool-execution | when: shape_joint | provides: shape_joint output]  
4. [reuse skill: direct-tool-execution | when: activate_joint | provides: activate_joint output]  
5. [reuse skill: direct-tool-execution | when: tune_unit | provides: tune_unit output]  
6. Inspect `available_outputs` to verify core and joint operations are complete  
7. Validate if `assemble_unit` or `package_unit` outputs are missing for product-luma acceptance  

**Verification**  
Confirm `form_core`, `treat_core`, `shape_joint`, `activate_joint`, and `tune_unit` outputs are available via inspection. Check if additional outputs like `assemble_unit` or `package_unit` are required for acceptance.  

**Constraints / Guardrails**  
- Direct tool execution steps must be used as atomic operations with no prerequisites  
- Missing outputs like `assemble_unit` or `package_unit` may prevent product-luma acceptance  
- Ensure tool execution sequence aligns with any implicit dependencies (e.g., calibration)  

**Output**  
Core-formed and treated components, shaped/activated joints, and tuned unit. May require additional steps (`assemble_unit`, `package_unit`) for product-luma acceptance.
