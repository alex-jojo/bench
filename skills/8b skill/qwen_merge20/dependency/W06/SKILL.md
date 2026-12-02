

```markdown
# Skill: Work Order Execution for Product Delivery and Local Orders

## Application Procedure
1. **Start with available outputs**: Begin with `starting_stock` (e.g., `activate_joint`, `treat_core`).
2. **Check target type**:
   - **Local orders**: Use `finish_work_order` when the target output is explicitly listed.
   - **Product orders**: Ensure all outputs in the acceptance rule are completed before using `deliver`.
3. **Follow dependency chains**:
   - Use `inspect` to verify available outputs before proceeding.
   - Execute tools in required order, ensuring prerequisites are met (e.g., `calibrate_bench` before `assemble_unit`).
4. **Submit deliverables**:
   - For local orders: Use `finish_work_order` when the target output is achieved.
   - For product orders: Use `deliver` only after all required outputs (e.g., `package_unit`, `assemble_unit`, `calibrate_bench`) are available.

## Conditional Rules
### Direct Tool Execution
- **`treat_core`**: Apply directly if `starting_stock` includes `treat_core` (no prerequisites).  
- **`activate_joint`**: Execute directly if `starting_stock` includes `activate_joint` (no prerequisites).  
- **`shape_joint`**: Apply directly if `starting_stock` includes `activate_joint` (no prerequisites).  

### Sequential Dependencies
- **`form_core`**: Requires `treat_core` (from starting_stock or prior steps).  
- **`assemble_unit`**: Requires `shape_joint` (from starting_stock or prior steps) and `calibrate_bench` (must be completed).  
- **`tune_unit`**: Requires `assemble_unit` and `calibrate_bench` (must be completed).  
- **`package_unit`**: Requires all prior outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`) and must be executed before `deliver`.  
- **`calibrate_bench`**: Must precede `assemble_unit` and `tune_unit`.  

### Submission Rules
- **Local orders**: Use `finish_work_order` when the target output (e.g., `form_core`, `shape_joint`) is achieved.  
- **Product orders**: Use `deliver` only after all outputs in the acceptance rule (e.g., `assemble_unit`, `calibrate_bench`, `package_unit`) are available.  

### Error Handling
- If a tool fails due to `missing_processing_prerequisite`, infer dependencies (e.g., `form_core` requires `treat_core`, `assemble_unit` requires `calibrate_bench`).  
- Repeating a completed operation (e.g., `shape_joint`) permanently scraps the workpiece.  

## Unresolved Cases
1. **Tool Prerequisites**:  
   - `assemble_unit` may require `form_core` or `tune_unit` in other configurations, but this is untested.  
   - `tune_unit` may require `package_unit` or other unlisted outputs for product orders.  
2. **Order Flexibility**:  
   - Could `calibrate_bench` be omitted if `tune_unit` relies on alternative inputs? Evidence rules this out in this instance.  
   - Could `shape_joint` be parallelized with `form_core`? Not tested, but not ruled out.  
3. **Submission Variability**:  
   - `finish_work_order` may not suffice for product orders requiring stricter acceptance rules (e.g., `package_unit`).  
   - `deliver` may require additional outputs (e.g., `tune_unit`) not explicitly listed in the acceptance rule.  
4. **Resource Constraints**:  
   - Work unit limits or hidden dependencies (e.g., `inspect` validation) may affect step execution in other scenarios.  

## Notes
- This skill applies to the observed instance (W06) and its fixed rules. Generalizations to other instances are not guaranteed.  
- A single trajectory cannot establish universal rules; dependencies and exceptions may vary.  
- Always verify `available_outputs` with `inspect` before proceeding to avoid irreversible failures.  
```