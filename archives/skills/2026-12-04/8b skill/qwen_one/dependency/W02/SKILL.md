

### Reusable Skill: Core-Driven Assembly Workflow

**Supported Rules:**
1. **Dependency Chain:**  
   - If `treated_core` is present, directly produce `form_core`.  
   - If `activated_joint` is present, directly produce `shape_joint`.  
   - If `form_core` and `shape_joint` are present, proceed to `assemble_unit`.  
   - If `calibrate_bench` is absent, perform it before `form_core` or `assemble_unit`.  
   - If `package_unit` is required, perform it after `assemble_unit` and before submission.

2. **Submission Logic:**  
   - Use `finish_work_order` for local/product targets (e.g., `output:form_core`, `product-nova`).  
   - Use `deliver` for delivery targets (e.g., `delivered`) after packaging.  
   - Ensure all acceptance rules are met before submission (e.g., `product-luma` requires `assemble_unit`, `calibrate_bench`, and `package_unit`).

3. **Error Handling:**  
   - If a step fails (e.g., `form_core` fails due to missing `calibrate_bench`), inspect the `episode_completed_operations` and retry the prerequisite step.  
   - If `inspect` reports missing outputs, prioritize steps that unlock required dependencies (e.g., `calibrate_bench` before `form_core`).

**Unresolved Cases:**  
- **Variability in Prerequisites:** Some workflows (e.g., R02) skip `calibrate_bench` if `form_core` is already enabled by starting stock, while others (e.g., R11) fail without it. The skill preserves this ambiguity but recommends checking `starting_stock` first.  
- **Product-Specific Rules:** For `product-nova` (R05, R07), the sequence `activate_joint → shape_joint → assemble_unit → tune_unit` is critical, but the exact order of `calibrate_bench` and `treat_core` remains flexible.  

**Key Observations:**  
- **Sequential Dependencies:** Most workflows require a fixed order (e.g., `treat_core → form_core → assemble_unit`).  
- **Inspection as a Diagnostic Tool:** `inspect` is used to verify outputs and detect missing prerequisites.  
- **Efficiency:** Successful trajectories minimize redundant steps (e.g., R01 completes in 2 steps by leveraging starting stock).  

This skill balances automation with adaptability, ensuring compliance with fixed rules while accommodating observed variations in starting conditions.