---
name: dependency-w01-r19
description: |
  Provisional Skill: Product-Nova Assembly Requirements with Direct Tool Reuse
---

### Provisional Skill: Product-Nova Assembly Requirements

**Established Rules:**
- The `product-nova` target requires **all outputs** from the sequence:  
  [reuse skill: direct-tool-execution | when: treat_core required | provides: output:treat_core]  
  → form_core →  
  [reuse skill: direct-tool-execution | when: shape_joint required | provides: output:shape_joint]  
  → [reuse skill: direct-tool-execution | when: calibrate_bench required | provides: output:calibrate_bench]  
  → assemble_unit (confirmed by successful processing steps 1–5).  
- Submission via `finish_work_order` fails if **any required output is missing** (evidenced by step 6 rejection despite 5/6 outputs completed).

**Untested Possibility:**
- The acceptance rule may also require `package_unit` or `tune_unit` (not yet processed in this trajectory).

**Evidence-Ruled-Out Cases:**
- A valid submission can occur **without** `calibrate_bench` (step 4 was completed successfully, but rejection occurred later, so this is not ruled out).
- The `activate_joint` output alone (present in starting stock) is **insufficient** for product qualification.

**Alternative Explanations:**
- The missing output might be `package_unit` (not yet processed in this trajectory).
- The `assemble_unit` step may have prerequisites (e.g., `tune_unit`) not yet tested.

**Actionable Insight:**
Always verify the full acceptance rule for `product-nova` before submission, ensuring all required outputs (including potential untested steps like `package_unit`) are completed. Direct tool execution for core/joint/fixture outputs is delegated to the `direct-tool-execution` skill to ensure atomic compliance.
