---
name: dependency-w02-r05
description: |
  Provisional Skill: Product-Luma Assembly Workflow
---

### Provisional Skill: Product-Luma Assembly Workflow

**Established Rules from Observations:**  
- **Required Processing Sequence:**  
  1. **Form Core** (even with pre-existing `treat_core` in starting_stock).  
  2. **Activate Joint** → **Shape Joint** (joint-related steps must precede calibration and assembly).  
  3. **Calibrate Bench** (fixture calibration is a prerequisite for assembly).  
  4. **Assemble Unit** (finalizes product structure, requiring all prior outputs).  
  5. **Finish Work Order** (submits when `assemble_unit` and all dependent outputs are available).  

- **Accepted Outputs for Product-Luma:**  
  - `output:form_core`, `output:activate_joint`, `output:shape_joint`, `output:calibrate_bench`, and `output:assemble_unit` must be completed.  
  - Pre-existing `output:treat_core` in starting_stock is compatible but not sufficient alone.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:**  
  - Whether `calibrate_bench` could be deferred until after `assemble_unit` (current evidence shows it precedes assembly).  
  - If `form_core` is redundant when `treat_core` is pre-present (e.g., if `treat_core` already implies `form_core`).  

- **Ruled Out:**  
  - Repeating completed operations (e.g., re-running `form_core` after it’s already available) would scrap the workpiece (per public task context).  
  - Submitting before `assemble_unit` completes (the terminal step explicitly required `assemble_unit` for acceptance).  

**Alternative Explanations Preserved:**  
- The dependency between `form_core` and `treat_core` (e.g., whether `form_core` is a prerequisite for `treat_core` or vice versa) remains unresolved.  
- The order of joint-related steps (`activate_joint` → `shape_joint`) may be flexible if independent of calibration/assembly.  

**Applicability:**  
This workflow applies to product-luma targets requiring all listed outputs. It does not generalize to delivery orders or other product types without explicit acceptance rules.
