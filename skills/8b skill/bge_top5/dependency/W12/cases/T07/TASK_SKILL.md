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

<trajectory_skill id="R06">


### Provisional Skill: Calibrated Fixture Production Sequence  
**Supported Rules:**  
- To produce the **calibrated fixture output** (`output:calibrate_bench`), the following steps must be executed in sequence:  
  1. **Activate the joint** (`activate_joint`) to generate `output:activate_joint`.  
  2. **Shape the joint** (`shape_joint`) to generate `output:shape_joint`.  
  3. **Calibrate the bench** (`calibrate_bench`) to generate `output:calibrate_bench`.  
- **Submission** requires using `finish_work_order` once all required outputs are available.  

**Observations Establish:**  
- The trajectory confirms that `activate_joint` and `shape_joint` were completed before `calibrate_bench`, implying a dependency chain.  
- The target (`output:calibrate_bench`) was achieved in 3 steps, with no irreversible failures.  
- The submission tool `finish_work_order` was correctly applied to finalize the work order.  

**Untested Possibilities vs. Ruled Out Cases:**  
- **Untested:** Alternative sequences (e.g., skipping `activate_joint`) might still work in other contexts, but this case does not validate or invalidate them.  
- **Ruled Out:** Reordering steps (e.g., calibrating before shaping) would violate the observed dependency, as the calibration step in this case required prior joint activation and shaping.  

**Alternative Explanations:**  
- The dependency on `activate_joint` and `shape_joint` could be a coincidental artifact of this specific instance, not a universal rule.  
- The `calibrate_bench` tool might implicitly require those outputs as inputs, even if not explicitly stated in its description.  

**Applicability:**  
This skill applies to work orders targeting `output:calibrate_bench` where the observed dependency chain holds. It does not generalize to other outputs or workflows.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Sequential Processing for Product Acceptance  
**Supported Rules:**  
- **Core Formation and Treatment:** `form_core` and `treat_core` must precede `assemble_unit` to produce a valid core assembly.  
- **Joint and Fixture Prerequisites:** `shape_joint` and `calibrate_bench` (already in starting stock) are foundational for subsequent steps.  
- **Final Submission:** `finish_work_order` requires all outputs from `tune_unit`, `form_core`, `treat_core`, and `assemble_unit` to meet the "product-orion" acceptance rule.  

**Applicability:**  
This sequence is valid for product acceptance when starting stock includes `shape_joint`, `activate_joint`, and `calibrate_bench`. The steps ensure all required outputs are generated before submission.  

**Unresolved Cases:**  
- **Alternative Orderings:** Could `tune_unit` or `treat_core` be reordered without compromising success? The evidence does not test this.  
- **Missing Prerequisites:** If `form_core` or `treat_core` were omitted, the acceptance rule would fail (untested).  
- **Resource Constraints:** The trajectory assumes sufficient work units (24 → 20 spent); failures due to resource exhaustion are not observed here.  

**Observations:**  
- The trajectory confirms that completing `tune_unit`, `treat_core`, `form_core`, and `assemble_unit` in sequence, followed by `finish_work_order`, achieves success.  
- No irreversible failures occurred, and the submission tool was correctly applied.  

**Caveats:**  
This skill is provisional and applies only to the observed conditions. Other configurations (e.g., missing starting stock, different acceptance rules) may require adjustments.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Calibrate Bench Prerequisites  
**Supported Rules:**  
- `calibrate_bench` requires the **treated core** (already in starting stock) and **formed core** (produced by `form_core`) as prerequisites.  
- Independent operations like `form_core`, `assemble_unit`, and `activate_joint` must complete before `calibrate_bench` can proceed.  

**Applicability:**  
- Valid if the workpiece has **treated_core** and **formed_core** outputs.  
- Invalid if `calibrate_bench` is attempted without these inputs, leading to a **missing_processing_prerequisite** error.  

**Unresolved Cases:**  
- The trajectory failed despite `form_core` and `treated_core` being present. This suggests an **untested possibility** that `calibrate_bench` may require additional inputs (e.g., `assemble_unit` or `activate_joint` outputs) not explicitly stated in the tool description.  
- The evidence rules out a missing `treated_core` or `formed_core`, as both were confirmed in `available_outputs` before the failed calibration step.  

**Preserved Alternatives:**  
- The failure might stem from an unobserved dependency (e.g., a hidden prerequisite or order-sensitive rule).  
- The calibration tool’s description may omit required inputs, necessitating further validation.  

**Observation Summary:**  
The calibration failed due to a prerequisite error, but the observed outputs (`form_core`, `treat_core`, `assemble_unit`, `activate_joint`) were all present. This indicates the rule is **not sufficient** to guarantee success, and additional steps or inputs may be required.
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