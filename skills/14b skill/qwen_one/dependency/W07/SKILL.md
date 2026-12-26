

### Reusable Skill: Processing Dependencies and Product Acceptance

**Rule 1: Direct Output Production**  
- **Applicability**: When the target is a single output (e.g., `output:treat_core`, `output:form_core`).  
- **Action**: Directly execute the corresponding tool (e.g., `treat_core`, `form_core`) if no prerequisites are required. Submit via `finish_work_order` once the output is available.  
- **Observation**: Trajectories R01–R04 show that direct production of a single output requires only the specific tool and no prior steps (e.g., R01: `treat_core` → `finish_work_order`).  

**Rule 2: Sequential Prerequisite Chains**  
- **Applicability**: When the target depends on intermediate outputs (e.g., `output:assemble_unit`, `product-nova`).  
- **Action**:  
  1. **Identify prerequisites**:  
     - `form_core` requires `treat_core` (R02).  
     - `shape_joint` requires `activate_joint` (R04).  
     - `assemble_unit` requires `form_core` and `shape_joint` (R05).  
     - `package_unit` requires `assemble_unit`, `calibrate_bench`, and `tune_unit` (R08).  
  2. **Execute in order**: Ensure prerequisites are completed before proceeding (e.g., R05: `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit`).  
  3. **Submit via `deliver` for products**: Only after all required outputs (e.g., `package_unit`, `calibrate_bench`) are present (R08–R10).  

**Rule 3: Inspection for Prerequisite Validation**  
- **Applicability**: When starting_stock includes partial outputs (e.g., R11, R12).  
- **Action**: Use `inspect` to confirm available outputs and completed operations before proceeding. Failing to validate prerequisites (e.g., missing `treat_core` for `form_core` in R11) leads to irreversible failure.  

**Unresolved Cases**:  
- **Counterexamples**:  
  - R15: `calibrate_bench` failed despite prerequisites (`treat_core`, `form_core`, etc.)—suggests hidden dependencies or resource constraints.  
  - R19: `finish_work_order` rejected due to incomplete acceptance rules (missing `package_unit` or `calibrate_bench`).  
- **Ambiguity**: Acceptance rules for `product-nova` and `delivered` are not explicitly defined in the context, requiring further data to confirm dependencies.  

**Summary**:  
- **Independent Operations**: Direct outputs (Rule 1) can be produced standalone.  
- **Product Delivery**: Requires sequential completion of `form_core` → `activate_joint`/`shape_joint` → `assemble_unit` → `calibrate_bench`/`tune_unit` → `package_unit` (Rule 2).  
- **Critical Check**: Always validate prerequisites with `inspect` to avoid irreversible failure (Rule 3).