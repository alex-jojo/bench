---
name: dependency-w06-r18
description: |
  Packaging-Station Output Dependency with Joint Shaping Reuse
---

### Skill: Packaging-Station Output Dependency with Joint Shaping Reuse  
**Supported Rules**:  
- The `package_unit` tool requires all outputs in its acceptance rule (only `output:package_unit` explicitly listed).  
- The `package_unit` step failed due to a **missing processing prerequisite**, indicating an unobserved dependency not explicitly stated in the tool's description.  

**Observations**:  
- The trajectory completed steps `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, and `assemble_unit` before attempting `package_unit`.  
- The terminal cause was `missing_processing_prerequisite`, despite `assemble_unit` (a potential dependency) being completed.  
- The starting stock included `treat_core`, but this was not used in the sequence.  

**Unresolved Cases**:  
- The exact prerequisite for `package_unit` is **untested**. It could require an implicit output (e.g., `treat_core`, `calibrate_bench`, or a combination) not explicitly listed in the tool's description.  
- The failure does **not rule out** the possibility that `package_unit` requires additional steps or outputs not observed in this instance.  

**Alternative Explanations**:  
1. `package_unit` may require the `treat_core` output (already present in starting stock) but was not reused.  
2. An unlisted dependency (e.g., `tune_unit` or `finish_work_order`) might be required before `package_unit`.  
3. The sequence of operations may need to include `treat_core` or `calibrate_bench` explicitly for `package_unit` to succeed.  

**Workflow Adjustments**:  
- Explicitly reuse the `reuse-shape-joint` skill to ensure `output:shape_joint` is available as a prerequisite for downstream operations.  

### Workflow
1. [reuse skill: reuse-shape-joint | when: `output:activate_joint` is available | provides: `output:shape_joint`]  
2. Execute the `calibrate_bench` tool to produce `output:calibrate_bench`.  
3. Execute the `assemble_unit` tool to produce `output:assemble_unit`.  
4. Execute the `package_unit` tool to produce `output:package_unit`.  

### Constraints / Guardrails
- This operation is single-use; repeating it after success will scrap the workpiece.  
- Requires `output:activate_joint` to be present in starting_stock.  
- The `package_unit` step may still fail due to unobserved prerequisites; verify all dependencies before execution.
