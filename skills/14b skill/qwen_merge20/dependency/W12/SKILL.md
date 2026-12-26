

```markdown
# Skill: Task Execution for Product Assembly and Delivery

## Application Procedure
1. **Inspect Initial State**  
   Use `inspect` to determine available outputs from `starting_stock` and remaining work units.  
2. **Identify Target Requirements**  
   Determine the required outputs based on the target (e.g., `product-orion`, `output:package_unit`, etc.).  
3. **Execute Required Processing**  
   Follow the sequence of operations ensuring all prerequisites are met (see Conditional Rules).  
4. **Validate Completion**  
   Use `inspect` to confirm all required outputs are available and no steps are repeated.  
5. **Submit via Correct Tool**  
   Use `deliver` for product delivery or `finish_work_order` for local targets once all acceptance rules are satisfied.  

---

## Conditional Rules

### Core-Forming Workflow
- **`form_core` requires `treat_core`** as a prerequisite.  
- If `treat_core` is not in `starting_stock`, execute it first.  
- If `form_core` fails without `treat_core`, the workpiece is scrapped.  

### Assembly and Packaging Workflow
- **`assemble_unit` requires `form_core` and `treat_core`** (both must be in `available_outputs`).  
- **`package_unit` requires `assemble_unit` and `tune_unit`** (both must be completed).  
- **`deliver` requires `package_unit`** and all intermediate outputs for the target product.  

### Joint and Calibration Workflow
- **`shape_joint` requires `activate_joint`** (must be in `starting_stock` or completed).  
- **`calibrate_bench` requires `shape_joint` and `activate_joint`** (both must be completed).  
- **`tune_unit` requires `assemble_unit` and `shape_joint`** (both must be completed).  

### Product-orion Acceptance Rules
- **Required Outputs**:  
  `output:treat_core`, `output:form_core`, `output:assemble_unit`, `output:shape_joint`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`.  
- **Submission**: Use `finish_work_order` only after all seven outputs are available.  

---

## Unresolved Cases
1. **Optional Dependencies**:  
   - Are `calibrate_bench` or `tune_unit` strictly required for all product types, or can they be omitted in specific cases?  
   - Could `treat_core` be skipped if `form_core` is already present in `starting_stock`?  

2. **Reordering Flexibility**:  
   - Can independent operations (e.g., `tune_unit` before `calibrate_bench`) be reordered without failure?  
   - Is `package_unit` always required for delivery, or are there exceptions?  

3. **Input Dependencies**:  
   - Are the exact inputs for `assemble_unit` and `calibrate_bench` explicitly defined, or are they inferred from tool failures?  

---

## Constraints and Warnings
- **Single-Use Processing**: Repeating a completed operation (e.g., `form_core` after it has been executed) permanently scrapps the workpiece.  
- **Work Unit Limits**: Each processing step consumes 1 work unit. Ensure sufficient units remain to complete all required steps.  
- **Submission Rules**:  
  - Use `deliver` only after `package_unit` is completed.  
  - Use `finish_work_order` for local targets (e.g., `output:form_core`) once the specific output is available.  

```