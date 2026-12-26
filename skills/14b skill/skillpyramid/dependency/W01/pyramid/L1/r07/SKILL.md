---
name: dependency-w01-r07
description: |
  Provisional Skill: Product-Nova Assembly Workflow with Reuse
---

### Provisional Skill: Product-Nova Assembly Workflow

**Supported Rules & Observations**  
- **Required Output**: `product-nova` is achieved by completing the sequence:  
  `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit`  
  (all outputs must be available in `available_outputs` before submission).  
- **Starting Stock Dependencies**:  
  - Pre-existing outputs `form_core`, `calibrate_bench`, and `treat_core` are prerequisites (no processing required for these).  
  - If these outputs are missing, generate them via `[reuse skill: direct-tool-execution | when: missing | provides: direct tool output]`.  
- **Submission**: Use `finish_work_order` after all required outputs are generated.  

**Applicability**  
- This sequence is valid **if** the starting stock includes `form_core`, `calibrate_bench`, and `treat_core`.  
- Independent operations (e.g., `package_unit`) are not required here but could be tested in other scenarios.  

**Unresolved Cases**  
- **Untested Possibilities**:  
  - Could `assemble_unit` be executed before `activate_joint`/`shape_joint`? (Not ruled out by this evidence.)  
  - Are `form_core` and `treat_core` strictly required, or could alternative core-processing steps suffice?  
- **Evidence-Ruled-Out Cases**:  
  - Repeating a completed operation (e.g., re-running `activate_joint`) would scrap the workpiece (per `common_instructions`).  

**Alternative Explanations**  
- The acceptance rule for `product-nova` might implicitly require all outputs listed in `available_outputs` after Step 5, but this is inferred from the terminal success.  
- The order of `activate_joint` → `shape_joint` might be a convention, not a strict dependency (e.g., `shape_joint` could precede `activate_joint` in other cases).  

**Preserved Constraints**  
- Processing is single-use; repeated actions invalidate the workpiece.  
- Submission must occur **only** when all required outputs are present.
