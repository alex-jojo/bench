

# Unified Skill: Task Execution for W11 Instance

## Application Procedure

1. **Inspect Initial State**  
   Use `inspect` to verify available outputs in `starting_stock` and remaining work units.  
   - If the target output is already present in `starting_stock`, skip all processing steps and use `finish_work_order` to submit.  
   - If the target requires processing, proceed to step 2.

2. **Determine Required Processing Path**  
   Based on the target output and available starting_stock, apply the following conditional rules (see below).  

3. **Execute Processing Steps**  
   Perform only the necessary operations in the correct order, reusing completed outputs where possible.  
   - Avoid repeating completed steps (e.g., re-running `form_core` after `output:form_core` is available).  
   - Use `inspect` after each step to confirm outputs and remaining resources.  

4. **Submit the Work Order**  
   - For **local orders** (e.g., `output:treat_core`), use `finish_work_order` after confirming the target output is available.  
   - For **product/delivery orders**, use `deliver` only after all required outputs are present (e.g., `output:shape_joint`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`).  

---

## Conditional Rules

### ✅ Direct Output Production (No Dependencies)
- **`output:treat_core`**  
  If `starting_stock` includes `output:treat_core`, submit directly via `finish_work_order`.  
  If not, execute `treat_core` alone (no prerequisites).  

- **`output:activate_joint`**  
  Execute `activate_joint` directly (no prerequisites).  

- **`output:calibrate_bench`**  
  Execute `calibrate_bench` directly (no prerequisites).  

### ✅ Sequential Dependencies
- **`output:form_core`**  
  Requires `output:treat_core` in `starting_stock` (if not pre-present, `form_core` must be executed first).  

- **`output:assemble_unit`**  
  Requires:  
  - `output:form_core` (must be generated via `form_core`).  
  - `output:treat_core` (may be pre-present in `starting_stock`).  

- **`output:shape_joint`**  
  Requires `output:activate_joint` (must be executed before `shape_joint`).  

- **`output:package_unit`**  
  Requires:  
  - `output:assemble_unit` (must be completed).  
  - `output:tune_unit` (if not pre-present in `starting_stock`).  

- **`output:tune_unit`**  
  Requires:  
  - `output:assemble_unit` (must be completed).  
  - `output:calibrate_bench` (if not pre-present in `starting_stock`).  

### ✅ Product/Delivery Orders
To deliver a product (e.g., `deliver`), all of the following must be present in `available_outputs`:  
1. `output:shape_joint` (requires `activate_joint` → `shape_joint`).  
2. `output:calibrate_bench` (execute directly or pre-present).  
3. `output:tune_unit` (requires `assemble_unit` → `tune_unit`).  
4. `output:package_unit` (requires `assemble_unit` → `package_unit`).  

---

## Unresolved Cases

### 🟡 Ambiguous Dependencies
- **`form_core` and `treat_core`**  
  Is `form_core` required for `assemble_unit` even if `treat_core` is pre-present?  
  - Conflicting evidence: Some trajectories show `form_core` is mandatory, while others suggest it may be redundant if `treat_core` is pre-present.  

- **`calibrate_bench`**  
  Are `shape_joint` or `tune_unit` prerequisites for `calibrate_bench`?  
  - Evidence is inconclusive; some trajectories include these steps, but their role is unverified.  

- **`tune_unit`**  
  Does `tune_unit` require `package_unit` as a prerequisite?  
  - No evidence confirms or denies this; trajectories vary.  

### 🟡 Alternative Sequences
- **Reordering Independent Steps**  
  Can `calibrate_bench` be executed before `shape_joint` or `tune_unit`?  
  - Rules allow reordering of "independent legal operations," but this has not been tested.  

- **Redundant Outputs**  
  Can pre-present outputs (e.g., `output:activate_joint`) be reused for multiple tasks (e.g., `shape_joint` and `deliver`)?  
  - No evidence rules this out, but it remains untested.  

---

## Notes
- **Resource Constraints**  
  Always inspect remaining work units before executing a step. Repeating a completed operation consumes 0 work units but permanently scraps the workpiece.  
- **Submission Timing**  
  Use `inspect` to confirm all required outputs are available before calling `deliver` or `finish_work_order`.  
- **Single-Use Processing**  
  Once a tool (e.g., `form_core`) is executed, it cannot be reused. Plan steps carefully to avoid irreversible failures.  

This skill integrates all observed dependencies and unresolved ambiguities from the 20 source rules. Apply it with caution in untested scenarios.