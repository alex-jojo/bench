---
name: dependency-w12-r19
description: |
  Core Assembly and Calibration for Product-orion with Direct Tool Execution
---

### Core Assembly and Calibration for Product-orion

**Purpose**  
Complete product-orion workflow by executing required tools directly from starting stock, bypassing intermediate steps.  

**When to Use**  
- When product-orion requires `assemble_unit` and `calibrate_bench` as prerequisites.  
- When direct tool execution is valid for core operations (e.g., `form_core`, `treat_core`).  

**Inputs / Expected Context**  
- Starting stock must include `form_core` and `treat_core`.  
- Tools `treat_core`, `form_core`, `activate_joint`, `shape_joint`, and `calibrate_bench` must be executable directly.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: activate_joint | provides: activate_joint]  
2. [reuse skill: direct-tool-execution | when: shape_joint | provides: shape_joint]  
3. [reuse skill: direct-tool-execution | when: calibrate_bench | provides: calibrate_bench]  
4. [reuse skill: direct-tool-execution | when: assemble_unit | provides: assemble_unit]  
5. Inspect to confirm all outputs are available.  
6. Submit using `finish_work_order` for local targets or `deliver` for product/delivery orders.  

**Verification**  
- Confirm `assemble_unit`, `calibrate_bench`, and core outputs (`form_core`, `treat_core`) are present via `inspect`.  
- Ensure no intermediate steps (e.g., calibration before assembly) were required.  

**Constraints / Guardrails**  
- Only applicable when tools can be executed directly (no hidden prerequisites).  
- Cannot be used if tools require intermediate steps (e.g., `tune_unit` before `package_unit`).  
- Starting stock must satisfy all tool-specific input requirements.  

**Output**  
- Required outputs for product-orion: `assemble_unit`, `calibrate_bench`, `form_core`, and `treat_core`.
