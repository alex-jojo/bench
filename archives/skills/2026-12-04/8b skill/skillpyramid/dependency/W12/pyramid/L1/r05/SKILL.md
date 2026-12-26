---
name: dependency-w12-r05
description: |
  Skill: Product-orion Acceptance Workflow with Direct Tool Execution
---

### Skill: Product-orion Acceptance Workflow with Direct Tool Execution  
**Purpose**  
Complete a product-orion order by executing required tools directly from starting stock, bypassing intermediate steps, and ensuring all acceptance criteria are met.  

**When to Use**  
- When the product-orion acceptance rule requires direct tool execution (e.g., `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`) without prerequisites.  
- When `treat_core` is already in starting stock, eliminating the need for processing.  

**Inputs / Expected Context**  
- Starting stock must include `treat_core` (pre-processed) and all tool-specific inputs for direct execution.  
- The workpiece must have access to the `direct-tool-execution` skill for terminal operations.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: form_core | provides: form_core]  
2. [reuse skill: direct-tool-execution | when: activate_joint | provides: activate_joint]  
3. [reuse skill: direct-tool-execution | when: shape_joint | provides: shape_joint]  
4. [reuse skill: direct-tool-execution | when: calibrate_bench | provides: calibrate_bench]  
5. Execute `assemble_unit` using the completed `form_core` output.  
6. Execute `tune_unit` using the completed `assemble_unit` output.  
7. Submit using `finish_work_order` for local targets or `deliver` for product/delivery orders.  

**Verification**  
- Confirm `form_core`, `activate_joint`, `shape_joint`, and `calibrate_bench` outputs are available via `inspect`.  
- Ensure `assemble_unit` and `tune_unit` complete successfully.  
- Validate submission tool (`finish_work_order` or `deliver`) is applied after all required outputs.  

**Constraints / Guardrails**  
- Only applicable when `treat_core` is pre-existing in starting stock.  
- Cannot replace non-terminal steps like `assemble_unit` or `tune_unit` with direct execution.  
- Requires `direct-tool-execution` skill for terminal operations.  

**Output**  
- Completed product-orion workflow with all required outputs: `form_core`, `assemble_unit`, `activate_joint`, `shape_joint`, `calibrate_bench`, and `tune_unit`.
