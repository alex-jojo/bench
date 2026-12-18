

# Skill: W01 Work Order Execution Guide  
**Purpose**: Execute work orders for W01 instance with minimal calls, ensuring compliance with target deliverables, dependencies, and submission rules.  

---

## Application Procedure  
1. **Identify Target Deliverable**:  
   - Determine if the target is a **local order** (e.g., `output:treat_core`, `output:calibrate_bench`) or a **product/delivery order** (e.g., `product-luma`, `product-nova`, `deliver`).  
   - Use `inspect` to confirm starting_stock and available_outputs before proceeding.  

2. **Follow Conditional Rules**:  
   - Execute steps based on the target and prerequisites.  
   - Use `finish_work_order` for local targets; use `deliver` for product/delivery orders.  

3. **Handle Dependencies**:  
   - Ensure all prerequisites are met before invoking a tool.  
   - If a tool fails, scrap the workpiece and end the order (per single-use constraint).  

4. **Submit When Ready**:  
   - Submit via `finish_work_order` or `deliver` only when all required outputs are available.  

---

## Conditional Rules  

### **Rule 1: Direct Treated Core Production**  
- **If**: Target is `output:treat_core` and starting_stock has no processed outputs.  
- **Then**:  
  1. Execute `treat_core`.  
  2. Submit via `finish_work_order`.  
- **Exception**: If `treat_core` fails, scrap and end.  

### **Rule 2: Form Core via Treated Core Input**  
- **If**: Target is `output:form_core` and `output:treat_core` is present in starting_stock.  
- **Then**:  
  1. Execute `form_core`.  
  2. Submit via `finish_work_order`.  
- **Exception**: If `form_core` fails, scrap and end.  

### **Rule 3: Activated Joint Production**  
- **If**: Target is `output:activate_joint` and no prerequisites are needed.  
- **Then**:  
  1. Execute `activate_joint`.  
  2. Submit via `finish_work_order`.  
- **Exception**: If `activate_joint` fails, scrap and end.  

### **Rule 4: Shaped Joint via Activated Joint**  
- **If**: Target is `output:shape_joint` and `output:activate_joint` is in starting_stock.  
- **Then**:  
  1. Execute `shape_joint`.  
  2. Submit via `finish_work_order`.  
- **Exception**: If `shape_joint` fails, scrap and end.  

### **Rule 5: Product-Luma Assembly Sequence**  
- **If**: Target is `product-luma` and starting_stock includes `output:treat_core`.  
- **Then**:  
  1. Execute `form_core` (requires `treat_core`).  
  2. Execute `activate_joint`.  
  3. Execute `shape_joint`.  
  4. Execute `assemble_unit`.  
  5. Submit via `finish_work_order`.  
- **Exception**: If any step fails, scrap and end.  

### **Rule 6: Product-Nova Assembly Sequence**  
- **If**: Target is `product-nova` and starting_stock includes `output:treat_core` and `output:form_core`.  
- **Then**:  
  1. Execute `activate_joint`.  
  2. Execute `shape_joint`.  
  3. Execute `calibrate_bench`.  
  4. Execute `assemble_unit`.  
  5. Execute `tune_unit`.  
  6. Submit via `finish_work_order`.  
- **Exception**: If any step fails, scrap and end.  

### **Rule 7: Delivery Order Requirements**  
- **If**: Target is `deliver` and all outputs in the acceptance rule are available.  
- **Then**:  
  1. Execute `package_unit` (required for delivery).  
  2. Submit via `deliver`.  
- **Exception**: If `package_unit` fails or outputs are missing, scrap and end.  

### **Rule 8: Calibrated Fixture Production**  
- **If**: Target is `output:calibrate_bench` and starting_stock has no pre-existing outputs.  
- **Then**:  
  1. Execute `calibrate_bench`.  
  2. Submit via `finish_work_order`.  
- **Exception**: If `calibrate_bench` fails, scrap and end.  

### **Rule 9: Assemble Unit Prerequisites**  
- **If**: Target is `assemble_unit` and `output:form_core` is available.  
- **Then**:  
  1. Execute `assemble_unit`.  
  2. Submit via `finish_work_order`.  
- **Exception**: If `assemble_unit` fails, scrap and end.  

### **Rule 10: Tune Unit Dependency**  
- **If**: Target is `tune_unit` and `assemble_unit` output is available.  
- **Then**:  
  1. Execute `tune_unit`.  
  2. Submit via `finish_work_order`.  
- **Exception**: If `tune_unit` fails, scrap and end.  

### **Rule 11: Package Unit Dependency**  
- **If**: Target is `package_unit` and `tune_unit` output is available.  
- **Then**:  
  1. Execute `package_unit`.  
  2. Submit via `deliver` (for delivery orders).  
- **Exception**: If `package_unit` fails, scrap and end.  

---

## Unresolved Cases  

1. **Dependency Conflicts**:  
   - `form_core` may require `calibrate_bench` and `shape_joint` (R11), but some sources suggest it can be done directly if `treat_core` is present (R02). This conflict is unresolved and depends on the target.  

2. **Tool Prerequisites**:  
   - `assemble_unit` requires `form_core` (R13) and possibly `treat_core` (R14), but evidence is inconclusive.  
   - `tune_unit` may require `assemble_unit` (R15) or additional steps (R16).  

3. **Submission Tool Choice**:  
   - `deliver` is valid for product/delivery orders, but its use for local targets (e.g., `product-luma`) is untested (R02).  

4. **Missing Prerequisites**:  
   - `shape_joint` requires `activate_joint` (R12), but some sources suggest it may not (R04).  
   - `package_unit` may require `tune_unit` (R17), but its necessity for delivery is unconfirmed (R20).  

5. **Tool Failures**:  
   - If a tool fails (e.g., `form_core` fails due to unobserved dependencies), the workpiece is scrapped (R11).  

---

## Notes  
- **Single-Use Constraint**: Repeating a completed tool (e.g., `treat_core`) scrapes the workpiece.  
- **Resource Limits**: Work units are limited; failed steps reduce available units.  
- **Inspection**: Use `inspect` to verify outputs and prerequisites before proceeding.  

This skill is provisional and applies only to the observed conditions in W01. Generalization requires further validation.