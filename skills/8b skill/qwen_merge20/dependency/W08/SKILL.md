

```markdown
# W08 Skill: Core-Driven Product Assembly and Delivery Workflow

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to confirm `available_outputs` and `starting_stock`.  
2. **Determine Target Output**: Identify the required deliverable (e.g., `output:assemble_unit`, `output:calibrate_bench`, or `output:deliver`).  
3. **Check Prerequisites**: Validate all required inputs for the target tool using `inspect` or starting_stock.  
4. **Execute Required Steps**: Process tools in sequence, ensuring prerequisites are met before activation.  
5. **Submit Final Output**: Use `finish_work_order` for local orders or `deliver` for product delivery once all acceptance rule outputs are available.  

---

## Conditional Rules
### **Direct Processing Rules**
- **`treat_core`**:  
  - Apply directly if `output:treat_core` is in `starting_stock` (no prior steps needed).  
  - Submit via `finish_work_order` immediately after.  
- **`form_core`**:  
  - Requires `output:treat_core` (starting_stock) and `output:shape_joint` (pre-processed).  
  - Apply `form_core` only after both prerequisites are confirmed.  
- **`shape_joint`**:  
  - Requires `output:activate_joint` (starting_stock).  
  - Apply directly if `output:activate_joint` is available.  
- **`assemble_unit`**:  
  - Requires `output:form_core`, `output:shape_joint`, and `output:activate_joint` (all must be confirmed via `inspect`).  
  - Apply `assemble_unit` only after all prerequisites are met.  

### **Sequential Processing Rules**
- **`calibrate_bench`**:  
  - Requires `output:assemble_unit` and `output:shape_joint` (both must be confirmed).  
  - Apply after completing `assemble_unit` and `shape_joint`.  
- **`tune_unit`**:  
  - Requires `output:calibrate_bench` (must be confirmed).  
  - Apply after `calibrate_bench` is completed.  
- **`package_unit`**:  
  - Requires `output:assemble_unit`, `output:calibrate_bench`, and `output:tune_unit` (all must be confirmed).  
  - Apply only if all three are available.  

### **Submission Rules**
- **Local Orders**:  
  - Use `finish_work_order` if the target output is explicitly listed in the acceptance rule (e.g., `output:assemble_unit`).  
- **Product Delivery**:  
  - Use `deliver` only after all outputs in the acceptance rule (e.g., `output:package_unit`) are confirmed.  
  - Ensure `output:package_unit` is generated before submission.  

---

## Unresolved Cases
1. **Dependency Ambiguity**:  
   - **`form_core`**: Requires `output:treat_core` and `output:shape_joint` (confirmed), but the necessity of `calibrate_bench` remains untested.  
   - **`assemble_unit`**: Requires `output:form_core`, `output:shape_joint`, and `output:activate_joint` (confirmed), but the role of `calibrate_bench` is unresolved.  
2. **Order Flexibility**:  
   - The sequence of `calibrate_bench` and `tune_unit` may vary; the trajectory only validates one valid order.  
3. **Redundant Outputs**:  
   - `output:activate_joint` and `output:treat_core` are pre-supplied but may be required for downstream steps in other instances.  
4. **Reprocessing Risks**:  
   - Reprocessing pre-existing outputs (e.g., `treat_core`) triggers `candidate_void` (observed in R20), but the exact conditions for this failure are not fully documented.  

---

## Key Constraints
- **Single-Use Processing**: Once a tool is applied, its output cannot be reused. Repeating a completed operation scraps the workpiece.  
- **Resource Limits**: Each processing step consumes 1 work unit. Ensure sufficient units before initiating steps.  
- **Inspection Requirement**: Always use `inspect` to verify prerequisites before activating tools.  
- **Submission Validity**:  
  - `finish_work_order` requires all outputs in the target’s acceptance rule.  
  - `deliver` requires all outputs in the product’s acceptance rule (e.g., `output:package_unit`).  

---
``` 

This skill integrates all observed dependencies, prioritizes prerequisite checks, and resolves conflicts by specifying conditions under which each rule applies. Unresolved cases are explicitly noted to avoid overgeneralization.