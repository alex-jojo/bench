

### Reusable Skill: Processing Dependencies and Product Acceptance

**Rules and Applicability**  
1. **Direct Output Production**:  
   - To produce a single output (e.g., `output:treat_core`, `output:form_core`), execute the corresponding tool directly if no prerequisites are required.  
   - Example: `treat_core` → `output:treat_core` (R01, R02).  

2. **Sequential Dependencies**:  
   - Certain tools require prior outputs:  
     - `shape_joint` → requires `output:activate_joint` (R03, R04).  
     - `assemble_unit` → requires `output:shape_joint`, `output:form_core`, and `output:treat_core` (R05, R06).  
     - `calibrate_bench` → requires `output:assemble_unit` (R06, R07).  
     - `package_unit` → requires `output:tune_unit` and `output:calibrate_bench` (R08, R09).  

3. **Product Acceptance**:  
   - Delivering a product (`delivered`) requires:  
     - `output:form_core`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, and `output:package_unit` (R08, R09, R10).  
   - Submitting a product-nova requires all intermediate steps up to `output:package_unit` (R07, R18).  

4. **Submission Tools**:  
   - Use `finish_work_order` for single-output targets (e.g., `output:treat_core`).  
   - Use `deliver` for product delivery (e.g., `delivered`).  

**Unresolved Cases**  
- **Independent Operations**: Some steps (e.g., `tune_unit` and `package_unit`) may be reordered if dependencies are satisfied, but no evidence confirms this.  
- **Publication Rejection**: Even with all prerequisites met, submission may fail due to unobserved rules (e.g., R18, R19).  

**Counterexamples**  
- **Failure due to missing prerequisites**:  
  - R11: `form_core` failed because `output:treat_core` was missing.  
  - R12: `shape_joint` failed because `output:activate_joint` was missing.  
- **Redundant steps**: Repeating a completed operation (e.g., R20) scrapps the workpiece.  

**Action Plan**  
1. Use `inspect` to verify available outputs and prerequisites.  
2. Execute tools in order of dependencies (e.g., `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit`).  
3. Submit using the correct tool once all required outputs are present.