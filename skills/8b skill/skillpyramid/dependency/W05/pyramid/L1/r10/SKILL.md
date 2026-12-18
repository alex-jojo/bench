---
name: dependency-w05-r10
description: |
  Sequential Processing for Product Delivery with Modular Reuse
---

### Sequential Processing for Product Delivery with Modular Reuse  
**Supported Rules:**  
1. [reuse skill: treat-core-formation | when: treat_core | provides: treated core] must precede `form_core` (observed in step 1→2).  
2. `activate_joint` (starting stock) is a prerequisite for `shape_joint` (step 3).  
3. `calibrate_bench` (step 4) must occur after core and joint processing (steps 1–3).  
4. `assemble_unit` (step 5) and `tune_unit` (step 6) follow calibration.  
5. `package_unit` (step 7) requires all prior steps (steps 1–6) to complete.  
6. `deliver` (step 8) necessitates all outputs from steps 1–7.  

**Applicability:**  
This sequence is valid for product delivery orders requiring `delivered` as the target. The starting stock’s `activate_joint` enables `shape_joint` without additional steps.  

**Unresolved Cases:**  
- Could `calibrate_bench` be performed earlier than `form_core`? The evidence does not rule this out, but the observed trajectory prioritizes core treatment before calibration.  
- If `assemble_unit` or `tune_unit` were omitted, the final product might fail acceptance (untested).  
- Independent operations (e.g., `calibrate_bench` vs. `shape_joint`) could theoretically be reordered, but the observed trajectory enforces a linear flow.  

**Evidence Rules Out:**  
- Repeating steps (e.g., reusing `treat_core`) would scrap the workpiece (per public instructions).  
- Skipping `package_unit` would prevent delivery (terminal step requires all outputs).  

**Note:** This skill is derived from a single successful trajectory and cannot establish universal rules. Other workflows may exist under different constraints.
