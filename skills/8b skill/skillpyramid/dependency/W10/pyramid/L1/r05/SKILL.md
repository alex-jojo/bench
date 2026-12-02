---
name: dependency-w10-r05
description: |
  Provisional Skill: Product-Luma Assembly Workflow with Direct Tool Application
---

### Provisional Skill: Product-Luma Assembly Workflow with Direct Tool Application  
**Supported Rules**:  
- **Core Formation**: `form_core` is required to produce the formed core output.  
- **Assembly Dependency**: `assemble_unit` depends on `form_core` (produced by `form_core`) and `treat_core` (already in starting stock).  
- **Submission**: `finish_work_order` accepts the assembled unit as the qualified product-luma deliverable.  

**Observations**:  
- The trajectory successfully completes the work order in 4 steps, using `form_core` → `assemble_unit` → `finish_work_order`.  
- `inspect` confirms `form_core` is available, validating the prerequisite for `assemble_unit`.  
- The treated core (`treat_core`) was already present in starting stock, eliminating the need to process it.  

**Untested Possibilities**:  
- Other tools like `calibrate_bench` or `shape_joint` may be optional or required in different contexts, but this instance does not require them.  
- Alternative workflows involving `tune_unit` or `package_unit` are not ruled out but are irrelevant to the product-luma acceptance rule.  

**Reservations**:  
- This sequence assumes `assemble_unit` is sufficient for product-luma acceptance. Other deliverables (e.g., packaging) might require additional steps.  
- The absence of errors in the trajectory does not confirm this is the only valid path, but it is a confirmed working sequence.

**Workflow**:  
1. **Inspect** to confirm `treat_core` is available in `starting_stock` (via `[reuse skill: direct-tool-application | when: treat_core available | provides: treat_core]`).  
2. **Apply `form_core`** directly since its input is confirmed available (via `[reuse skill: direct-tool-application | when: form_core input available | provides: form_core]`).  
3. **Assemble Unit**: Use `assemble_unit` with `form_core` and `treat_core` as inputs.  
4. **Submit**: Use `finish_work_order` to complete the product-luma deliverable.

**Verification**:  
- Confirm `form_core` and `treat_core` appear in `available_outputs` after execution.  
- Ensure no missing prerequisites (e.g., `calibrate_bench` for `form_core`) are required for the tool.  

**Constraints / Guardrails**:  
- The input for `form_core` must be explicitly present in `starting_stock`; otherwise, the tool cannot be applied directly.  
- Single-use: Repeating the tool after success scrapes the workpiece.  
- Only applicable to tools with direct outputs (e.g., `form_core`, `treat_core`).
