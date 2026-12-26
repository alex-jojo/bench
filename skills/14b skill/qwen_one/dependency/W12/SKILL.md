

### Reusable Skill: Processing Dependencies and Product Acceptance

**Rule 1: Direct Output Production**  
- To produce a **single output** (e.g., `output:treat_core`, `output:form_core`), perform the corresponding processing step directly if no prerequisites are required.  
  - Example: `treat_core` (R01), `activate_joint` (R03), `shape_joint` (R04).  
- If prerequisites exist (e.g., `form_core` requires `treat_core`), ensure the prerequisite is already present or produced first.  
  - Example: R02 (produced `form_core` after `treat_core` was in starting stock).

**Rule 2: Product Assembly Dependencies**  
- For **product-orion** or **delivery** targets, all intermediate outputs must be completed in a specific dependency order:  
  1. **Core Processing**:  
     - `treat_core` → `form_core` (R02, R05).  
  2. **Joint Processing**:  
     - `activate_joint` → `shape_joint` (R03, R04).  
  3. **Assembly & Calibration**:  
     - `assemble_unit` (requires `form_core` and `activate_joint`) → `calibrate_bench` (requires `shape_joint` and `activate_joint`).  
  4. **Final Tuning & Packaging**:  
     - `tune_unit` (requires `calibrate_bench` and `assemble_unit`) → `package_unit` (requires `tune_unit` and `assemble_unit`).  

**Rule 3: Submission**  
- Use `finish_work_order` for local outputs (e.g., `output:treat_core`).  
- Use `deliver` for product-orion delivery (R08, R09) after all dependencies are met.  
- **Failure Cases**: Missing prerequisites (e.g., R11 failed `form_core` without `treat_core`; R12 failed `shape_joint` without `activate_joint`).  

**Unresolved Cases**:  
- Some intermediate steps (e.g., `calibrate_bench`, `tune_unit`) may have multiple valid dependency paths, but the above rules cover the observed patterns.  
- The exact acceptance rules for `product-orion` are inferred from successful cases (R05, R07, R08) but not explicitly defined in the context.  

**Action Plan**:  
1. Inspect starting stock to identify missing prerequisites.  
2. Execute required processing steps in dependency order.  
3. Submit via `finish_work_order` or `deliver` only when all outputs are available.