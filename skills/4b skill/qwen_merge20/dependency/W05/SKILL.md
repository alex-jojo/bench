

```markdown
# Skill: Product Assembly and Delivery Workflow

## Application Procedure
1. **Inspect Initial Stock**: Check available outputs from the starting stock.  
   - If no prior processing has occurred, proceed directly to `treat_core`.  
   - If `treat_core` is already present, proceed to `form_core`.  

2. **Core Processing**:  
   - Execute `form_core` if `treat_core` is available (as per R02).  
   - If `form_core` is required for subsequent steps (e.g., `assemble_unit`, `calibrate_bench`), ensure it is completed.  

3. **Joint Processing**:  
   - If `activate_joint` is present in the starting stock, execute `shape_joint` (R03/R04).  
   - If `shape_joint` is required for `assemble_unit`, ensure it is completed.  

4. **Assembly and Calibration**:  
   - Execute `assemble_unit` only after `form_core` and `shape_joint` are available (R05/R13).  
   - Execute `calibrate_bench` only after `form_core` is completed (R15).  

5. **Tuning and Packaging**:  
   - Execute `tune_unit` only after `assemble_unit` and `package_unit` are completed (R07/R16).  
   - Execute `package_unit` only if required by the product’s acceptance rules (R20).  

6. **Final Submission**:  
   - Use `finish_work_order` or `deliver` only when all required outputs are present in `available_outputs`.  
   - If the product is a *product-vela*, ensure `package_unit` is included in the final outputs (R19).  

## Conditional Rules
- **Direct Processing**:  
  - If no prior processing is required, `treat_core` suffices for submission (R01).  
  - If `treat_core` is present, `form_core` can be executed directly (R02).  

- **Dependency Chains**:  
  - `assemble_unit` requires `form_core` and `shape_joint` (R05/R13).  
  - `calibrate_bench` requires `form_core` (R15).  
  - `tune_unit` requires `assemble_unit` and `package_unit` (R07/R16).  

- **Optional Steps**:  
  - `calibrate_bench` is optional unless required by the product’s acceptance rules (R06/R15).  
  - `package_unit` is required for delivery acceptance (R20).  

- **Failure Handling**:  
  - If `form_core` fails due to missing `treat_core`, retry `treat_core` before proceeding (R11).  
  - If `assemble_unit` fails due to missing `shape_joint`, ensure `shape_joint` is completed (R14).  

## Unresolved Cases
- **Conflicting Dependencies**:  
  - The necessity of `calibrate_bench` for `tune_unit` is unconfirmed (R07/R16).  
  - Whether `shape_joint` can be bypassed for `assemble_unit` is unclear (R03/R14).  

- **Unobserved Prerequisites**:  
  - The failure of `tune_unit` (R16/R17) may stem from an unlisted dependency (e.g., `treat_core` must be further processed).  
  - The rejection of `deliver` (R19/R20) could be due to an unmet resource constraint (e.g., work units) or missing intermediate outputs.  

- **Alternative Paths**:  
  - The sequence `treat_core → form_core → shape_joint → assemble_unit` may be reordered legally (R10).  
  - The success of `deliver` (R08/R09) does not confirm whether alternative tool orders (e.g., `calibrate_bench` before `tune_unit`) are valid.  

## Key Notes
- **Single-Use Processing**: Repeating or skipping steps invalidates the workpiece (R01/R11).  
- **Inspection**: Use `inspect` to verify available outputs and completed operations (R01/R03).  
- **Submission**: Use `finish_work_order` for local/product targets; use `deliver` for delivery orders (R01/R20).  
```