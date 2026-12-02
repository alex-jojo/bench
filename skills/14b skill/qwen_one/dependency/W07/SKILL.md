

### Reusable Skill: Processing Dependencies and Product Acceptance

**Rule 1: Direct Output Production**  
If the required output is a standalone processing result (e.g., `output:treat_core`, `output:form_core`, `output:activate_joint`, `output:shape_joint`), execute the corresponding tool directly if no prerequisites are needed.  
- **Examples**:  
  - `treat_core` (R01): No prerequisites, execute `treat_core` directly.  
  - `form_core` (R02): Requires `treat_core` (already present in starting_stock).  

**Rule 2: Sequential Prerequisites for Assembly**  
For assembly-related outputs (e.g., `output:assemble_unit`), prerequisites include:  
1. Core processing: `treat_core` → `form_core`  
2. Joint processing: `activate_joint` → `shape_joint`  
- **Example**: R05 required `assemble_unit` → executed `treat_core`, `form_core`, `activate_joint`, `shape_joint`, then `assemble_unit`.  

**Rule 3: Post-Assembly Calibration and Tuning**  
After `assemble_unit`, complete:  
1. `calibrate_bench` (R06)  
2. `tune_unit` (R07)  
3. `package_unit` (R08)  
4. `deliver` (R08)  
- **Example**: R08 required delivery → executed `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`, then `deliver`.  

**Rule 4: Product Acceptance (product-nova)**  
For `product-nova`, prerequisites are:  
1. `activate_joint` → `shape_joint`  
2. `assemble_unit`  
3. `tune_unit`  
- **Example**: R07 submitted after `tune_unit`.  

**Unresolved Cases**:  
- **Counterexamples**:  
  - R11 failed because `form_core` required `treat_core` (missing).  
  - R12 failed because `shape_joint` required `activate_joint` (missing).  
- **Independent Operations**: Some steps (e.g., `calibrate_bench`) can be executed after `assemble_unit` regardless of other steps.  

**Action Plan**:  
1. **Inspect** starting_stock to identify available outputs.  
2. **Chain prerequisites** (e.g., `treat_core` → `form_core`, `activate_joint` → `shape_joint`).  
3. **Execute missing steps** in dependency order.  
4. **Submit** via `finish_work_order` (for local outputs) or `deliver` (for products).  

**Key Constraint**: Reusing existing outputs avoids redundant processing. If a required output is already present, skip its prerequisite steps.