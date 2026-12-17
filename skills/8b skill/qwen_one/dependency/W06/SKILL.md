

### Reusable Skill: Core-Assembly Workflow with Prerequisite Checks

**Supported Rules and Applicability:**

1. **Initial Stock Inspection**  
   - **Rule**: Begin with `inspect` to identify available outputs in starting_stock.  
   - **Applicability**: All work orders (e.g., R01-R10).  
   - **Unresolved Cases**: If starting_stock contains partial outputs (e.g., R05), infer missing steps via dependencies.

2. **Sequential Processing Dependencies**  
   - **Rule**: Execute processing steps in order:  
     `treat_core → form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit`  
     (If prerequisites are met).  
   - **Applicability**: Complex product delivery (R05, R08, R10).  
   - **Counterexamples**:  
     - R11: Failed due to missing `form_core` prerequisite (skipped `treat_core`).  
     - R12: Failed due to missing `shape_joint` prerequisite (skipped `form_core`).  

3. **Submission Based on Target**  
   - **Rule**: Use `finish_work_order` for local outputs (e.g., `output:form_core` in R02) or `deliver` for delivery orders (e.g., R08).  
   - **Applicability**: All work orders.  
   - **Unresolved Cases**: Ambiguity in `product-vela` (R19) requires explicit acceptance rules.

4. **Intermediate Inspection**  
   - **Rule**: After each processing step, use `inspect` to confirm outputs and track completed operations.  
   - **Applicability**: All successful trajectories (R01-R10).  
   - **Counterexamples**: R16 failed due to missing `tune_unit` prerequisite (no inspection before submission).

5. **Prerequisite Enforcement**  
   - **Rule**: Skip steps if prerequisites are already met (e.g., R03: `activate_joint` directly).  
   - **Applicability**: Work orders with pre-existing outputs (R03, R04).  
   - **Unresolved Cases**: R17 required `assemble_unit` before `tune_unit`, but failed due to missing steps.

**Unresolved Alternatives:**  
- **Ambiguity in Product Acceptance**: R19 and R20 failed due to unclear `product-vela` rules.  
- **Optimal Call Efficiency**: R05 achieved 100% efficiency by following all steps, while R10 required 8 steps (suboptimal).  

**Skill Summary:**  
This skill ensures efficient workflow by prioritizing initial stock checks, enforcing sequential dependencies, and using appropriate submission tools. It avoids redundant steps and prevents failures by verifying prerequisites before processing.