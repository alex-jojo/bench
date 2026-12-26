

```markdown
# Skill: Comprehensive Work Order Execution for Product and Delivery Targets

## Application Procedure
1. **Identify Target Deliverable**: Determine if the order is for a local target (e.g., `output:treat_core`), a product (e.g., `product-luma`, `product-nova`), or a delivery order.  
2. **Check Starting Stock**: Use `inspect` to confirm available outputs and prerequisites.  
3. **Execute Required Steps**: Follow the sequence of tools based on the target, ensuring all prerequisites are met.  
4. **Submit via Appropriate Tool**: Use `finish_work_order` for local/product targets or `deliver` for delivery orders.  
5. **Handle Failures**: If a step fails, discard the workpiece and end the order (per "single-use" constraint).

---

## Conditional Rules

### **Local/Single-Output Targets**
- **Direct Production** (e.g., `output:treat_core`, `output:calibrate_bench`, `output:activate_joint`):  
  - If `treat_core` is in starting_stock and the target is `output:treat_core`, execute `treat_core` → `finish_work_order` (confirmed in R01).  
  - If `calibrate_bench` is in starting_stock and the target is `output:calibrate_bench`, execute `calibrate_bench` → `finish_work_order` (confirmed in R06).  
  - If `activate_joint` is in starting_stock and the target is `output:activate_joint`, execute `activate_joint` → `finish_work_order` (confirmed in R03).  

### **Product-Luma Target**  
- **Required Sequence**:  
  1. `form_core` (if not in starting_stock) → `assemble_unit` (requires `form_core`) → `finish_work_order` (confirmed in R05).  
  2. **Prerequisites**: `treat_core` must be in starting_stock (confirmed in R05).  
  3. **Note**: `calibrate_bench`, `shape_joint`, or `tune_unit` are not required for `product-luma` in this instance (R05).  

### **Product-Nova Target**  
- **Required Sequence**:  
  1. `treat_core` (if not in starting_stock) → `form_core` (requires `treat_core`) → `activate_joint` (if not in starting_stock) → `shape_joint` (requires `activate_joint`) → `calibrate_bench` → `assemble_unit` (requires `form_core` and `calibrate_bench`) → `tune_unit` (requires `assemble_unit`) → `finish_work_order` (confirmed in R10).  
  2. **Prerequisites**: `treat_core` and `form_core` must be present (confirmed in R10).  
  3. **Note**: `tune_unit` is mandatory for `product-nova` (R10).  

### **Delivery Orders**  
- **Required Sequence**:  
  1. Execute all steps for the target product (e.g., `product-nova` sequence).  
  2. `package_unit` (requires `tune_unit`) → `deliver` (confirmed in R20).  
  3. **Note**: `package_unit` is mandatory for delivery orders (R20).  

---

## Unresolved Cases

### **Dependencies**  
- **`form_core`**: Requires `calibrate_bench` and `shape_joint` (R11), but failure in R11 suggests additional unobserved prerequisites.  
- **`assemble_unit`**: Requires `form_core` (R13) and possibly `treat_core` (R14), but exact dependencies are unconfirmed.  
- **`tune_unit`**: Requires `assemble_unit` (R15) and possibly other steps (R16).  
- **`package_unit`**: Requires `tune_unit` (R17), but delivery may require additional steps (R20).  

### **Tool Variability**  
- **`finish_work_order` vs. `deliver`**: `finish_work_order` is valid for local/product targets; `deliver` is required for delivery orders (R01, R20).  
- **Redundant Steps**: Some steps (e.g., `calibrate_bench`) may be optional in certain workflows (R05, R10).  

### **Conflicts**  
- **`form_core` vs. `treat_core`**: `form_core` requires `treat_core` (R05), but `treat_core` is not a prerequisite for `form_core` in all cases (R14).  
- **`assemble_unit` vs. `tune_unit`**: `assemble_unit` is a prerequisite for `tune_unit` (R15), but `tune_unit` may be optional for some targets (R16).  

---

## Reservations  
- This skill applies to the observed instance (W01) and does not generalize to all possible configurations.  
- Unobserved dependencies (e.g., `calibrate_bench` for `shape_joint`) may affect workflows in other instances.  
- Failed submissions in this instance do not imply invalidity for other cases (per public task rules).  
```