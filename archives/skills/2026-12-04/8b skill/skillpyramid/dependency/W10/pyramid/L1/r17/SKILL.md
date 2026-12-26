---
name: dependency-w10-r17
description: |
  Provisional Skill: Packaging-Station Output Dependency with Direct Tool Reuse
---

### Provisional Skill: Packaging-Station Output Dependency with Direct Tool Reuse

**Purpose**  
Address packaging-station output dependencies by reusing the direct-tool-application skill when inputs are available.

**When to Use**  
- When `package_unit` requires unobserved prerequisites  
- When `assemble_unit`, `calibrate_bench`, or other tools have been successfully executed  
- When `starting_stock` contains necessary inputs for direct tool application  

**Inputs / Expected Context**  
- `starting_stock` containing `treat_core`, `form_core`, or other prerequisites  
- Completed outputs from `activate_joint`, `shape_joint`, `assemble_unit`, or `calibrate_bench`  
- A work order targeting `output:package_unit`  

**Workflow**  
1. **Inspect** to confirm `starting_stock` contains required inputs (e.g., `treat_core`, `form_core`).  
2. **Reuse** [reuse skill: direct-tool-application | when: package_unit input is available | provides: package_unit output] to apply the tool directly.  
3. **Reinspect** to verify `package_unit` output is in `available_outputs`.  
4. **Submit** via `deliver` for product orders or `finish_work_order` for local targets.  

**Verification**  
- Confirm `package_unit` output appears in `available_outputs` after execution.  
- Ensure no missing prerequisites (e.g., `tune_unit`, `inspect`) are required for the tool.  

**Constraints / Guardrails**  
- The input must be explicitly present in `starting_stock`; otherwise, the tool cannot be applied.  
- Single-use: Repeating the tool after success scrapes the workpiece.  
- Only applicable when `package_unit` prerequisites are resolved through prior steps.  

**Output**  
The `package_unit` output ready for submission, leveraging direct tool application when inputs are available.
