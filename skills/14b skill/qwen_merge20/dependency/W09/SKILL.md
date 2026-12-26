

```markdown
# Skill: Execute Processing Steps for Target Output with Prerequisite Dependencies

## Application Procedure
1. **Inspect Initial State**  
   - Use `inspect` to confirm `available_outputs` and `starting_stock`.  
   - Identify required outputs for the target (e.g., `output:package_unit` for delivery).  

2. **Determine Required Processing**  
   - If a target output is missing in `starting_stock`, execute its corresponding tool (e.g., `treat_core` for `output:treat_core`).  
   - For product targets (e.g., `product-luma`, `product-vela`), ensure all outputs in the acceptance rule are present.  

3. **Execute Processing in Order**  
   - Follow prerequisite dependencies (see Conditional Rules).  
   - Example sequence for delivery:  
     `form_core` → `treat_core` → `shape_joint` → `activate_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`.  

4. **Submit When Ready**  
   - Use `finish_work_order` for local targets or `deliver` for product delivery.  
   - Confirm all required outputs are in `available_outputs` before submission.  

5. **Avoid Redundant Steps**  
   - Reusing existing outputs (e.g., `output:activate_joint` in `starting_stock`) skips unnecessary processing.  
   - Repeating completed operations scrapps the workpiece.  

---

## Conditional Rules

### Prerequisite Dependencies
- **`form_core`** requires `treat_core` (R11).  
- **`shape_joint`** requires `activate_joint` (R12).  
- **`assemble_unit`** requires `form_core`, `treat_core`, and `shape_joint` (R13).  
- **`calibrate_bench`** is required for `tune_unit` (R16).  
- **`tune_unit`** is required for `package_unit` (R17).  
- **`package_unit`** is required for `deliver` (R20).  

### Submission Validity
- `finish_work_order` succeeds only if all required outputs are in `available_outputs`.  
- `deliver` fails if `package_unit` is missing (R20).  

### Resource Constraints
- Processing costs work units; avoid attempts when units are exhausted.  
- Inspection (`inspect`) and submission (`deliver`, `finish_work_order`) cost zero work units.  

---

## Unresolved Cases
- **Dependency Ambiguity**:  
  - Whether `calibrate_bench` is required for `assemble_unit` (R13).  
  - Whether `treat_core` is strictly necessary for `product-luma` if `form_core` is present (R05).  

- **Alternative Sequences**:  
  - Reordering steps like `calibrate_bench` before `form_core` (R10).  
  - Whether `tune_unit` could bypass `calibrate_bench` in some contexts (R15).  

- **Untested Prerequisites**:  
  - `package_unit` may require additional steps beyond `tune_unit` (R17).  
  - `product-vela` might need `package_unit` or `tune_unit` (R19).  

---

## Notes
- **Starting Stock**: Reuse pre-existing outputs (e.g., `output:activate_joint`) to avoid redundant processing.  
- **Failed Steps**: A failed submission (e.g., `deliver`) indicates a missing prerequisite, not a tool error.  
- **Irreversible Actions**: Repeating a completed operation (e.g., re-running `form_core`) scrapps the workpiece.  
```