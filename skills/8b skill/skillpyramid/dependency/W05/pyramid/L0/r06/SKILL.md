---
name: dependency-w05-r06
description: |
  Provisional Skill: Product-Vela Acceptance Rule
---

### Provisional Skill: Product-Vela Acceptance Rule  
**Supported Rules**:  
- **Required Outputs**: `form_core` and `treat_core` must be available.  
- **Submission Tool**: Use `finish_work_order` when these outputs are present.  
- **Applicability**: Valid for product-vela targets where starting_stock includes `treat_core` (as in this instance).  

**Observed Validations**:  
- `form_core` was explicitly created (Step 1) and confirmed in `available_outputs` (Step 2).  
- `treat_core` was already in starting_stock, satisfying its prerequisite.  
- Submission via `finish_work_order` succeeded without requiring additional steps like `calibrate_bench` or `assemble_unit`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `calibrate_bench` or other tools (e.g., `shape_joint`, `tune_unit`) be required in alternative scenarios?  
- **Evidence Rules Out**: This instance confirms that `form_core` and `treat_core` alone suffice for product-vela acceptance, making extra steps unnecessary here.  

**Alternative Explanations**:  
- If starting_stock lacks `treat_core`, additional processing (e.g., `treat_core`) might be needed.  
- Other workflows could involve different tool orders (e.g., `calibrate_bench` before `form_core`), but this instance does not validate such dependencies.  

**Key Constraint**: This skill applies only to product-vela targets with pre-existing `treat_core` in starting_stock.
