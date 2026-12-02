

# Skill: W05 Work Order Execution for Product Delivery  

## Application Procedure  
1. **Initialize**: Begin with the starting_stock and use `inspect` to confirm available outputs.  
2. **Core Preparation**:  
   - If `output:form_core` is not in starting_stock, execute `form_core` **after** `calibrate_bench` and `shape_joint` (see Rule 11).  
   - If `output:treat_core` is in starting_stock, skip `treat_core` tool.  
3. **Joint Processing**:  
   - Execute `shape_joint` **only if** `output:activate_joint` is available (from starting_stock or via `activate_joint` tool).  
4. **Assembly**:  
   - Run `assemble_unit` **only if** `output:shape_joint`, `output:form_core`, and `output:treat_core` are available.  
5. **Calibration**:  
   - Execute `calibrate_bench` **before** `tune_unit` (see Rule 12).  
6. **Tuning**:  
   - Run `tune_unit` **after** `assemble_unit` and `calibrate_bench` (see Rule 17).  
7. **Packaging**:  
   - Execute `package_unit` **only if** `output:assemble_unit`, `output:calibrate_bench`, and `output:treat_core` are available.  
8. **Submission**:  
   - If the target is a **local order**, use `finish_work_order` **only if** `output:form_core` and `output:treat_core` are available (see Rule 6).  
   - If the target is a **product delivery**, use `deliver` **only if** all outputs in the acceptance rule (e.g., `assemble_unit`, `tune_unit`, `package_unit`) are available.  

---

## Conditional Rules  
- **Direct Processing**:  
  - `treat_core` can be applied directly if `output:treat_core` is in starting_stock (Rule 1).  
  - `activate_joint` can be applied directly if no prerequisites are missing (Rule 3).  
- **Prerequisite Checks**:  
  - `form_core` requires `calibrate_bench` and `shape_joint` (Rule 11).  
  - `shape_joint` requires `activate_joint` (Rule 12).  
  - `assemble_unit` requires `shape_joint`, `form_core`, and `treat_core` (Rule 14).  
  - `tune_unit` requires `assemble_unit`, `calibrate_bench`, and `treat_core` (Rule 17).  
  - `package_unit` requires `assemble_unit`, `calibrate_bench`, and `treat_core` (Rule 18).  
- **Submission**:  
  - Use `finish_work_order` for local orders requiring `form_core` and `treat_core` (Rule 6).  
  - Use `deliver` for product delivery if all acceptance rule outputs are available (Rule 8).  

---

## Unresolved Cases  
1. **Hidden Prerequisites**:  
   - `treat_core` may require an unlisted input (e.g., a formed core) if starting_stock is incomplete (Rule 1).  
   - `shape_joint` may require additional steps (e.g., `tune_unit`) not observed in this instance (Rule 12).  
2. **Tool Order Flexibility**:  
   - `calibrate_bench` could precede `form_core` in alternative workflows (Rule 10).  
   - `assemble_unit` might be executed without `calibrate_bench` in some configurations (Rule 14).  
3. **Submission Ambiguity**:  
   - If `package_unit` is missing, `deliver` may fail even with `assemble_unit` and `tune_unit` (Rule 18).  
   - `finish_work_order` could be used for product-vela targets if `calibrate_bench` or `tune_unit` are omitted (Rule 19).  

---

## Notes  
- **Avoid Redundancy**: Repeating completed operations (e.g., reusing `shape_joint`) permanently scraps the workpiece (Rule 10).  
- **Resource Limits**: Ensure sufficient work units; failed steps consume one call (Rule 1).  
- **Inspection**: Use `inspect` to verify prerequisites before executing tools (Rule 8).  

This skill integrates all observed rules, prioritizes minimal steps, and accounts for unresolved ambiguities in the instance.