---
name: dependency-w07-r09
description: |
  Execute product delivery workflow by reusing direct tool execution for core and joint operations
---

### Product Delivery Workflow with Direct Tool Execution  
**Purpose**  
Streamline product delivery by reusing direct tool execution for required operations, ensuring efficient workflow without intermediate steps.  

**When to Use**  
For product delivery orders requiring `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit`, with all prerequisites satisfied via starting_stock or prior processing.  

**Inputs / Expected Context**  
- `available_outputs` containing `treat_core` (from starting_stock), `activated_joint` (from starting_stock), and any other required outputs.  
- No missing prerequisites for the listed tools.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: form_core prerequisites are met | provides: form_core]  
2. [reuse skill: direct-tool-execution | when: shape_joint prerequisites are met | provides: shape_joint]  
3. [reuse skill: direct-tool-execution | when: assemble_unit prerequisites are met | provides: assemble_unit]  
4. [reuse skill: direct-tool-execution | when: calibrate_bench prerequisites are met | provides: calibrate_bench]  
5. [reuse skill: direct-tool-execution | when: tune_unit prerequisites are met | provides: tune_unit]  
6. [reuse skill: direct-tool-execution | when: package_unit prerequisites are met | provides: package_unit]  
7. Run `deliver` to submit the final product.  

**Verification**  
Confirm all tool outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are in `available_outputs` before executing `deliver`.  

**Constraints / Guardrails**  
- Processing is single-use; repeating a completed operation scraps the workpiece.  
- Requires explicit confirmation of prerequisites via `inspect` before each tool execution.  

**Output**  
The final delivered product, with all required outputs (`assemble_unit`, `package_unit`) available for acceptance.
