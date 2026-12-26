

# Synthesized Skill: Ordered Processing for Target Output Completion

## Application Procedure

1. **Identify Target Output**  
   - Determine the required output (e.g., `product-solis`, `product-luma`, `output:calibrate_bench`, etc.) and its acceptance rule (e.g., required outputs, order dependencies).

2. **Check Starting Stock**  
   - Use `inspect` to verify which outputs are already available in `starting_stock`. Reuse these to avoid redundant processing.

3. **Execute Required Processing in Order**  
   - Follow dependencies inferred from trajectories:  
     - **Core Processing**: `treat_core` → `form_core` (if `form_core` is not in starting_stock).  
     - **Joint Processing**: `activate_joint` → `shape_joint` (if `shape_joint` is not in starting_stock).  
     - **Assembly**: `assemble_unit` requires `output:shape_joint` and `output:form_core`.  
     - **Tuning**: `tune_unit` requires `output:calibrate_bench` and possibly `output:assemble_unit`.  
     - **Packaging**: `package_unit` requires `output:assemble_unit` and `output:tune_unit`.  
     - **Delivery**: `deliver` requires all outputs in the acceptance rule (e.g., `package_unit`, `assemble_unit`, `tune_unit`, etc.).

4. **Submit via Correct Tool**  
   - Use `finish_work_order` for local targets (e.g., `output:treat_core`).  
   - Use `deliver` for product/delivery targets, ensuring all acceptance rule outputs are present.  

5. **Avoid Repeating Steps**  
   - Re-executing a completed operation (e.g., re-running `treat_core`) will scrap the workpiece. Use `inspect` to confirm prerequisites before proceeding.

---

## Conditional Rules

### Core and Joint Dependencies
- **`form_core`** must be completed before **`treat_core`** if `form_core` is not in starting_stock.  
- **`activate_joint`** must be completed before **`shape_joint`** (failure to do so causes irreversible scrapping).  
- **`shape_joint`** must be completed before **`assemble_unit`**.  
- **`assemble_unit`** must be completed before **`tune_unit`** and **`package_unit`**.  

### Submission Requirements
- **`deliver`** requires **`package_unit`** output (observed failure in R20).  
- **`finish_work_order`** requires the named output (e.g., `output:calibrate_bench`) and no additional dependencies.  

### Resource Constraints
- **Single-use processing**: Repeating a completed operation scrapps the workpiece.  
- **Work units**: Ensure sufficient work units remain before executing a tool (e.g., `tune_unit` may require `calibrate_bench` and `assemble_unit`).  

---

## Unresolved Cases

1. **Optional Steps**:  
   - Are `calibrate_bench` or `tune_unit` ever optional for product targets (e.g., `product-solis`)?  
   - Could `assemble_unit` be deferred after `tune_unit`?  

2. **Unspecified Dependencies**:  
   - Are there unobserved prerequisites for `tune_unit` (e.g., `package_unit`)?  
   - Does `deliver` always require `package_unit`, or could it be replaced in other configurations?  

3. **Alternative Sequences**:  
   - Could `form_core` be skipped if `treat_core` is already in starting_stock?  
   - Is `shape_joint` universally required for `assemble_unit`, or is it context-dependent?  

---

## Notes
- **Generalization**: Rules are derived from observed trajectories but may not apply universally. Use `inspect` to validate prerequisites for new tasks.  
- **Reusability**: Outputs like `form_core` or `treat_core` can be reused across tasks unless explicitly required for a new target.  
- **Failure Handling**: If a submission fails, inspect `available_outputs` and `episode_completed_operations` to identify missing prerequisites.  

This skill prioritizes minimal calls and adherence to observed dependencies while preserving flexibility for untested cases.