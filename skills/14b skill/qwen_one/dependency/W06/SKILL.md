

### Reusable Skill: Processing Dependency and Acceptance Rule Inference

**Rules and Applicability**  
1. **Direct Output Production** (e.g., `treat_core`, `form_core`, `activate_joint`, `shape_joint`):  
   - If the target is a single output (e.g., `output:treat_core`), **directly execute the corresponding tool** (e.g., `treat_core`) if no prerequisites are required.  
   - Use `inspect` to confirm available outputs and prerequisites before proceeding.  

2. **Product Assembly/Delivery** (e.g., `product-vela`, `delivered`):  
   - **Required sequence**:  
     - `form_core` → `treat_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`.  
   - All intermediate outputs must be completed **in order**; missing any step (e.g., skipping `assemble_unit`) results in `missing_processing_prerequisite`.  
   - Use `inspect` after each step to validate progress and ensure prerequisites are met.  

3. **Submission**:  
   - For **local outputs** (e.g., `output:form_core`), use `finish_work_order`.  
   - For **products** (e.g., `delivered`), use `deliver` **only after all assembly steps** are completed.  

**Unresolved Cases**  
- **Order of Independent Steps**: Some trajectories (e.g., R05, R07) reorder steps like `calibrate_bench` or `tune_unit` without failure. This suggests **independent operations** (e.g., `calibrate_bench` and `tune_unit`) may be reordered if prerequisites are met, but this requires further validation.  
- **Partial Prerequisites**: In R19, `assemble_unit` was completed but `deliver` failed due to `publication_rejected`. This implies **additional hidden acceptance rules** (e.g., quality checks) may apply to products, beyond just completing steps.  

**Key Observations**  
- **`inspect`** is critical for verifying prerequisites and available outputs before executing processing steps.  
- **Reusing existing outputs** (e.g., starting with `treat_core` in R02) reduces redundant steps.  
- **Failure Mode**: Attempting a tool without prerequisites (e.g., `assemble_unit` in R13) permanently scraps the workpiece.  

**Example Workflow for `delivered`**:  
1. `inspect` → confirm `treat_core` is present.  
2. `form_core` → `treat_core` (if missing).  
3. `activate_joint` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit`.  
4. `deliver` (only after all steps 2–7 are confirmed via `inspect`).  

**Counterexample Check**:  
- In R11, `form_core` failed because `treat_core` was not present. This aligns with the rule that `form_core` depends on `treat_core`.  
- In R12, `shape_joint` failed because `activate_joint` was missing, confirming that `shape_joint` depends on `activate_joint`.  

This skill ensures minimal calls by reusing existing outputs and strictly following prerequisite dependencies for product delivery.