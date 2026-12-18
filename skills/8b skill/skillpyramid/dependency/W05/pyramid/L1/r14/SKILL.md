---
name: dependency-w05-r14
description: |
  Provisional Skill: Assemble Unit Dependency Chain with Treated Core Formation
---

### Provisional Skill: Assemble Unit Dependency Chain  
**Supported Rules:**  
- **Required Inputs for `assemble_unit`:** `calibrate_bench`, `form_core`, and `activate_joint` must be completed before initiating `assemble_unit`.  
- **Acceptance Rule:** A product order requiring `output:assemble_unit` necessitates all outputs in its acceptance rule (here, only `assemble_unit` itself).  

**Observations:**  
- Steps 1–3 successfully produce `calibrate_bench`, `activate_joint`, and retain `form_core` from starting stock.  
- Step 4 fails with `missing_processing_prerequisite`, implying **unmet dependencies** for `assemble_unit` despite the presence of the listed inputs.  

**Inputs / Expected Context**  
- Starting stock must include any required prerequisites (none for this atomic step).  
- Work units available for processing (`assemble_unit` consumes 1 work unit).  
- [reuse skill: treat-core-formation | when: treat_core required | provides: treated core]  

**Workflow**  
1. Execute [reuse skill: treat-core-formation | when: treat_core required | provides: treated core] to ensure `treat_core` is produced.  
2. Execute `calibrate_bench`, `activate_joint`, and retain `form_core` from starting stock.  
3. Execute `assemble_unit` tool to generate `output:assemble_unit`.  
4. Perform `inspect` to confirm output availability and validate processing.  
5. Use `finish_work_order` to submit `output:assemble_unit` if no further steps are required.  

**Verification**  
- `inspect` confirms `output:assemble_unit` is added to `available_outputs`.  
- `finish_work_order` succeeds if `output:assemble_unit` is the sole target.  

**Constraints / Guardrails**  
- Cannot be repeated; repeating scrapes the workpiece.  
- Requires 1 work unit; insufficient units prevent processing.  
- Only valid for workflows targeting `output:assemble_unit` directly or as a prerequisite.  

**Output**  
`output:assemble_unit` produced via the `assemble_unit` tool.
