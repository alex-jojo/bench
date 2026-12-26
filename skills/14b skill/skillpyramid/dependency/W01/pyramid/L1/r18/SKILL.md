---
name: dependency-w01-r18
description: |
  Provisional Skill: **Core Treatment and Joint Shaping for Product-Luma Assembly** with Direct Tool Execution
---

### Provisional Skill: **Core Treatment and Joint Shaping for Product-Luma Assembly**

**Observed Conditions:**  
- The trajectory successfully completed `treat_core`, `shape_joint`, `calibrate_bench`, and `form_core` before attempting submission.  
- Available outputs at submission included `output:activate_joint`, `output:shape_joint`, `output:treat_core`, `output:calibrate_bench`, and `output:form_core`.  
- Submission via `finish_work_order` failed with `publication_rejected`, indicating incomplete fulfillment of product-luma acceptance rules.  

**Supported Rules:**  
1. **Core Processing Sequence:** `treat_core` and `form_core` are required steps for product-luma, as their outputs were present in the final state.  
2. **Fixture Calibration:** `calibrate_bench` is a prerequisite for assembly or tuning steps (observed in the trajectory but not confirmed as sufficient for submission).  
3. **Joint Preparation:** `shape_joint` precedes `activate_joint` (already present in starting_stock), suggesting joint shaping is a preparatory step.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** The trajectory did not test whether `assemble_unit`, `tune_unit`, or `package_unit` are required for product-luma acceptance. These tools were unused, though their outputs might be necessary for the final product.  
- **Ruled Out:** The combination of `treat_core`, `shape_joint`, `calibrate_bench`, and `form_core` alone is insufficient for submission, as evidenced by the `publication_rejected` outcome.  

**Unresolved Cases:**  
- The exact acceptance rules for `product-luma` are not fully specified. The failure could stem from missing outputs (e.g., `assemble_unit`, `package_unit`) or incomplete processing order.  
- The role of `activate_joint` (already present in starting_stock) in the final product remains ambiguous.  

**Alternative Explanations Preserved:**  
- Product-luma might require a different sequence of operations (e.g., `calibrate_bench` after assembly).  
- The `publication_rejected` could reflect a resource constraint (e.g., insufficient work_units for final packaging).  

**Applicability:**  
This skill applies to tasks requiring core treatment, joint shaping, and fixture calibration as preparatory steps. Further testing is needed to confirm dependencies on assembly, tuning, or packaging for product-luma.

## Workflow
1. [reuse skill: direct-tool-execution | when: core treatment, joint shaping, fixture calibration, or core forming required | provides: output:treat_core, output:shape_joint, output:calibrate_bench, output:form_core]  
2. Confirm output availability via inspection  
3. Submit via finish_work_order when the target output is achieved  

## Verification
- Output is available in available_outputs after each tool execution  
- No missing_processing_prerequisite errors during execution of direct-tool-execution steps  

## Constraints / Guardrails
- Only applicable for tools that produce single outputs without dependencies  
- Cannot be used for operations requiring intermediate steps or prerequisites  
- Repeating the operation scrapps the workpiece  

## Output
The specific outputs produced by the executed tools: `output:treat_core`, `output:form_core`, `output:shape_joint`, `output:calibrate_bench`
