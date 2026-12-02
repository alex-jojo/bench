

# Skill: Manufacturing Workflow Execution for Product Assembly and Delivery

## Application Procedure

1. **Inspect Starting Stock**:  
   Use `inspect` to verify all outputs in `starting_stock` and determine which processing steps are already completed. This includes checking for pre-existing outputs like `output:activate_joint`, `output:treat_core`, or `output:form_core`.

2. **Determine Target Output**:  
   Identify the required deliverable (e.g., `product-vela`, `output:assemble_unit`, or `deliver`). This dictates which processing steps and outputs are necessary.

3. **Sequence Processing Steps**:  
   Execute required tools in the correct order, ensuring all prerequisites are met. For example:  
   - `treat_core` → `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`  
   - Always verify prerequisites (e.g., `shape_joint` requires `output:activate_joint`; `assemble_unit` requires `output:form_core`, `output:shape_joint`, and `output:calibrate_bench`) before executing a tool.

4. **Reuse Completed Outputs**:  
   Avoid redundant processing by reusing outputs from `starting_stock` or prior steps (e.g., `output:activate_joint` may bypass `treat_core` if already present).

5. **Final Inspection**:  
   Use `inspect` to confirm all required outputs for the target are available in `available_outputs` before submission.

6. **Submit via Correct Tool**:  
   - Use `deliver` for product delivery (requires `output:package_unit`).  
   - Use `finish_work_order` for local targets (e.g., `output:assemble_unit`).  
   - Ensure no work units remain if submission is attempted.

---

## Conditional Rules

### Prerequisite Dependencies
- **`form_core`** requires **`treat_core`** as a prerequisite.  
- **`shape_joint`** requires **`output:activate_joint`** (may also require `calibrate_bench` in some cases).  
- **`assemble_unit`** requires **`output:form_core`**, **`output:shape_joint`**, and **`output:calibrate_bench`**.  
- **`tune_unit`** requires **`assemble_unit`** and possibly **`package_unit`** (untested).  
- **`package_unit`** requires **`assemble_unit`** and **`tune_unit`** (untested).  
- **`deliver`** requires **`package_unit`** and all outputs in the product’s acceptance rule (e.g., `output:form_core`, `output:shape_joint`, `output:calibrate_bench`, `output:tune_unit`).

### Order Flexibility
- Independent operations (e.g., `calibrate_bench` and `tune_unit`) can be reordered if dependencies are satisfied.  
- Core-related steps (`treat_core` → `form_core`) must be executed in sequence.

### Submission Constraints
- **`deliver`** must be preceded by **`package_unit`**.  
- **`finish_work_order`** is valid only when the target output (e.g., `output:assemble_unit`) is present.  
- Repeating a completed operation or attempting a step with missing prerequisites **scraps the workpiece**.

---

## Unresolved Cases

1. **Optional Steps**:  
   - Whether `calibrate_bench` is required for `shape_joint` or `assemble_unit` (tested in some cases but not universally confirmed).  
   - Whether `treat_core` is redundant if `output:form_core` is already present (e.g., `form_core` may not require `treat_core` in all scenarios).

2. **Alternative Sequences**:  
   - Whether `tune_unit` can be executed before `package_unit` or if `package_unit` is strictly required before `tune_unit`.  
   - Whether `assemble_unit` can be executed without `calibrate_bench` if `output:activate_joint` is pre-existing.

3. **Implicit Dependencies**:  
   - The exact acceptance rules for `product-vela` (e.g., whether `output:package_unit` is required or if `output:tune_unit` is optional).  
   - Whether `activate_joint` implicitly satisfies prerequisites for `shape_joint` or `assemble_unit` in some contexts.

4. **Starting Stock Variability**:  
   - Cases where `starting_stock` includes `output:form_core` but not `output:treat_core` (may bypass `treat_core` in some scenarios).  
   - Whether `output:activate_joint` in starting_stock can replace `treat_core` for `form_core` (untested).

---

## Notes
- **Irreversibility**: Any repeated processing or invalid step (e.g., `shape_joint` without `output:activate_joint`) permanently scraps the workpiece.  
- **Resource Efficiency**: Prioritize reusing outputs from `starting_stock` and avoid redundant steps (e.g., `form_core` if `output:form_core` is already present).  
- **Testing Required**: This skill is based on observed dependencies and may not cover all edge cases. Validate alternative sequences in new scenarios.