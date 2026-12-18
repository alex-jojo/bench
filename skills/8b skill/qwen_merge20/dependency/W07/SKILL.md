

```markdown
# Skill: W07 Task Execution Protocol

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to confirm available_outputs and starting_stock.
2. **Validate Dependencies**: Check for prerequisite outputs (e.g., `shape_joint` for `assemble_unit`, `calibrate_bench` for `package_unit`).
3. **Execute Required Tools**: Follow the sequence based on target deliverable (local vs product order).
4. **Submit Final Output**: Use `finish_work_order` for local orders or `deliver` for product delivery after completing all required outputs.

## Conditional Rules
### Core Preparation
- **If** `output:treat_core` is in starting_stock:  
  - Directly invoke `form_core` to produce `output:form_core` (R02).  
- **If** `output:form_core` and `output:treat_core` are present:  
  - Skip core treatment steps (R07).  

### Joint Processing
- **If** `output:activate_joint` is in starting_stock:  
  - Directly invoke `shape_joint` to produce `output:shape_joint` (R04).  
- **If** `output:shape_joint` is required for `assemble_unit`:  
  - Execute `shape_joint` before `assemble_unit` (R14).  

### Assembly and Calibration
- **If** `output:shape_joint` and `output:form_core` are available:  
  - Execute `assemble_unit` to produce `output:assemble_unit` (R05).  
- **If** `output:assemble_unit` is required for `tune_unit`:  
  - Execute `tune_unit` after `assemble_unit` (R16).  
- **If** `output:assemble_unit` is required for `calibrate_bench`:  
  - Execute `calibrate_bench` after `assemble_unit` (R06).  

### Packaging and Delivery
- **If** `output:calibrate_bench` and `output:tune_unit` are available:  
  - Execute `package_unit` to produce `output:package_unit` (R18).  
- **If** `output:package_unit` and `output:calibrate_bench` are required for delivery:  
  - Use `deliver` to submit the product (R20).  

### Local Orders
- **If** the target is a local order requiring a single output (e.g., `output:form_core`):  
  - Directly invoke the tool (R01, R02, R03).  
  - Use `finish_work_order` for submission.  

## Unresolved Cases
1. **Dependency Conflicts**:  
   - `form_core` may require `calibrate_bench` (R11) or `shape_joint` (R11), but evidence is insufficient to confirm.  
   - `assemble_unit` may require `treat_core` or `form_core` in addition to `shape_joint` (R13).  

2. **Order Flexibility**:  
   - Could `calibrate_bench` or `tune_unit` be reordered without affecting success? (R08, R10).  
   - Is `package_unit` strictly required for delivery, or is it optional? (R17, R20).  

3. **Resource Constraints**:  
   - Direct tool invocation assumes sufficient work units (e.g., 24 in this case). (R01).  
   - Missing prerequisites (e.g., unformed core) cause failures (R13).  

4. **Unobserved Dependencies**:  
   - `shape_joint` may require `activate_joint` or `calibrate_bench` (R12).  
   - `calibrate_bench` may depend on unexecuted steps (e.g., `assemble_unit`) (R15).  

## Notes
- **Precedence**: Always verify prerequisites via `inspect` before invoking tools.  
- **Submission**: Use `deliver` for product orders requiring all outputs in the acceptance rule (R10).  
- **Exceptions**: Rare cases (e.g., `form_core` without calibration) are explicitly ruled out by observed failures (R11).  
``` 

This skill synthesizes the 20 source rules into a structured, executable protocol. It prioritizes confirmed dependencies (e.g., `shape_joint` → `assemble_unit`) while documenting unresolved conflicts (e.g., `form_core` prerequisites). The protocol balances direct tool invocation with sequential workflows, ensuring compliance with the instance's rules while acknowledging uncertainties.