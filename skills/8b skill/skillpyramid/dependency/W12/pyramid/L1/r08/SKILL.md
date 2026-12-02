---
name: dependency-w12-r08
description: |
  Provisional Skill: Product Delivery Workflow with Direct Tool Execution
---

### Provisional Skill: Product Delivery Workflow with Direct Tool Execution  
**Purpose**  
Execute a product delivery workflow by directly invoking terminal tools from starting stock and completing required operations in sequence.  

**When to Use**  
- When delivering a product requiring direct tool execution for shape_joint, calibrate_bench, and final submission.  
- When starting stock includes `output:treat_core`, `output:form_core`, and `output:activate_joint`.  

**Inputs / Expected Context**  
- Starting stock: `output:treat_core`, `output:form_core`, `output:activate_joint`.  
- Required tools: `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`, `deliver`.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: shape_joint | provides: shape_joint]  
2. `assemble_unit` (produces `output:assemble_unit`)  
3. [reuse skill: direct-tool-execution | when: calibrate_bench | provides: calibrate_bench]  
4. `tune_unit` (produces `output:tune_unit`)  
5. `package_unit` (produces `output:package_unit`)  
6. `deliver` (submit for delivery acceptance).  

**Verification**  
- Confirm all outputs from steps 1–6 and starting stock are available via `inspect`.  
- Validate delivery acceptance by checking terminal success diagnostics.  

**Constraints / Guardrails**  
- Steps must execute in order; deviations cause missing outputs.  
- No repeated operations (e.g., `shape_joint` twice) to avoid workpiece scrap.  
- Starting stock prerequisites (`treat_core`, `form_core`, `activate_joint`) must be present.  

**Output**  
- Delivered product with all required outputs: `output:assemble_unit`, `output:tune_unit`, `output:package_unit`, and starting stock components.
