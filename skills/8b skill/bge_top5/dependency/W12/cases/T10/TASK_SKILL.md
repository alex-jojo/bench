<trajectory_skill id="R02">


### Provisional Skill: Formed Core Production Workflow  
**Supported Rules:**  
1. **Prerequisite Dependency:** The `form_core` tool requires the `treated_core` output as an input (already present in starting_stock).  
2. **Inspection Validation:** After executing `form_core`, an inspection confirms the availability of `output:form_core` and `output:treat_core` (no additional steps needed for `treat_core`).  
3. **Submission Rule:** For a local order targeting `output:form_core`, use `finish_work_order` upon successful production, as `deliver` is reserved for product/delivery orders requiring multiple outputs.  

**Applicability:**  
- Valid for work orders with a target of `output:form_core` and starting_stock containing `output:treat_core`.  
- Requires exactly one call to `form_core` and one call to `finish_work_order` (no intermediate steps needed).  

**Unresolved Cases:**  
- **Alternative Tool Order:** If `calibrate_bench` or other tools were required, the evidence does not confirm their necessity here.  
- **Resource Constraints:** The trajectory does not test scenarios with insufficient work units (e.g., `work_units` dropped below 1 during processing).  

**Cited Observations:**  
- `form_core` succeeded with `output:form_core` and `output:treat_core` available post-processing.  
- `finish_work_order` accepted the target without requiring additional outputs, confirming it is the correct submission tool for this scope.  

**Note:** This skill is specific to the observed case and does not generalize to orders requiring multiple outputs (e.g., packaging or assembly).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Product-Orion Assembly Sequence  
**Supported Rules:**  
- **Required Processing Order:**  
  1. `form_core` (to produce `output:form_core`)  
  2. `assemble_unit` (to produce `output:assemble_unit`)  
  3. `activate_joint` (to produce `output:activate_joint`)  
  4. `shape_joint` (to produce `output:shape_joint`)  
  5. `calibrate_bench` (to produce `output:calibrate_bench`)  
  6. `tune_unit` (to produce `output:tune_unit`)  
  7. `finish_work_order` (to submit the product-orion).  

**Applicability:**  
This sequence applies when the starting stock includes `output:treat_core` (already present) and no other prerequisites are missing. The observed trajectory confirms that `treat_core` does not require additional processing in this case.  

**Unresolved Cases:**  
- **Untested Possibility:** If `treat_core` were absent from starting stock, would it need to be processed (e.g., via `treat_core` tool)? The evidence does not address this.  
- **Alternative Explanation:** The `treat_core` might be a hidden prerequisite for `form_core` or another step, but the trajectory does not confirm this.  

**Observations:**  
- The trajectory successfully completes the work order in 7 steps, reusing `treat_core` from starting stock.  
- `treat_core` is not explicitly used in any processing step, indicating it is either a pre-existing input or not required for product-orion in this context.  
- The sequence avoids unnecessary steps (e.g., `package_unit`, `deliver`) by aligning with the `finish_work_order` submission tool.  

**Note:** This skill is provisional and applies only to the observed conditions. Generalization to other scenarios requires further validation.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules:**  
1. **Dependency Chain:** If the starting stock includes `treated_core`, `formed_core`, and `activated_joint`, the sequence `shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver` is required to meet the delivery target.  
2. **Acceptance Condition:** The `deliver` tool can be used only after all outputs in the product acceptance rule (implied by the terminal success) are available.  

**Observations Establish:**  
- The trajectory confirms that the listed steps complete successfully with the given starting stock, consuming 5 work units and 6 calls.  
- The `deliver` tool succeeds when the workpiece includes outputs from `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` (alongside the pre-existing core and joint outputs).  

**Untested Possibility:**  
- A different order of independent operations (e.g., `tune_unit` before `calibrate_bench`) might still work, but this trajectory does not test such alternatives.  

**Evidence Rules Out:**  
- Reusing pre-existing outputs (e.g., skipping `shape_joint` if `activated_joint` is present) would fail, as the trajectory explicitly includes `shape_joint` as a required step.  

**Alternative Explanations:**  
- The success could depend on unobserved constraints (e.g., timing or resource limits), but the trajectory provides no evidence to rule out this possibility.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules**:  
1. **Core Treatment First**: `treat_core` must precede `form_core` and `assemble_unit` to ensure the core is prepared for assembly.  
2. **Joint Preparation**: `shape_joint` and `tune_unit` must occur before `assemble_unit` to finalize joint functionality.  
3. **Calibration Dependency**: `calibrate_bench` must be completed before `tune_unit` to ensure tuning accuracy.  
4. **Assembly and Packaging**: `assemble_unit` requires `form_core`, `shape_joint`, and `tune_unit` as prerequisites. `package_unit` must follow all assembly steps.  
5. **Submission**: `deliver` requires all intermediate outputs (`assemble_unit`, `package_unit`, and `activate_joint` from starting stock) to meet delivery acceptance rules.  

**Observations**:  
- The trajectory successfully completed all steps in the order: `treat_core` → `shape_joint` → `calibrate_bench` → `tune_unit` → `form_core` → `assemble_unit` → `package_unit` → `deliver`.  
- The starting stock provided `activate_joint`, which was not explicitly used in the steps but was implicitly required for `assemble_unit` (as it is a prerequisite for assembly).  
- The sequence avoids redundant steps (e.g., `activate_joint` was not reprocessed).  

**Untested Possibilities**:  
- Alternative ordering of `calibrate_bench` and `tune_unit` might still work if calibration precedes tuning.  
- Skipping `calibrate_bench` could be viable if tuning compensates, but the evidence here rules out this possibility.  

**Unresolved Cases**:  
- The role of `activate_joint` in `assemble_unit` is inferred but not explicitly confirmed.  
- The necessity of `treat_core` before `form_core` is validated here but could vary in other contexts.  

This skill applies to workflows where the target deliverable requires sequential core treatment, joint shaping, calibration, and assembly, with packaging and delivery as final steps.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Packaging-Station Output Production  
**Supported Rules**:  
- The `package_unit` tool requires all outputs in its acceptance rule (not explicitly listed here) to be completed before execution.  
- The `finish_work_order` tool must be used for submission if the target is a local or product order.  
- The `package_unit` step failed due to a **missing_processing_prerequisite**, indicating incomplete dependencies.  

**Observations**:  
- The trajectory completed `activate_joint`, `shape_joint`, `calibrate_bench`, and `assemble_unit` (4 steps), but `package_unit` failed on step 5.  
- Starting stock included `form_core` and `treat_core`, but these were not explicitly required for `package_unit`.  
- The terminal cause explicitly rules out `package_unit` execution without additional prerequisites (e.g., `tune_unit` or unobserved steps).  

**Unresolved Cases**:  
- The exact acceptance rule for `package_unit` (e.g., required outputs) is unspecified.  
- The failure could stem from an untested dependency (e.g., `tune_unit` or calibration steps) or an incomplete sequence.  

**Alternative Explanations**:  
- The `package_unit` tool might require outputs not listed in the starting stock or intermediate steps.  
- The `assemble_unit` output may not satisfy the acceptance rule for `package_unit`, necessitating further processing.  

**Applicability**:  
This skill applies to work orders targeting `output:package_unit` but requires verification of all prerequisites before attempting the tool. The failure in this case highlights the necessity of inspecting `available_outputs` via the `inspect` tool to confirm completeness.
</trajectory_skill>