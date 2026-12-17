

# Skill: W04 Work Order Execution for Product Delivery and Local Targets

## Application Procedure
1. **Identify Target**: Determine if the work order requires a **local output** (e.g., `output:treat_core`, `output:calibrate_bench`) or a **product delivery** (e.g., "delivered", "product-luma", "product-solis").  
2. **Check Starting Stock**: Verify pre-existing outputs (`treat_core`, `form_core`, `calibrate_bench`, `tune_unit`) from `starting_stock`.  
3. **Execute Direct Processing**:  
   - For **local targets** (e.g., `treat_core`, `calibrate_bench`): Use `treat_core` or `calibrate_bench` directly if no prerequisites are missing (e.g., `treat_core` requires no prior steps in this instance).  
   - For **product delivery** (e.g., "delivered"): Execute the sequence `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`.  
4. **Validate Prerequisites**:  
   - `form_core` requires `treat_core` (observed in R02, R05, R19).  
   - `assemble_unit` requires `form_core`, `treat_core`, and `calibrate_bench` (R14, R19).  
   - `package_unit` requires `assemble_unit` and `tune_unit` (R16, R20).  
   - `tune_unit` requires `assemble_unit` and `treat_core` (R15).  
   - `shape_joint` requires `activate_joint` (R12, R13).  
   - `activate_joint` requires `shape_joint` (R12).  
5. **Submit**: Use `finish_work_order` for local targets or `deliver` for product delivery once all required outputs are available.  

---

## Conditional Rules
- **Rule 1**: If the target is `output:treat_core` or `output:calibrate_bench`, execute the tool directly (no prerequisites required in this instance).  
- **Rule 2**: For product delivery ("delivered"), follow the sequence:  
  - `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`.  
- **Rule 3**: For product-luma, complete `treat_core` → `form_core` → `shape_joint` → `activate_joint` → `tune_unit` → `assemble_unit` → `package_unit` → `finish_work_order`.  
- **Rule 4**: For product-solis, complete `treat_core` → `form_core` → `shape_joint` → `activate_joint` → `tune_unit` → `assemble_unit` → `package_unit` → `finish_work_order`.  
- **Rule 5**: If `assemble_unit` fails, verify completion of `form_core`, `treat_core`, and `calibrate_bench` (R14).  
- **Rule 6**: If `package_unit` fails, ensure `assemble_unit` and `tune_unit` are completed (R16, R20).  

---

## Unresolved Cases
- **Ambiguity in Prerequisites**:  
  - `form_core` may require unobserved inputs (R11).  
  - `assemble_unit` may require additional outputs (e.g., `shape_joint`) not explicitly listed (R14).  
  - `package_unit` may depend on `tune_unit` or other tools (R17, R20).  
- **Dependency Order**:  
  - `shape_joint` and `activate_joint` may have untested dependencies (R12, R13).  
  - `tune_unit` may require `assemble_unit` or other steps (R15).  
- **Resource Constraints**:  
  - Work unit limits may affect step execution (R01, R06).  
- **Alternative Workflows**:  
  - `calibrate_bench` or `package_unit` may be optional in other configurations (R04, R08).  

---

## Preserved Alternatives
- **Local Orders**: Use `finish_work_order` for standalone outputs like `treat_core` or `calibrate_bench`.  
- **Product Orders**: Prioritize `package_unit` before `deliver` (R20).  
- **Tool Redundancy**: Avoid reprocessing completed outputs (e.g., `calibrate_bench` from starting stock).  

---

## Observations
- **Direct Processing Validity**: `treat_core`, `calibrate_bench`, and `activate_joint` succeeded without prerequisites in this instance (R01, R06, R03).  
- **Sequential Dependencies**: The trajectory confirms critical dependencies (e.g., `form_core` → `assemble_unit`, `tune_unit` → `package_unit`).  
- **Submission Validity**: `finish_work_order` and `deliver` were valid when all required outputs were met.  

This skill applies to the observed conditions in W04. Unresolved cases remain conditional on instance-specific rules.