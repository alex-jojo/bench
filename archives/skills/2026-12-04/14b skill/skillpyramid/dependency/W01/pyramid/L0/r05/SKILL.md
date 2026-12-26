---
name: dependency-w01-r05
description: |
  Provisional Skill: Product-Luma Assembly Workflow
---

### Provisional Skill: Product-Luma Assembly Workflow

**Observed Rules & Dependencies**  
1. **Prerequisite Stock**: The `treat_core` output must be present in starting_stock (confirmed in this case).  
2. **Processing Sequence**:  
   - `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `finish_work_order`  
   - This sequence produced all required outputs (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, and pre-existing `treat_core`) for product-luma acceptance.  
3. **Submission**: `finish_work_order` was used to submit the product-luma target after all required outputs were completed.  

**Applicability**  
- This workflow applies when the target is `product-luma` and starting_stock includes `treat_core`.  
- Independent operations (e.g., `calibrate_bench`, `package_unit`) were not required here but could be reordered if needed.  

**Unresolved Cases**  
- **Untested Possibilities**: Could alternative sequences (e.g., `shape_joint` before `activate_joint`) also satisfy acceptance rules?  
- **Evidence-Ruled-Out Cases**: Repeating completed operations (e.g., re-running `form_core`) would scrap the workpiece, as observed in the "common_instructions."  

**Preserved Alternatives**  
- The acceptance rules for product-luma are fixed, but dependencies between outputs (e.g., whether `assemble_unit` requires all prior outputs) remain untested in this case.  

**Observations from This Instance**  
- All steps were completed with 5 calls (optimal for this task).  
- `inspect` was not explicitly called, but successful operations were inferred from available_outputs and `episode_completed_operations`.  

This skill assumes the observed sequence and prerequisites but avoids generalizing beyond the confirmed conditions.
