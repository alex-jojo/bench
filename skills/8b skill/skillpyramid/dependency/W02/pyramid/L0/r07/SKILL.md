---
name: dependency-w02-r07
description: |
  Provisional Skill: Product Nova Assembly Sequence
---

### Provisional Skill: Product Nova Assembly Sequence  
**Supported Rules**:  
1. **Core Preparation**: `form_core`, `calibrate_bench`, and `treat_core` are prerequisites (already present in starting stock).  
2. **Joint Processing**: `shape_joint` and `activate_joint` must precede `assemble_unit` to generate a functional unit.  
3. **Tuning**: `tune_unit` is required after assembly to finalize the product.  
4. **Submission**: `finish_work_order` is the final step, requiring all outputs from steps 1–3.  

**Observations**:  
- The trajectory confirms that activating, shaping, assembling, and tuning are sequentially necessary for product-nova acceptance.  
- The starting stock includes `form_core`, `calibrate_bench`, and `treat_core`, which are reused without additional processing.  
- The sequence of four operations (`activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit`) generates all required outputs for submission.  

**Untested Possibilities**:  
- Alternative ordering of `shape_joint` and `activate_joint` (e.g., activating before shaping) may or may not work; this case does not rule out validity.  
- Missing steps (e.g., `package_unit`) are not required for this specific product-nova target.  

**Evidence Rules Out**:  
- Reordering steps after `assemble_unit` (e.g., skipping `tune_unit`) would fail, as the terminal outcome required `tune_unit` in the workflow.  
- Reusing unprocessed inputs (e.g., raw core without `form_core`) is invalid, as starting stock explicitly includes only pre-formed components.  

**Note**: This skill applies to cases where starting stock includes `form_core`, `calibrate_bench`, and `treat_core`. Single examples cannot confirm universal rules, but this sequence is optimal for the observed conditions.
