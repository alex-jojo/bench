---
name: dependency-w06-r16
description: |
  Provisional Skill: Tuning-Station Output Dependency with Direct Execution
---

### Provisional Skill: Tuning-Station Output Dependency with Direct Execution

**Purpose**  
Produce `output:tune_unit` by either executing required preparatory steps or directly invoking the `tune_unit` tool when prerequisites are satisfied.

**When to Use**  
- When the target output is `output:tune_unit`.  
- When starting_stock contains all prerequisites for `tune_unit` or its preparatory steps.  

**Inputs / Expected Context**  
- Starting_stock must include all prerequisites for `tune_unit` or its preparatory steps (e.g., `output:shape_joint`, `output:calibrate_bench`, `output:form_core`).  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: prerequisites met in starting_stock | provides: output:tune_unit].  
2. If direct execution fails (prerequisites not met):  
   a. Execute `shape_joint` (produces `output:shape_joint`).  
   b. Execute `calibrate_bench` (produces `output:calibrate_bench`).  
   c. Execute `form_core` (produces `output:form_core`).  
3. Attempt to execute `tune_unit` after completing preparatory steps.  

**Verification**  
- Confirm `available_outputs` includes `output:tune_unit` or intermediate outputs from preparatory steps.  
- Validate that prerequisites for `tune_unit` are met or that direct execution was triggered.  

**Constraints / Guardrails**  
- Direct execution only valid when prerequisites are explicitly met in starting_stock.  
- Single-use: Repeating the tool after success scraps the workpiece.  
- Cannot be applied to tools requiring intermediate steps (e.g., `assemble_unit`, `package_unit`).  

**Output**  
- `output:tune_unit` if prerequisites are met or preparatory steps are completed.
