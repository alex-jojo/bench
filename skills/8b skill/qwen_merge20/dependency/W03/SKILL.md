

# Skill: Work Order Execution for Targeted Outputs  

## Application Procedure  
1. **Identify Target**: Determine the work order target (e.g., `output:treat_core`, `product-luma`, `deliver`).  
2. **Check Starting Stock**: Use `inspect` to confirm available outputs from `starting_stock` and prior steps.  
3. **Execute Direct Steps**: If the target requires a direct tool (e.g., `treat_core`, `calibrate_bench`, `activate_joint`), apply the tool immediately.  
4. **Follow Sequential Dependencies**: For complex targets (e.g., `product-luma`, `deliver`), execute steps in order:  
   - Core preparation: `treat_core` → `form_core` (if not in starting stock).  
   - Joint preparation: `activate_joint` → `shape_joint` (if not in starting stock).  
   - Assembly: `assemble_unit` (requires `form_core`, `shape_joint`, and `activate_joint`).  
   - Tuning: `tune_unit` (requires `assemble_unit`).  
   - Packaging: `package_unit` (requires `tune_unit`).  
5. **Submit**: Use `finish_work_order` for local/product targets or `deliver` for delivery, ensuring all acceptance rule outputs are completed.  

## Conditional Rules  
- **Direct Processing**:  
  - If target is `output:treat_core` and `form_core` is in starting stock, execute `treat_core` directly (R01).  
  - If target is `output:form_core` and `treat_core` is in starting stock, execute `form_core` directly (R02).  
  - If target is `output:activate_joint` or `output:calibrate_bench`, execute the tool directly without prerequisites (R03, R06).  
- **Sequential Dependencies**:  
  - `assemble_unit` requires `form_core` (R13).  
  - `shape_joint` requires `activate_joint` (R12).  
  - `package_unit` requires `tune_unit` (R17).  
  - `deliver` requires `package_unit` (R20).  
- **Inspection**: Always inspect after critical steps (e.g., `form_core`, `assemble_unit`) to confirm outputs are available before proceeding.  
- **Submission**:  
  - Use `finish_work_order` for local/product targets (e.g., `product-luma`, `product-solis`).  
  - Use `deliver` for delivery targets, ensuring all outputs in the acceptance rule are completed (R08).  

## Unresolved Cases  
- **Optional Steps**:  
  - `calibrate_bench` may be optional for some targets (e.g., `tune_unit` if `calibrate_bench` is in starting stock; R07).  
  - `package_unit` may be optional for delivery if the target accepts `assemble_unit` alone (R20).  
- **Alternative Sequencing**:  
  - `treat_core` and `form_core` may be reordered if core properties are independent (R05).  
  - `tune_unit` or `package_unit` may be inserted into workflows if required by unobserved rules (R10).  
- **Missing Prerequisites**:  
  - `assemble_unit` may fail without `shape_joint` (R14).  
  - `package_unit` may fail without `tune_unit` (R17).  
- **Submission Tool Mismatch**:  
  - `deliver` may be invalid for product targets if `finish_work_order` is required (R20).  

## Preserved Alternatives  
- **Redundant Steps**:  
  - `calibrate_bench` is not required for `treat_core` or `form_core` (R02).  
  - `activate_joint` may be optional for `shape_joint` if pre-formed joints are in starting stock (R04).  
- **Unobserved Dependencies**:  
  - `assemble_unit` may require `tune_unit` or `package_unit` (R14).  
  - `package_unit` may require `assemble_unit` or `calibrate_bench` (R16).  

## Notes  
- **Single-Use Processing**: Repeating completed operations (e.g., `treat_core`) scraps the workpiece (R05).  
- **Efficiency**: Optimize steps by reusing starting stock (e.g., `form_core`, `treat_core`, `calibrate_bench`) to minimize calls (R08).  
- **Terminal Validation**: Always verify outputs via `inspect` before submission to avoid `missing_processing_prerequisite` errors (R13).  

This skill synthesizes direct and sequential workflows, prioritizes prerequisites, and preserves unresolved cases where dependencies or tool usage may vary.