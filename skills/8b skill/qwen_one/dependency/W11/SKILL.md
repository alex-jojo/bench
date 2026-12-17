

### Reusable Skill: **Core-Driven Assembly Workflow**

#### **Supported Rules**  
1. **Dependency Chain**:  
   - **Form Core** requires **treated core** (if not already present).  
   - **Shape Joint** requires **activated joint** (if not already present).  
   - **Assemble Unit** requires **formed core** and **shaped joint**.  
   - **Package Unit** requires **assembled unit** and **calibrated fixture**.  
   - **Deliver** requires all intermediate outputs (core, joints, assembly, calibration, tuning, packaging).  

2. **Inspection First**:  
   - Begin with `inspect` to identify pre-existing outputs in `starting_stock` or prior steps.  
   - Avoid redundant processing (e.g., reprocessing `treat_core` if already present).  

3. **Submission Strategy**:  
   - Use `finish_work_order` for local outputs (e.g., `output:form_core`).  
   - Use `deliver` for final products (e.g., `delivered`) after completing all required steps.  

4. **Order of Operations**:  
   - **Core Path**: `treat_core` → `form_core` → `assemble_unit` → `package_unit`.  
   - **Joint Path**: `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit`.  
   - **Assembly Path**: `assemble_unit` requires `formed_core` and `shaped_joint`.  

#### **Applicability**  
- **Valid for**: Work orders requiring `output:form_core`, `output:assemble_unit`, or `delivered` (e.g., R01–R10).  
- **Invalid for**: Cases with missing prerequisites (e.g., R11–R19 fail due to unmet dependencies).  

#### **Unresolved Cases**  
- **Alternative Paths**: Some workflows (e.g., R07) bypass `treat_core` by using pre-existing `activated_joint`, but this risks missing dependencies.  
- **Optimization**: Overlapping steps (e.g., `calibrate_bench` and `tune_unit`) may be reordered if independent, but the skill assumes sequential execution.  

#### **Example Workflow**  
1. `inspect` → Confirm `treated_core` exists (R01).  
2. `treat_core` → If missing, process to create it.  
3. `form_core` → Requires `treated_core`.  
4. `assemble_unit` → Requires `formed_core` and `shaped_joint` (processed via `activate_joint` → `shape_joint`).  
5. `package_unit` → Final step before `deliver`.  

This skill prioritizes dependency resolution and minimizes redundant calls by leveraging pre-existing outputs.