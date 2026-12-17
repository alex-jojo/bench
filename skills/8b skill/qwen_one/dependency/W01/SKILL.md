

### Skill: Sequential Processing with Dependency Checks and Final Submission

**Supported Rules:**  
1. **Dependency-Based Processing Order:**  
   - Execute processing steps only after their prerequisites are met. For example:  
     - `treat_core` must be completed before `form_core`.  
     - `activate_joint` must be completed before `shape_joint`.  
     - `assemble_unit` requires `form_core`, `activate_joint`, `shape_joint`, and `treat_core`.  
   - Independent operations (e.g., `calibrate_bench`, `tune_unit`) can be performed at any time, but optimal efficiency requires early execution to avoid bottlenecks.  

2. **Inspection-Driven Workflow:**  
   - Begin with `inspect` to identify available outputs from starting stock or prior steps.  
   - Use this to skip redundant steps (e.g., if `treat_core` is already present, skip it).  

3. **Final Submission:**  
   - Submit via `finish_work_order` or `deliver` **only after all required outputs** (e.g., `assemble_unit`, `tune_unit`, `package_unit`) are achieved.  
   - Ensure the target output (e.g., `product-nova`, `delivered`) is fully satisfied by the assembled outputs.  

**Unresolved Cases:**  
- **Ambiguity in Prerequisites:** Some steps (e.g., `assemble_unit`) depend on multiple outputs, but the exact dependency chain is inferred from successful trajectories.  
- **Optional Steps:** Tools like `calibrate_bench` or `tune_unit` may not always be required, but their inclusion improves success rates in complex tasks.  

**Example Application:**  
For a target like `product-nova`, the optimal sequence is:  
1. `treat_core` → 2. `form_core` → 3. `activate_joint` → 4. `shape_joint` → 5. `assemble_unit` → 6. `calibrate_bench` → 7. `tune_unit` → 8. `package_unit` → 9. `finish_work_order`.  

**Key Constraints:**  
- Repeating a completed operation or using a missing prerequisite scraps the workpiece.  
- Prioritize steps with no dependencies (e.g., `calibrate_bench`) early to maximize parallelism.  

This skill balances dependency resolution, resource efficiency, and submission timing to minimize calls and avoid failures.