---
name: dependency-w01-r07
description: |
  Provisional Skill: Product-Nova Assembly Workflow
---

### Provisional Skill: Product-Nova Assembly Workflow  
**Supported Rules:**  
1. **Core Preparation:** `form_core` and `treat_core` are prerequisites (already in starting stock).  
2. **Joint Processing:** `shape_joint` → `activate_joint` must precede assembly.  
3. **Assembly Sequence:** `assemble_unit` requires shaped and activated joints.  
4. **Tuning:** `tune_unit` is a mandatory post-assembly step.  
5. **Submission:** `finish_work_order` finalizes the product-nova deliverable.  

**Applicability:**  
- Valid for product-nova orders with starting stock including `form_core`, `calibrate_bench`, and `treat_core`.  
- Requires sequential execution of joint shaping, activation, assembly, and tuning.  

**Unresolved Cases:**  
- **Alternative Order:** Could `tune_unit` be interleaved with other steps? The evidence does not rule out parallelism but shows success with the observed sequence.  
- **Omission Risk:** Skipping `tune_unit` would fail acceptance (terminal outcome confirms its necessity).  

**Observations:**  
- All steps completed without irreversible failure (status: `processing_completed`).  
- Final submission via `finish_work_order` achieved `task_success` with optimal call efficiency (5 calls).  
- No scrap events, confirming all outputs were valid for product-nova acceptance.  

**Caveats:**  
- This example does not establish a universal rule; other configurations may require different steps.  
- The observed sequence assumes starting stock includes treated/core outputs; missing prerequisites would invalidate the workflow.
