

# Synthesized Skill: Ordered Processing for Product Acceptance in W09

## Application Procedure
1. **Inspect Starting Stock**  
   Use `inspect` to confirm available outputs and remaining resources. This identifies whether required prerequisites (e.g., `output:form_core`, `output:activate_joint`) are already present.

2. **Process Core Components**  
   - If `output:treat_core` is missing, execute `treat_core` (R01).  
   - If `output:form_core` is missing, execute `form_core` (R02), ensuring `treat_core` is completed first (R11).  

3. **Joint and Fixture Preparation**  
   - Execute `activate_joint` to produce `output:activate_joint` (R03).  
   - If `output:shape_joint` is missing, execute `shape_joint` (R04), requiring `output:activate_joint` as a prerequisite (R12).  
   - Execute `calibrate_bench` to produce `output:calibrate_bench` (R14), ensuring it is completed before dependent steps like `assemble_unit` (R13).  

4. **Assembly and Tuning**  
   - Execute `assemble_unit` (R05), requiring `output:form_core` and `output:calibrate_bench` (R13).  
   - Execute `tune_unit` (R07), requiring `output:assemble_unit`, `output:shape_joint`, and `output:calibrate_bench` (R15, R16).  

5. **Packaging and Delivery**  
   - Execute `package_unit` (R17), requiring `output:assemble_unit` and `output:tune_unit` (R17).  
   - Submit via `deliver` (R08, R20), ensuring all product-specific outputs (e.g., `output:package_unit`) are present.  

6. **Submission**  
   Use `finish_work_order` for local targets or `deliver` for product delivery, confirming all acceptance rules are met via `inspect` (R05, R19).

---

## Conditional Rules
- **Core Treatment Dependency**:  
  - `form_core` requires `treat_core` (R11).  
  - If `treat_core` is already in starting_stock, it is reused (R01).  

- **Joint Shaping Dependency**:  
  - `shape_joint` requires `output:activate_joint` (R12).  
  - If `output:activate_joint` is missing, execute `activate_joint` first (R03).  

- **Calibration Order**:  
  - `calibrate_bench` must be completed before `assemble_unit` (R13, R14).  

- **Delivery Prerequisites**:  
  - `deliver` requires `output:package_unit`, which depends on `assemble_unit` and `tune_unit` (R17, R20).  
  - If `package_unit` is missing, execution fails irreversibly (R17).  

- **Single-Use Processing**:  
  - Repeating any completed operation (e.g., `treat_core`) scrapps the workpiece (R01, R02).  

---

## Unresolved Cases
1. **Untested Dependencies**:  
   - Could `tune_unit` require `package_unit` or `form_core` as prerequisites? (R15, R16)  
   - Is `calibrate_bench` required for `treat_core` or `form_core` in some configurations? (R14, R11)  

2. **Alternative Paths**:  
   - Are there valid workflows that skip `calibrate_bench` if the fixture is pre-calibrated? (R14)  
   - Could `assemble_unit` bypass `form_core` if `treat_core` is sufficient? (R13, R05)  

3. **Submission Tools**:  
   - When to use `finish_work_order` vs. `deliver` for product acceptance? (R05, R19)  

4. **Order Flexibility**:  
   - Are steps like `tune_unit` and `package_unit` reorderable? (R07, R17)  

---

## Notes
- Always use `inspect` to validate available outputs before proceeding (R05, R17).  
- Prioritize completing prerequisites for downstream steps (e.g., `form_core` → `assemble_unit` → `tune_unit` → `package_unit`).  
- Avoid repeating steps to prevent irreversible workpiece loss (R01, R02).