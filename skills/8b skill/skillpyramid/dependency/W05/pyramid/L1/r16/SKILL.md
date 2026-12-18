---
name: dependency-w05-r16
description: |
  Tuning-Station Output Dependency with Core Formation Reuse
---

### Tuning-Station Output Dependency  
**Purpose**  
Ensure `output:tune_unit` is produced only after completing `assemble_unit`, which requires `form_core` and `treat_core`.

**When to Use**  
When a work order requires `output:tune_unit` and the starting stock includes `form_core` but not `assemble_unit` or `treat_core`.

**Inputs / Expected Context**  
- Starting stock must include `form_core` (implied prerequisite for `assemble_unit`).  
- Work units available for processing (`assemble_unit` consumes 1 work unit, `tune_unit` consumes 1 work unit).  

**Workflow**  
1. [reuse skill: treat-core-formation | when: treat_core needed | provides: treat_core]  
2. Execute `form_core` tool to generate `output:form_core`.  
3. Execute `assemble_unit` tool to generate `output:assemble_unit`.  
4. Execute `tune_unit` tool to generate `output:tune_unit`.  
5. Perform `inspect` to confirm all outputs are available.  
6. Use `finish_work_order` to submit `output:tune_unit` if no further steps are required.  

**Verification**  
- `inspect` confirms `output:treat_core`, `output:form_core`, `output:assemble_unit`, and `output:tune_unit` are added to `available_outputs`.  
- `finish_work_order` succeeds if `output:tune_unit` is the sole target.  

**Constraints / Guardrails**  
- Cannot repeat `treat_core` or `form_core`; repeating scrapes the workpiece.  
- Requires 2 work units for `treat_core` and 1 work unit for `assemble_unit` and `tune_unit`; insufficient units prevent processing.  
- Only valid for workflows targeting `output:tune_unit` directly or as a prerequisite.  

**Output**  
`output:tune_unit` produced via the `tune_unit` tool after completing `assemble_unit` with properly formed `form_core` and `treat_core`.
