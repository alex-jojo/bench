---
name: dependency-w07-r08
description: |
  Provisional Skill: Product Delivery Workflow with Direct Tool Execution
---

### Provisional Skill: Product Delivery Workflow with Direct Tool Execution  
**Purpose**  
Execute a product delivery workflow requiring core formation, assembly, calibration, tuning, and packaging, using direct tool execution for prerequisite steps.  

**When to Use**  
For product delivery orders needing sequential execution of core formation, assembly, calibration, tuning, and packaging.  

**Inputs / Expected Context**  
- Starting stock includes `output:treat_core`, `output:activate_joint`, and `output:shape_joint`.  
- `form_core` and `calibrate_bench` must be executed directly when prerequisites are met.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: `form_core` prerequisites are met | provides: `output:form_core`]  
2. Run `assemble_unit` using `output:form_core` and `output:activate_joint`/`output:shape_joint` from starting stock.  
3. [reuse skill: direct-tool-execution | when: `calibrate_bench` prerequisites are met | provides: `output:calibrate_bench`]  
4. Run `tune_unit` using `output:assemble_unit` and `output:calibrate_bench`.  
5. Run `package_unit` using `output:assemble_unit`, `output:calibrate_bench`, and `output:tune_unit`.  
6. Run `deliver` using `output:package_unit` as the delivery prerequisite.  

**Verification**  
Confirm `output:form_core` and `output:calibrate_bench` are added to `available_outputs` after direct execution. Validate all outputs are present before delivery.  

**Constraints / Guardrails**  
- Direct execution requires explicit prerequisite confirmation via `inspect`.  
- Processing is single-use; repeating steps scraps the workpiece.  

**Output**  
A fully packaged product ready for delivery via `output:package_unit`.
