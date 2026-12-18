

```markdown
# Skill: W06 Work Order Execution Protocol

## Application Procedure
1. **Identify Target**: Determine if the work order requires a local deliverable (e.g., `output:treat_core`) or a product/delivery (e.g., `deliver`).  
2. **Check Starting Stock**: Use `inspect` to verify available outputs and starting_stock.  
3. **Execute Required Steps**: Follow the conditional rules below to produce outputs in the correct sequence.  
4. **Submit**: Use `finish_work_order` for local targets or `deliver` for product/delivery targets once all prerequisites are met.  

---

## Conditional Rules

### 1. **Direct Production (No Prerequisites)**  
- **If** the target is `output:treat_core` and starting_stock has no prior processing:  
  - Apply `treat_core` directly.  
  - Submit via `finish_work_order`.  
- **If** the target is `output:activate_joint` and starting_stock includes `output:activate_joint`:  
  - Apply `activate_joint` directly.  
  - Submit via `finish_work_order`.  
- **If** the target is `output:calibrate_bench` and starting_stock has no prior processing:  
  - Apply `calibrate_bench` directly.  
  - Submit via `finish_work_order`.  

### 2. **Sequential Processing for Assembly/Assembly-Station Output**  
- **If** the target is `output:assemble_unit`:  
  1. Ensure `output:form_core` and `output:shape_joint` are available (via `treat_core` or starting_stock).  
  2. Execute `assemble_unit` after `form_core`, `shape_joint`, and `treat_core` (if not pre-existing).  
  3. Submit via `finish_work_order`.  

### 3. **Delivery Workflow (Requires Full Chain)**  
- **If** the target is `deliver` or `product-vela`:  
  1. Ensure `output:shape_joint` is available (via `activate_joint` or starting_stock).  
  2. Execute `assemble_unit` after `form_core`, `shape_joint`, and `treat_core` (if not pre-existing).  
  3. Execute `calibrate_bench` (required for submission).  
  4. Execute `tune_unit` after `assemble_unit` and `calibrate_bench`.  
  5. Execute `package_unit` (mandatory for delivery).  
  6. Submit via `deliver`.  

### 4. **Joint Shaping with Preexisting Joint**  
- **If** `output:activate_joint` is in starting_stock:  
  - Apply `shape_joint` directly.  
  - Submit via `finish_work_order` if target is `output:shape_joint`.  

### 5. **Core-Related Dependencies**  
- **If** `form_core` is required:  
  - Ensure `output:shape_joint` and `output:calibrate_bench` are available (via prior steps).  
  - Execute `form_core` if not pre-existing.  
- **If** `treat_core` is required:  
  - Ensure `output:form_core` is available (via prior steps).  
  - Execute `treat_core` if not pre-existing.  

### 6. **Inspection and Validation**  
- **Before** executing any tool:  
  - Use `inspect` to confirm available_outputs and prerequisites.  
  - Skip redundant steps if outputs are already present.  

---

## Unresolved Cases

### 1. **Optional Steps in Delivery Workflow**  
- **Uncertainty**: Whether `calibrate_bench` or `tune_unit` can be omitted if their outputs are pre-existing (e.g., `calibrate_bench` in starting_stock).  
- **Evidence**: R06 suggests `calibrate_bench` is implicitly required for submission, but this is not explicitly stated in the tool’s acceptance rule.  

### 2. **Dependency Conflicts**  
- **Uncertainty**: If `form_core` is present but `treat_core` is missing, does `assemble_unit` still require `treat_core`?  
- **Evidence**: R13 and R14 indicate `treat_core` is not a direct prerequisite for `assemble_unit`, but its absence may affect success.  

### 3. **Alternative Paths**  
- **Uncertainty**: Could `calibrate_bench` or `assemble_unit` be reordered without affecting delivery success?  
- **Evidence**: R09 and R10 suggest linear ordering is valid, but no explicit rule prohibits parallel processing.  

### 4. **Unobserved Prerequisites**  
- **Uncertainty**: Are there hidden dependencies (e.g., `tune_unit` for `package_unit`) not documented in the tool descriptions?  
- **Evidence**: R17 and R18 indicate failures due to unmet prerequisites, but the exact requirements remain undefined.  

---

## Notes  
- **Single-Use Processing**: Repeating a completed operation scraps the workpiece.  
- **Submission Rules**: Use `finish_work_order` for local targets; use `deliver` for product/delivery.  
- **Failed Submissions**: A failed attempt invalidates the outcome for the observed case only.  
- **Generalization**: Rules apply to the observed instance (W06); exceptions may exist in other configurations.  
```