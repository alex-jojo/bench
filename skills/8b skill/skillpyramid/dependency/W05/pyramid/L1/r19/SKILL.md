---
name: dependency-w05-r19
description: |
  Provisional Skill: **Product-Vela Acceptance Requires Calibration and Tuning Outputs**
---

### Provisional Skill: **Product-Vela Acceptance Requires Calibration and Tuning Outputs**

**Purpose**  
Ensure product-vela acceptance by fulfilling calibration and tuning requirements through delegated core formation and joint processing steps.

**When to Use**  
When a work order requires product-vela delivery, which mandates calibration (`calibrate_bench`) and tuning (`tune_unit`) outputs alongside core and joint processing steps.

**Inputs / Expected Context**  
- Starting stock must include any required prerequisites (none for this atomic step).  
- Work units available for processing (`treat_core` consumes 2 work units, `form_core` consumes 1, etc.).  

**Workflow**  
1. [reuse skill: treat-core-formation | when: treat_core required | provides: treated core]  
2. Execute `form_core` tool to generate `output:form_core`.  
3. Run `shape_joint` station to produce `output:shape_joint`.  
4. Activate joint using `activate_joint` tool.  
5. Assemble unit via `assemble_unit` to create partial product.  
6. Perform `calibrate_bench` to ensure fixture accuracy.  
7. Tune unit with `tune_unit` for final refinement.  
8. Submit via `finish_work_order` if all acceptance criteria are met.  

**Verification**  
- `inspect` confirms `output:treat_core`, `output:form_core`, `output:shape_joint`, and `output:tune_unit` are available.  
- `finish_work_order` succeeds only if all product-vela acceptance rules are fulfilled.  

**Constraints / Guardrails**  
- Cannot repeat steps; repeating scrapes the workpiece.  
- Requires sufficient work units for all operations.  
- Only valid for workflows targeting product-vela delivery.  

**Output**  
Fully processed product-vela with calibration, tuning, and assembly outputs ready for acceptance.
