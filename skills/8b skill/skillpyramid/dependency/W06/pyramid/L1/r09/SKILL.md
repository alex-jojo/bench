---
name: dependency-w06-r09
description: |
  Sequential Processing for Product Delivery with Direct Tool Execution
---

### Sequential Processing for Product Delivery with Direct Tool Execution  
**Supported Rules:**  
1. **Core Formation and Joint Preparation:** `form_core` and `shape_joint` must precede `assemble_unit` to produce the required outputs (`form_core`, `shape_joint`).  
2. **Assembly and Calibration:** `assemble_unit` and `calibrate_bench` are prerequisites for `tune_unit`, ensuring all components are integrated and calibrated.  
3. **Packaging Finalization:** `package_unit` requires all prior steps to complete, as it depends on the availability of `assemble_unit`, `tune_unit`, and other intermediate outputs.  
4. **Delivery Condition:** The `deliver` tool is applicable only when all outputs (`activate_joint`, `form_core`, `shape_joint`, `assemble_unit`, `treat_core`, `tune_unit`, `package_unit`) are available, and the workpiece meets the target.  

**Applicability:**  
- The observed trajectory validates that the sequence of operations (form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver) satisfies the product delivery acceptance rule.  
- Starting stock provides `activate_joint` and `treat_core`, allowing direct execution via `direct-tool-execution` for these tools.  

**Unresolved Cases:**  
- **Reordering Independence:** While the trajectory shows a specific order, the rules permit independent operations to be reordered (e.g., `calibrate_bench` might precede `assemble_unit` if dependencies allow).  
- **Alternative Paths:** If `calibrate_bench` or `tune_unit` were missing, the workflow would require additional steps, but this case does not test such scenarios.  

**Evidence Rules Out:**  
- Skipping `assemble_unit` or `tune_unit` would leave critical outputs missing, preventing successful delivery.  
- Reusing unprocessed outputs (e.g., `form_core` without `shape_joint`) is invalid, as the trajectory shows all steps are executed sequentially.  

**Preserved Alternatives:**  
- The skill does not assume `form_core` or `shape_joint` are always required, but the evidence here ties them to the successful outcome.  
- The `deliver` tool’s applicability depends on the full set of outputs, but no single step in this case establishes a "never" rule for partial completion.

## Workflow  
1. [reuse skill: direct-tool-execution | when: activate_joint prerequisites are met | provides: activate_joint output]  
2. [reuse skill: direct-tool-execution | when: treat_core prerequisites are met | provides: treat_core output]  
3. [reuse skill: direct-tool-execution | when: form_core prerequisites are met | provides: form_core output]  
4. [reuse skill: direct-tool-execution | when: shape_joint prerequisites are met | provides: shape_joint output]  
5. [reuse skill: direct-tool-execution | when: assemble_unit prerequisites are met | provides: assemble_unit output]  
6. [reuse skill: direct-tool-execution | when: calibrate_bench prerequisites are met | provides: calibrate_bench output]  
7. [reuse skill: direct-tool-execution | when: tune_unit prerequisites are met | provides: tune_unit output]  
8. [reuse skill: direct-tool-execution | when: package_unit prerequisites are met | provides: package_unit output]  
9. [reuse skill: direct-tool-execution | when: deliver prerequisites are met | provides: deliver output]  

## Constraints / Guardrails  
- Direct tool execution (`direct-tool-execution`) is only valid when prerequisites are explicitly met in starting_stock.  
- Sequential steps (`form_core`, `shape_joint`, `assemble_unit`, etc.) must be executed in the specified order unless dependencies allow reordering.  
- Repeating a completed operation scraps the workpiece.  
- `deliver` is only applicable when all required outputs are available.
