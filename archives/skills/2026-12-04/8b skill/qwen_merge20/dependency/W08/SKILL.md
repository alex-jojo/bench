

```markdown
# Skill: Work Order Execution for Product/Local Targets

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to verify starting_stock and available_outputs.
2. **Determine Target**: Identify the required deliverable (e.g., `output:assemble_unit`, `output:package_unit`, or a local target).
3. **Process Dependencies**: Execute tools in required order, ensuring all prerequisites are met:
   - For `output:assemble_unit`: Complete `shape_joint`, `activate_joint`, `form_core`, `treat_core` (if not in stock).
   - For `output:calibrate_bench`: Complete `shape_joint`, `assemble_unit` (if not in stock).
   - For `output:tune_unit`: Complete `assemble_unit` and `calibrate_bench` (if not in stock).
   - For `output:package_unit`: Complete `tune_unit` (if not in stock).
4. **Submit**: Use `finish_work_order` for local targets or `deliver` for product/delivery orders **only after all required outputs are confirmed via inspection**.

## Conditional Rules
- **Direct Submission for `output:treat_core`**:  
  If `output:treat_core` is in starting_stock, submit directly via `finish_work_order`.  
  *Exception*: If `output:treat_core` is absent, process `form_core` first (see below).

- **Sequential Processing for `output:form_core`**:  
  If `output:treat_core` is not in stock, execute `form_core` to produce `output:form_core`.  
  *Note*: This step is required if `form_core` is a prerequisite for other tools (e.g., `assemble_unit`).

- **`assemble_unit` Prerequisites**:  
  Requires `shape_joint` (must be processed) and `activate_joint` (must be in stock).  
  *Failure Case*: If `shape_joint` is unprocessed, `assemble_unit` will fail with `missing_processing_prerequisite`.

- **`calibrate_bench` Prerequisites**:  
  Requires `shape_joint` (processed) and `assemble_unit` (processed).  
  *Unresolved*: May depend on additional steps (e.g., `form_core`) not explicitly tested.

- **`tune_unit` Prerequisites**:  
  Requires `assemble_unit` (processed) and `calibrate_bench` (processed).  
  *Failure Case*: If `calibrate_bench` is unprocessed, `tune_unit` will fail.

- **`package_unit` Prerequisites**:  
  Requires `tune_unit` (processed).  
  *Critical*: Missing `package_unit` will cause `deliver` to fail with `publication_rejected`.

- **Submission Tool Selection**:  
  - Use `finish_work_order` for local targets (e.g., `output:form_core`, `output:treat_core`).  
  - Use `deliver` for product/delivery orders, ensuring all acceptance rule outputs are present.

## Unresolved Cases
- **`form_core` Dependency for `treat_core`**:  
  Uncertain whether `form_core` is always required for `treat_core`. Evidence shows success when `treat_core` is in stock, but failure when it is absent.  
  *Possible Conflict*: Some sources suggest `form_core` is unnecessary, while others imply it is a prerequisite.

- **Reprocessing Constraints**:  
  Attempting to reprocess an already completed output (e.g., `treat_core`) results in `candidate_void`. The exact condition triggering this is unspecified.

- **Order Flexibility**:  
  While some steps (e.g., `calibrate_bench` → `tune_unit`) are validated, others (e.g., `tune_unit` before `calibrate_bench`) remain untested.  
  *Evidence*: Trajectories succeed with observed sequences but do not confirm alternative orderings.

- **Hidden Dependencies**:  
  Tools like `calibrate_bench` or `tune_unit` may have unlisted prerequisites (e.g., `form_core` or `assemble_unit`) not explicitly tied to their acceptance rules.

- **Work Unit Limits**:  
  Resource exhaustion could invalidate steps, but this is not explicitly tested in any trajectory.

## Notes
- Always inspect available_outputs before processing to avoid reprocessing or missing prerequisites.  
- Prioritize submission only when all required outputs for the target are confirmed.  
- This skill is derived from observed trajectories and cannot generalize to all scenarios without further evidence.
```