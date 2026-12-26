---
name: dependency-w01-r10
description: |
  Provisional Skill: **Product-Nova Assembly Sequence** with direct tool execution reuse
---

### Provisional Skill: **Product-Nova Assembly Sequence**

**Established Rules from Observations:**  
[reuse skill: direct-tool-execution | when: tool execution required | provides: single-output tool result]  
- To produce a qualified `product-nova`, the following sequence of operations is required:  
  `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `finish_work_order`.  
- All outputs from these steps (`output:treat_core`, `output:form_core`, `output:activate_joint`, `output:shape_joint`, `output:calibrate_bench`, `output:assemble_unit`, `output:tune_unit`) must be completed before submission.  
- The `finish_work_order` tool is the correct submission method for this target, not `deliver`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether steps like `calibrate_bench` or `tune_unit` could be reordered or omitted if dependencies are not strictly sequential (e.g., if `assemble_unit` could precede `tune_unit`).  
- **Ruled Out:**  
  - Reusing incomplete or missing outputs (e.g., attempting `assemble_unit` without prior `form_core` or `treat_core`).  
  - Submitting before all seven required outputs are generated (the terminal state confirms all were completed).  

**Constraints & Alternatives:**  
- The sequence reflects the observed minimal path for this instance, but dependencies are inferred from the order of completed operations. Independent operations (e.g., `calibrate_bench`) may have parallelizable steps not tested here.  
- Alternative paths (e.g., `tune_unit` before `assemble_unit`) remain unverified but are not excluded by the evidence.  

**Preserved Scope:**  
- This skill applies to the specific `product-nova` target in this instance. Generalization to other products or targets requires further testing.
