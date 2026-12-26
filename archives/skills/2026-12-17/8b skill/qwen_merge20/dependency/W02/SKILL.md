

```markdown
# Product Assembly and Delivery Skill for Work Order W02

## Application Procedure
1. **Initial Inspection**: Begin with `inspect` to confirm starting_stock and available_outputs.  
2. **Direct Production Check**: If the target output is in starting_stock, apply the corresponding tool directly (e.g., `treat_core` for `output:treat_core`).  
3. **Sequential Processing**: For complex targets (e.g., product-nova, product-luma), execute steps in the required order:  
   - Core preparation: `form_core` (requires `treat_core` from starting_stock)  
   - Joint activation: `activate_joint` (requires `output:shape_joint` from prior steps)  
   - Calibration: `calibrate_bench` (no prerequisites beyond starting_stock)  
   - Assembly: `assemble_unit` (requires `form_core`, `calibrate_bench`, and `activate_joint`)  
   - Tuning: `tune_unit` (requires `assemble_unit`)  
   - Packaging: `package_unit` (requires `assemble_unit` and `tune_unit`)  
4. **Submission**: Use `finish_work_order` for local/product targets or `deliver` for delivery orders, ensuring all acceptance rule outputs are completed.

## Conditional Rules
- **Direct Production Rule**:  
  - If `output:treat_core` is in starting_stock, apply `form_core` directly.  
  - If `output:activate_joint` is in starting_stock, apply `shape_joint` directly.  
  - If `output:calibrate_bench` is in starting_stock, apply it directly.  

- **Core Formation Dependency**:  
  - `form_core` requires `treat_core` from starting_stock.  
  - `form_core` cannot be executed without `treat_core` or `assemble_unit` (per R11).  

- **Joint Activation Dependency**:  
  - `shape_joint` requires `activate_joint` (per R12).  
  - `activate_joint` must precede `shape_joint` (per R04).  

- **Assembly Dependency**:  
  - `assemble_unit` requires `form_core` and `calibrate_bench` (per R13).  
  - `assemble_unit` cannot be executed without `calibrate_bench` (per R15).  

- **Tuning Dependency**:  
  - `tune_unit` requires `assemble_unit` (per R16).  

- **Packaging Dependency**:  
  - `package_unit` requires `assemble_unit` and `tune_unit` (per R17).  

- **Submission Rules**:  
  - Use `finish_work_order` for product/local targets (e.g., product-nova) requiring all outputs in their acceptance rule.  
  - Use `deliver` for delivery orders requiring all outputs in their acceptance rule (e.g., product-luma).  

## Unresolved Cases
- **Alternative Orders**:  
  - `calibrate_bench` or `tune_unit` may be reordered independently (per R05).  
  - `assemble_unit` might require additional outputs (e.g., `package_unit`) not tested in this instance (per R19).  

- **Missing Prerequisites**:  
  - `assemble_unit` failure could stem from unobserved dependencies (e.g., `tune_unit`) (per R14).  
  - `package_unit` omission invalidates delivery orders (per R20).  

- **Resource Constraints**:  
  - Work unit exhaustion or call limits may affect step execution (per R03).  

## Exceptions and Precedence
- **Redundant Inspections**:  
  - `inspect` steps are optional but harmless; avoid unnecessary calls (per R01).  

- **Failed Submissions**:  
  - A failed submission (e.g., `publication_rejected`) indicates missing outputs, not irreversible errors (per R19).  

- **Tool Specificity**:  
  - `calibrate_bench` is the only tool producing `output:calibrate_bench` (per R06).  
  - `treat_core` is a fixed input for product-nova (per R05).  

## Output Requirements
- **Product Orders**:  
  - Must include all outputs in their acceptance rule (e.g., `assemble_unit`, `tune_unit`, `package_unit` for product-luma).  
- **Delivery Orders**:  
  - Must include all outputs in their acceptance rule (e.g., `package_unit` for delivery).  

## Notes
- This skill applies to W02’s fixed rules. Generalize only when evidence confirms dependencies (e.g., `form_core` → `assemble_unit`).  
- Single trajectories cannot establish universal rules; prioritize tested sequences (e.g., R05’s `form_core → activate_joint → shape_joint`).  
- Avoid repeating steps or skipping prerequisites to prevent irreversible failures (per R02).  
```