

# Synthesized Skill: Work Order Execution for Target Output Production

## Application Procedure

1. **Initial Inspection**  
   Use `inspect` to confirm available outputs from `starting_stock` and verify the target output requirement (local or product).

2. **Direct Submission Check**  
   If the target output is explicitly present in `starting_stock` (e.g., `output:treat_core`), submit via `finish_work_order` immediately. Skip all processing steps to avoid scrapping the workpiece.

3. **Prerequisite Validation**  
   For any required processing step:  
   - Check if all prerequisites (inputs) are available in `available_outputs` (via `inspect`).  
   - If prerequisites are unmet, skip the step and proceed to next required steps.  
   - Never repeat a completed operation (e.g., re-running `form_core` after success) to avoid scrapping.

4. **Processing Sequence**  
   Execute required tools in a valid order, reusing outputs where possible. Example sequences:  
   - `form_core` → `assemble_unit` → `package_unit` for product delivery.  
   - `shape_joint` → `calibrate_bench` → `tune_unit` for product-orion.  
   - `activate_joint` → `shape_joint` for shaped joint output.  

5. **Final Submission**  
   - For **local outputs** (e.g., `output:assemble_unit`), use `finish_work_order`.  
   - For **product delivery**, ensure all acceptance-rule outputs are present (e.g., `output:package_unit`, `output:calibrate_bench`) and submit via `deliver`.

---

## Conditional Rules

| **Target Output**         | **Required Prerequisites**                                                                 | **Valid Tool Sequence**                                                                 |
|---------------------------|---------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| `output:treat_core`       | None (if present in `starting_stock`)                                                       | Direct submission via `finish_work_order`                                               |
| `output:form_core`        | `output:treat_core` (if not in `starting_stock`)                                            | `form_core` → `assemble_unit` (if `assemble_unit` is required)                          |
| `output:assemble_unit`    | `output:form_core`                                                                          | `form_core` → `assemble_unit`                                                           |
| `output:package_unit`     | `output:assemble_unit`                                                                      | `assemble_unit` → `package_unit`                                                        |
| `output:calibrate_bench`  | None (if target is `output:calibrate_bench`)                                                | Direct submission via `finish_work_order`                                               |
| `output:shape_joint`      | `output:activate_joint` (if not in `starting_stock`)                                        | `activate_joint` → `shape_joint`                                                        |
| `product-orion`           | `output:shape_joint`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit` | `shape_joint` → `calibrate_bench` → `tune_unit` → `package_unit`                        |
| **Delivery**              | All acceptance-rule outputs (e.g., `output:package_unit`, `output:calibrate_bench`)       | Complete all required steps (e.g., `form_core` → `assemble_unit` → `package_unit`) → `deliver` |

---

## Unresolved Cases

1. **Uncertain Dependencies**  
   - Whether `calibrate_bench` or `tune_unit` are universally required for `product-orion` or other products.  
   - If `treat_core` can substitute for `form_core` in some contexts (not confirmed in R13).  

2. **Order Flexibility**  
   - Reordering independent operations (e.g., `calibrate_bench` before `shape_joint`) may be valid but untested.  

3. **Implicit Prerequisites**  
   - Some tools (e.g., `tune_unit`, `package_unit`) may require unlisted prerequisites (e.g., `output:calibrate_bench`, `output:treat_core`) not explicitly stated in tool descriptions.  

4. **Starting Stock Ambiguity**  
   - Whether pre-existing outputs in `starting_stock` (e.g., `output:activate_joint`) are prerequisites for other steps or coincidental.  

---

## Key Constraints

- **Single-Use Processing**: Repeating a completed operation (e.g., re-running `form_core`) permanently scraps the workpiece.  
- **Resource Limits**: Each processing attempt costs 1 work unit. Ensure sufficient resources before executing.  
- **Submission Rules**:  
  - Use `finish_work_order` for local outputs (e.g., `output:assemble_unit`).  
  - Use `deliver` only when all product acceptance-rule outputs are present.  

---

## Example Workflow for `product-orion` Delivery

1. **Inspect** starting_stock: Confirm presence of `output:activate_joint`.  
2. **Process**:  
   - `shape_joint` (requires `output:activate_joint`).  
   - `calibrate_bench` (no prerequisites).  
   - `tune_unit` (no prerequisites).  
   - `package_unit` (requires `assemble_unit` → `form_core` must be executed first).  
3. **Submit**: `deliver` after all acceptance-rule outputs are confirmed via `inspect`.  

---

**Note**: This skill assumes observed dependencies and avoids generalizing untested scenarios. Always validate prerequisites via `inspect` before executing steps.