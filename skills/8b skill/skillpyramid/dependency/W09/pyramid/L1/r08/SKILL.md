---
name: dependency-w09-r08
description: |
  Sequential Processing for Product Delivery using Direct Tool Execution
---

### Sequential Processing for Product Delivery  
**Purpose**  
Execute a series of direct tool operations in a required order to meet delivery acceptance rules, leveraging reusable atomic operations.  

**When to Use**  
- When starting with `treated_core`, `formed_core`, and `assemble_unit` in the workpiece.  
- When the delivery acceptance rule requires the sequence `activate_joint → shape_joint → calibrate_bench → tune_unit → package_unit → deliver`.  

**Inputs / Expected Context**  
- Starting stock includes `treated_core`, `formed_core`, and `assemble_unit`.  
- All prerequisites for each tool in the sequence are confirmed via `inspect` (e.g., `activate_joint` requires `assemble_unit`).  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: activate_joint | provides: activate_joint]  
2. [reuse skill: direct-tool-execution | when: shape_joint | provides: shape_joint]  
3. [reuse skill: direct-tool-execution | when: calibrate_bench | provides: calibrate_bench]  
4. [reuse skill: direct-tool-execution | when: tune_unit | provides: tune_unit]  
5. [reuse skill: direct-tool-execution | when: package_unit | provides: package_unit]  
6. Use `deliver` to submit the final product after all outputs are available.  

**Verification**  
- Confirm `activate_joint`, `shape_joint`, `calibrate_bench`, `tune_unit`, and `package_unit` are in `available_outputs` after each step.  
- Ensure `deliver` succeeds only when all intermediate outputs are present.  

**Constraints / Guardrails**  
- **Order-Sensitive**: Steps must follow the exact sequence; skipping `calibrate_bench` or `tune_unit` will fail delivery.  
- **Prerequisite-Driven**: Each tool execution depends on prior outputs (e.g., `shape_joint` requires `activate_joint`).  
- **No Redundancy**: Avoid executing tools without verified prerequisites to prevent irreversible failure.  

**Output**  
- A fully assembled and packaged product ready for delivery via the `deliver` tool.
