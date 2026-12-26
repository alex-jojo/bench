

```markdown
# Skill: W12 Work Order Processing Guide

## Application Procedure
1. **Identify Target Deliverable**: Determine if the task is a local order (use `finish_work_order`) or a product/delivery order (use `deliver`).
2. **Check Starting Stock**: Use `inspect` to confirm available outputs (e.g., `treat_core`, `activate_joint`) and remaining resources.
3. **Follow Conditional Rules**: Execute steps based on the target output and prerequisites. Use `inspect` after each step to verify progress.
4. **Submit When Ready**: Use `finish_work_order` for local orders or `deliver` for product orders only after all required outputs are available.

## Conditional Rules

### 1. Direct Output Production
- **Target**: `output:treat_core`  
  - Apply `treat_core` directly if starting_stock contains no prior operations.  
  - **Exception**: If `form_core` or `calibrate_bench` are in starting_stock, this rule does not apply.  
- **Target**: `output:activate_joint`  
  - Apply `activate_joint` directly without prerequisites.  
  - **Exception**: If `treat_core` or `calibrate_bench` are required (unconfirmed in this instance).  
- **Target**: `output:shape_joint`  
  - Apply `shape_joint` only if `output:activate_joint` is available.  
  - **Exception**: If `calibrate_bench` or other tools are required (untested in this instance).

### 2. Sequential Dependencies
- **`form_core`** requires:  
  - `output:treat_core` (starting_stock)  
  - `output:shape_joint` (must be completed before `form_core`).  
- **`assemble_unit`** requires:  
  - `output:form_core` (must be completed before `assemble_unit`).  
- **`calibrate_bench`** requires:  
  - `output:treat_core` (starting_stock)  
  - `output:form_core` (completed via `form_core`).  
- **`tune_unit`** requires:  
  - All outputs from `assemble_unit`, `shape_joint`, `form_core`, `treat_core`, and `activate_joint` (must be completed before `tune_unit`).  
- **`package_unit`** requires:  
  - `output:assemble_unit` (must be completed before `package_unit`).  

### 3. Submission Rules
- **Local Order (e.g., `output:form_core`)**:  
  - Use `finish_work_order` after completing `form_core` and `treat_core`.  
  - **Exception**: If the target requires multiple outputs (e.g., `package_unit`), use `deliver`.  
- **Product/Delivery Order (e.g., `product-orion`)**:  
  - Use `deliver` only after all outputs in the acceptance rule are available (e.g., `assemble_unit`, `package_unit`, `tune_unit`).  
  - **Exception**: If `package_unit` is missing, delivery will fail (`publication_rejected`).  

### 4. Inspection and Resource Management
- Always use `inspect` after completing a tool to confirm outputs (e.g., `output:form_core`, `output:treat_core`).  
- If `work_units` drop below 1 during processing, the operation fails and the workpiece is scrapped.  
- Reuse completed outputs (e.g., `treat_core` from starting_stock) to avoid redundant steps.  

## Unresolved Cases
1. **`shape_joint` Prerequisites**:  
   - Could `shape_joint` require `calibrate_bench` or `tune_unit` in other contexts? This instance does not confirm.  
2. **`treat_core` Dependencies**:  
   - Is `treat_core` always a prerequisite for `form_core` (confirmed here) or could it be optional in other workflows?  
3. **`assemble_unit` Alternatives**:  
   - Could `assemble_unit` succeed without `form_core` if `treat_core` is present? This instance rules this out.  
4. **`deliver` Requirements**:  
   - Is `package_unit` always mandatory for delivery (confirmed here) or could it be optional in other configurations?  

## Evidence-Based Exceptions
- **`treat_core` Direct Use**: Confirmed in R01 (no prerequisites needed).  
- **`form_core` Failure**: R11 shows `form_core` fails without `treat_core`, confirming its necessity.  
- **`package_unit` Rejection**: R16 and R20 confirm `package_unit` is mandatory for delivery.  
- **`tune_unit` Prerequisites**: R15 shows `tune_unit` fails without all prior outputs, even if they are available.  

## Final Notes
- This skill applies to the observed instance (W12) and does not generalize to all scenarios.  
- Conflicts between rules (e.g., `treat_core` as direct output vs. prerequisite) apply under distinct conditions.  
- Always verify `available_outputs` via `inspect` before proceeding to avoid irreversible failures.
```