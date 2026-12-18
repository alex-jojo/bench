---
name: dependency-w06-r19
description: |
  Assemble product-vela using direct tool execution for prerequisites
---

### Product-Vela Assembly with Direct Tool Execution

**Purpose**  
Produce product-vela by executing tools directly when their prerequisites are satisfied in starting_stock, bypassing intermediate steps.

**When to Use**  
- When starting_stock contains treated core and all required tool prerequisites.  
- For assembling product-vela with direct execution of form_core, activate_joint, shape_joint, and assemble_unit.  

**Inputs / Expected Context**  
- Starting_stock includes treated core (from `treat_core`).  
- All tools (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`) have prerequisites met in starting_stock.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: form_core prerequisites are met | provides: form_core output]  
2. [reuse skill: direct-tool-execution | when: activate_joint prerequisites are met | provides: activate_joint output]  
3. [reuse skill: direct-tool-execution | when: shape_joint prerequisites are met | provides: shape_joint output]  
4. [reuse skill: direct-tool-execution | when: assemble_unit prerequisites are met | provides: assemble_unit output]  
5. Submit assembled unit for delivery acceptance.  

**Verification**  
- Confirm `available_outputs` includes `output:form_core`, `output:activate_joint`, `output:shape_joint`, and `output:assemble_unit`.  
- Validate no prerequisites were missing in starting_stock.  

**Constraints / Guardrails**  
- Only valid when all tool prerequisites are explicitly met in starting_stock.  
- Single-use: Repeating steps after success scraps the workpiece.  
- Cannot be applied to tools requiring intermediate steps (e.g., `calibrate_bench`, `tune_unit`).  

**Output**  
- Assembled unit ready for delivery acceptance.
