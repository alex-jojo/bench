

### Reusable Skill: Processing Dependency and Product Acceptance Logic

**Applicable Rules:**
1. **Direct Output Production:**  
   - If the target is a single output (e.g., `output:treat_core`, `output:form_core`), execute the corresponding tool directly (e.g., `treat_core`, `form_core`) and submit via `finish_work_order`.  
   - *Example:* R01 (target: `output:treat_core`) → `treat_core` → `finish_work_order`.

2. **Product Acceptance Requirements:**  
   - For product targets (e.g., `product-luma`, `product-solis`), multiple prerequisites must be satisfied. These include:  
     - Core processing: `treat_core` → `form_core` (if needed).  
     - Joint processing: `activate_joint` → `shape_joint` (if needed).  
     - Assembly: `assemble_unit`.  
     - Tuning: `tune_unit` (if required).  
     - Packaging: `package_unit` (if delivery is required).  
   - *Example:* R05 (target: `product-luma`) required `treat_core`, `form_core`, `activate_joint`, `shape_joint`, and `assemble_unit` in sequence.

3. **Submission Tool Selection:**  
   - Use `finish_work_order` for local targets (e.g., `output:treat_core`).  
   - Use `deliver` for delivery targets (e.g., `delivered`) after packaging (`package_unit`).  
   - *Example:* R08 (delivery target) required `package_unit` before `deliver`.

4. **Prerequisite Validation:**  
   - Tools require specific inputs (e.g., `form_core` requires `treat_core` in starting stock).  
   - If prerequisites are missing, the operation fails (e.g., R11 failed `form_core` due to missing `treat_core`).  
   - Always inspect (`inspect`) before acting to confirm available outputs and prerequisites.

5. **Efficiency:**  
   - Skip redundant steps if starting stock already contains required outputs (e.g., R02 skipped `treat_core` as it was preloaded).  
   - Minimize calls by reusing completed outputs (e.g., R10 reused `form_core` and `treat_core`).

**Unresolved Cases:**  
- Some product acceptance rules (e.g., `product-luma`, `product-solis`) may have overlapping or alternative paths, but the provided data shows consistent dependencies.  
- No explicit rules for partial acceptance or intermediate product validation were observed.  

**Action Plan for New Tasks:**  
1. Parse the target output and starting stock.  
2. Identify required tools based on the target (single output vs. product).  
3. Validate prerequisites via `inspect` and execute missing steps in order.  
4. Submit using the appropriate tool (`finish_work_order` or `deliver`).  

**Caveats:**  
- Always confirm prerequisites before executing tools to avoid irreversible failures.  
- Product acceptance may require strict order of operations (e.g., `assemble_unit` must follow `shape_joint`).