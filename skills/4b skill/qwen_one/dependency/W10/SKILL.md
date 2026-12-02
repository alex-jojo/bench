

**Skill: Sequential Processing with Prerequisite Checks**  
**Applicable Rules:**  
1. **Inspect First:** Begin with `inspect` to verify available outputs and prerequisites.  
2. **Process Required Output:** Execute the tool producing the target output (e.g., `treat_core`, `form_core`) if not already present in starting stock.  
3. **Reuse Available Outputs:** Use outputs from prior steps or starting stock as inputs for subsequent operations.  
4. **Submit on Completion:** Use `finish_work_order` or `deliver` when all required outputs are achieved, ensuring no missing prerequisites.  

**Unresolved Cases:**  
- **Starting Stock Prerequisites:** If starting stock includes intermediate outputs (e.g., `activated_joint`), skip redundant steps.  
- **Product Acceptance:** For multi-step products (e.g., `product-luma`), sequence operations like `form_core`, `assemble_unit`, and `package_unit` in order.  
- **Failure Scenarios:** If a step fails due to missing prerequisites (e.g., `form_core` without `treat_core`), the order is invalid.  

**Observations:**  
- Successful trajectories (e.g., R01, R02) follow: `inspect → process → inspect → submit`.  
- Failed trajectories (e.g., R11, R12) result from missing prerequisites, highlighting the need for strict prerequisite checks.  
- Product delivery (e.g., R08, R09) requires sequential processing of multiple outputs (e.g., `form_core`, `shape_joint`, `package_unit`) before submission.  

**Example Workflow:**  
- **Target:** `output:treat_core` (R01):  
  1. `inspect` → no outputs.  
  2. `treat_core` → success.  
  3. `inspect` → confirm `treat_core`.  
  4. `finish_work_order` → submit.  

- **Target:** `product-luma` (R05):  
  1. `inspect` → no outputs.  
  2. `form_core` → success.  
  3. `inspect` → confirm `form_core`.  
  4. `assemble_unit` → success.  
  5. `inspect` → confirm `assemble_unit`.  
  6. `finish_work_order` → submit.  

**Key Constraint:**  
Repeating operations or missing prerequisites (e.g., `form_core` without `treat_core`) invalidates the order, leading to failure. Always verify prerequisites via `inspect` before processing.