---
name: dependency-w05-r18
description: |
  Provisional Skill: Packaging Requires Tuning with Core Formation
---

### Provisional Skill: Packaging Requires Tuning with Core Formation  
**Purpose**  
Ensure `package_unit` is executed only after completing `tune_unit` and prerequisite core formation steps.  

**When to Use**  
When a work order requires `output:package_unit` and depends on core formation (`form_core`, `treat_core`) and joint processing (`shape_joint`, `activate_joint`) workflows.  

**Inputs / Expected Context**  
- Starting stock must include `output:treat_core` (from `treat_core` tool) or a valid reuse reference to `treat-core-formation`.  
- Work units available for processing (`tune_unit` consumes 1 work unit).  

**Workflow**  
1. [reuse skill: treat-core-formation | when: core formation required | provides: output:treat_core]  
2. Execute `form_core` tool to generate `output:form_core` using `output:treat_core`.  
3. Run `shape_joint` and `activate_joint` tools to produce `output:shape_joint` and `output:activate_joint`.  
4. Assemble unit via `assemble_unit` tool.  
5. Tune unit using `tune_unit` tool to produce `output:tune_unit`.  
6. Verify all prerequisites via `inspect` to confirm `output:tune_unit` and other required outputs.  
7. Execute `package_unit` tool to finalize delivery.  
8. Submit via `deliver` or `finish_work_order` if no further steps are required.  

**Verification**  
- `inspect` confirms `output:tune_unit` and core/joint outputs are available.  
- `package_unit` succeeds only after all prerequisites are met.  

**Constraints / Guardrails**  
- Cannot skip `treat_core` or `tune_unit`; missing steps scrap the workpiece.  
- Requires 1 work unit for `tune_unit`; insufficient units prevent processing.  
- Only valid for workflows targeting `output:package_unit` with core/joint dependencies.  

**Output**  
`output:package_unit` produced via the `package_unit` tool after completing core formation and tuning.
