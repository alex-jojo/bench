---
name: dependency-w07-r07
description: |
  Provisional Skill: Product-Nova Assembly Workflow
---

### Provisional Skill: Product-Nova Assembly Workflow

**Established Rules from Observations**  
- To produce a qualified `product-nova`, the workpiece must have:  
  - `output:form_core` (pre-existing in starting_stock)  
  - `output:treat_core` (pre-existing in starting_stock)  
  - `output:activate_joint` (requires `shape_joint` as a prerequisite)  
  - `output:shape_joint` (independent of other steps)  
  - `output:assemble_unit` (independent of other steps)  
  - `output:tune_unit` (independent of other steps)  

- **Submission** requires all six outputs listed above and uses `finish_work_order` when conditions are met.  

**Applicability**  
- The sequence `activate_joint → shape_joint → assemble_unit → tune_unit` was sufficient in this case, but independent operations (e.g., `assemble_unit` before `shape_joint`) are allowed per instructions.  
- Pre-existing `form_core` and `treat_core` eliminated the need for `form_core` or `treat_core` processing in this instance.  

**Unresolved Cases**  
- **Untested Possibilities**:  
  - Could `calibrate_bench` or `package_unit` be required in other scenarios? (Not ruled out here.)  
  - Could `shape_joint` be omitted if `activate_joint` is skipped? (Not tested; `activate_joint` might depend on `shape_joint`.)  

- **Evidence-Ruled-Out**:  
  - Repeating steps (e.g., re-running `activate_joint`) would scrap the workpiece (per instructions, not observed here).  
  - Submitting before all six outputs are present would fail (implied by successful submission only after all steps).  

**Alternative Explanations**  
- The order of `assemble_unit` and `tune_unit` might be interchangeable if dependencies are not strictly enforced.  
- `form_core` and `treat_core` might be generated via other workflows if not pre-supplied.  

**Preserved Constraints**  
- All processing steps are single-use; re-attempts invalidate the workpiece.  
- Submission via `finish_work_order` is mandatory once all required outputs are present.
