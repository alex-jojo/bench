---
name: product-nova-acceptance
description: |
  Skill: Product Nova Acceptance Workflow
---

### Skill: Product Nova Acceptance Workflow  
**Supported Rules**:  
- **Core Preparation**: `form_core` and `treat_core` are prerequisites (already supplied).  
- **Joint Processing**: `shape_joint` and `activate_joint` must precede `assemble_unit` to produce a valid assembly.  
- **Final Tuning**: `tune_unit` is required before submission to ensure compliance.  
- **Submission**: `finish_work_order` is the sole valid tool for product acceptance, requiring all intermediate outputs.  

**Observations**:  
- The trajectory successfully completes 4 new outputs (`activate_joint`, `shape_joint`, `assemble_unit`, `tune_unit`) using 4 work units, aligning with the target `product-nova` acceptance rule.  
- The sequence avoids redundant steps (e.g., `calibrate_bench` or `package_unit` are unused, consistent with the starting stock and target).  
- Inspection (`inspect`) is not invoked, but the terminal submission confirms all required outputs are met without explicit verification.  

**Unresolved Cases**:  
- **Alternative Path**: Could `tune_unit` be omitted if `assemble_unit` alone sufficed? The evidence rules this out, as the terminal submission requires `tune_unit` to meet the product-nova criteria.  
- **Tool Redundancy**: `deliver` is unused, but the `finish_work_order` tool is explicitly designated for product submission in this context.  

**Applicability**: Valid for product orders requiring `form_core`, `treat_core`, and the four processed outputs in sequence. Does not apply to local orders or delivery workflows.

## Workflow
1. [reuse skill: direct-tool-execution | when: form_core is available | provides: form_core output]  
2. [reuse skill: direct-tool-execution | when: treat_core is available | provides: treat_core output]  
3. [reuse skill: direct-tool-execution | when: shape_joint is available | provides: shape_joint output]  
4. [reuse skill: direct-tool-execution | when: activate_joint is available | provides: activate_joint output]  
5. [reuse skill: direct-tool-execution | when: assemble_unit is available | provides: assemble_unit output]  
6. [reuse skill: direct-tool-execution | when: tune_unit is available | provides: tune_unit output]  
7. Use `finish_work_order` to submit the completed product for acceptance.
