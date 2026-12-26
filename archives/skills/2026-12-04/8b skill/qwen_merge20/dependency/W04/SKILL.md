

```markdown
# Skill: W04 Work Order Execution Guide

## Application Procedure
1. **Start with Preexisting Stock**: Begin with `form_core`, `treat_core`, and `calibrate_bench` from starting_stock.  
2. **Core Preparation**: Execute `treat_core` → `form_core` if not already present.  
3. **Joint Processing**:  
   - Run `activate_joint` **only if** `form_core` is completed.  
   - Run `shape_joint` **only if** `activate_joint` is completed.  
4. **Assembly and Tuning**:  
   - Execute `assemble_unit` **after** `shape_joint` and `activate_joint`.  
   - Run `tune_unit` **only if** `calibrate_bench` is present.  
5. **Packaging**: Execute `package_unit` **only if** `tune_unit` is completed.  
6. **Submission**:  
   - Use `finish_work_order` for local orders (requires all outputs in the acceptance rule).  
   - Use `deliver` for product orders (requires all outputs except preexisting `calibrate_bench`).  

## Conditional Rules
- **Direct Tool Use**:  
  - `calibrate_bench` can be applied directly if not in starting_stock.  
  - `tune_unit` can be applied directly if `calibrate_bench` is present.  
- **Dependency Checks**:  
  - `activate_joint` requires `form_core` (observed in R03/R05).  
  - `shape_joint` requires `form_core` or `activate_joint` (R12/R13).  
  - `assemble_unit` requires `shape_joint` and `activate_joint` (R14/R19).  
  - `package_unit` requires `tune_unit` (R17).  
- **Submission Validation**:  
  - `finish_work_order` is valid only if all outputs in the acceptance rule are present.  
  - `deliver` is valid only if all outputs except `calibrate_bench` are present.  

## Unresolved Cases
1. **Form Core Prerequisites**:  
   - Uncertain if `form_core` requires `calibrate_bench` (R11) or if it is standalone (R01).  
2. **Joint Activation Dependencies**:  
   - Uncertain if `activate_joint` requires `shape_joint` (R12) or only `form_core` (R03).  
3. **Package Unit Requirements**:  
   - While `tune_unit` is implied (R17), untested if `assemble_unit` or other steps are also required.  
4. **Core Treatment vs. Formation**:  
   - Uncertain if `treat_core` is a prerequisite for `form_core` (R02) or if they are independent (R01).  
5. **Product-Specific Rules**:  
   - `product-solis` and `product-luma` may require additional steps (e.g., `assemble_unit`, `package_unit`) not observed in this instance.  

## Notes
- **Error Handling**: Repeating a completed operation scrapes the workpiece; avoid redundant steps.  
- **Resource Constraints**: Work units are limited; prioritize steps with confirmed dependencies first.  
- **Generalization**: This skill applies to the observed conditions in W04. Adjust steps for other instances based on acceptance rules.  
```