---
name: dependency-w05-r20
description: |
  Provisional Skill: Ensure All Required Outputs Are Completed Before Delivery
---

### Provisional Skill: Ensure All Required Outputs Are Completed Before Delivery

#### **Supported Rules**  
1. **Product Delivery Acceptance Rule**: A product order requires **all outputs in its acceptance rule** to be completed. This includes intermediate steps like packaging (e.g., `package_unit`) and calibration (`calibrate_bench`).  
   - **Applicability**: Observed in trajectories where `deliver` failed despite completing steps like `treat_core`, `form_core`, and `tune_unit`. The absence of `package_unit` (a tool not used in the trajectory) likely caused the rejection.  
   - **Evidence**: The terminal cause was `publication_rejected`, indicating missing outputs. The `available_outputs` after step 5 included `tune_unit` but not `package_unit`, which may be a required output for delivery.  

2. **Single-Use Processing Constraint**: Repeating a completed operation (e.g., `calibrate_bench`) or using a tool with missing prerequisites (e.g., `package_unit`) permanently scraps the workpiece.  
   - **Applicability**: The trajectory did not attempt `package_unit`, so its absence is not due to a failed attempt but an unexecuted step.  

#### **Untested Possibilities**  
- **Alternative Output Dependencies**: The delivery acceptance rule might require additional steps not explicitly listed (e.g., `tune_unit` or `assemble_unit`), but the trajectory completed these steps.  
- **Tool-Specific Constraints**: The `deliver` tool might require a specific order of operations (e.g., calibration before packaging), but the trajectory’s order of steps (calibration before packaging) aligns with the observed sequence.  

#### **Ruled-Out Cases**  
- **Incomplete Processing**: The trajectory completed `treat_core`, `form_core`, `assemble_unit`, `calibrate_bench`, and `tune_unit`, which are likely prerequisites for delivery. The rejection was not due to missing these steps.  
- **Work Unit Exhaustion**: The work units decreased from 24 to 19, leaving 5 units, so resource depletion is not the cause.  

#### **Preserved Alternative Explanations**  
- The `package_unit` step might be required for delivery, but its absence was not tested in this trajectory.  
- The `deliver` tool’s acceptance rule could depend on a combination of outputs (e.g., `package_unit` and `calibrate_bench`), but the trajectory only included `calibrate_bench`.  

**Conclusion**: The trajectory failed due to an untested possibility (missing `package_unit`) rather than a ruled-out case (e.g., incomplete core processing). The provisional skill emphasizes verifying all required outputs, including packaging, before submission.

## Workflow
1. [reuse skill: treat-core-formation | when: treat_core required | provides: treated core output]  
2. Execute `form_core` tool to generate `output:form_core`.  
3. Execute `assemble_unit` tool to generate `output:assemble_unit`.  
4. Execute `calibrate_bench` tool to generate `output:calibrate_bench`.  
5. Execute `tune_unit` tool to generate `output:tune_unit`.  
6. Perform `inspect` to confirm output availability and validate processing.  
7. Use `deliver` to submit the product for delivery acceptance.
