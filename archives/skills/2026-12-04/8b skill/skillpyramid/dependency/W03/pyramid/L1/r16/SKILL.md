---
name: dependency-w03-r16
description: |
  Handle packaging-station output dependencies via direct tool execution
---

### Packaging-Station Output Dependency with Direct Tool Execution  
**Purpose**  
Address packaging-station output dependency by executing required tools directly when prerequisites are missing.  

**When to Use**  
For work orders targeting `package_unit` where critical prerequisites (e.g., `assemble_unit`, `treat_core`) are incomplete, but direct tool execution is feasible.  

**Inputs / Expected Context**  
- Starting stock containing partial outputs like `treat_core`, `activate_joint`, or `shape_joint`  
- Missing prerequisites for `package_unit` (e.g., `assemble_unit`)  
- A valid tool name (e.g., `treat_core`, `activate_joint`, `calibrate_bench`)  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: missing prerequisites | provides: direct tool output]  
2. Verify output availability via inspection.  
3. Proceed with subsequent steps if prerequisites are fulfilled; otherwise, reattempt with updated context.  

**Verification**  
Confirm the tool's output (e.g., `output:treat_core`, `output:activate_joint`, `output:calibrate_bench`) is available in `available_outputs` before proceeding.  

**Constraints / Guardrails**  
- Direct tool execution is atomic and bypasses prerequisites.  
- Only tools with direct output generation (no intermediate steps) are valid.  
- Cannot fulfill `package_unit` without completing all prerequisites in its acceptance rule.  

**Output**  
The target output of the executed tool (e.g., `output:treat_core`, `output:activate_joint`, `output:calibrate_bench`)
