---
name: dependency-w09-r20
description: |
  Provisional Skill: **Product Delivery Requires Packaging**
---

### Provisional Skill: **Product Delivery Requires Packaging**

**Purpose**  
Ensure packaging is completed before delivery, following required workflow dependencies.

**When to Use**  
- When submitting a product for delivery, all acceptance rule outputs must be completed, including packaging-station output (`output:package_unit`).  
- After core-forming, assembly, calibration, and tuning operations.

**Inputs / Expected Context**  
- Starting stock must include `shape_joint`, `treat_core`, and `activate_joint` (as per system constraints).  
- Prior completion of `form_core`, `assemble_unit`, `calibrate_bench`, and `tune_unit`.

**Workflow**  
1. [reuse skill: treat-core-operation | when: treat_core needed | provides: treat_core]  
2. Apply `form_core` tool to generate `output:form_core`.  
3. Apply `assemble_unit` tool to generate `output:assemble_unit`.  
4. Apply `calibrate_bench` tool to generate `output:calibrate_bench`.  
5. Apply `tune_unit` tool to generate `output:tune_unit`.  
6. Apply `package_unit` tool to generate `output:package_unit`.  
7. Submit product for delivery using `deliver` tool.

**Verification**  
- Confirm `output:package_unit` is in `available_outputs` after step 6.  
- Ensure all prerequisite outputs (`form_core`, `assemble_unit`, etc.) are completed.  
- Validate `episode_completed_operations` includes all required steps.

**Constraints / Guardrails**  
- Single-use: Repeating any operation after success scraps the workpiece.  
- Packaging is mandatory: Missing `package_unit` results in delivery rejection.  
- No implicit prerequisites: Assumes prior completion of required steps unless restricted by context.

**Output**  
- `output:package_unit` produced by packaging-station, enabling delivery acceptance.
