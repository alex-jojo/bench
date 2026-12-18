<trajectory_skill id="R01">


### Provisional Skill: Direct Treated Core Production  
**Supported Rule**: For a work order targeting `output:treat_core` with no prior processing, directly applying the `treat_core` tool suffices to meet the deliverable, followed by inspection and submission.  
**Applicability**: Valid when starting_stock indicates no prior operations and the target requires only `output:treat_core`.  
**Observed Validity**: Confirmed in this instance: `treat_core` was executed without prerequisites, produced the required output, and enabled successful submission via `finish_work_order`.  
**Unresolved Cases**:  
- **Alternative Path**: If starting_stock included intermediate steps (e.g., `form_core` or `calibrate_bench`), this sequence might not apply.  
- **Untested Possibility**: Could `treat_core` depend on undetected inputs (e.g., a calibrated bench)? The evidence does not rule this out, as the trajectory omitted such steps.  
**Caveat**: This example does not establish a universal rule; other workflows may require additional processing.
</trajectory_skill>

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

<trajectory_skill id="R12">


### Provisional Skill: Shaped Joint Production via Treated Core  

**Supported Rules:**  
- **Direct Use of Treated Core:** The `shape_joint` tool requires the `treated_core` output as a prerequisite (inferred from starting_stock and failure in trajectory R12).  
- **Excluded Steps:** Processing `form_core` or `assemble_unit` is unnecessary for `shape_joint` if `treated_core` is already available.  
- **Dependency Order:** `treated_core` must be present before invoking `shape_joint`.  

**Observations:**  
- Trajectory R12 failed when attempting `shape_joint` after `form_core` and `assemble_unit`, indicating these steps were irrelevant or conflicting.  
- The starting_stock explicitly stated `treated_core` was pre-existing, suggesting it is a direct input for `shape_joint`.  

**Unresolved Cases:**  
- **Alternative Path:** Could `shape_joint` require additional steps (e.g., calibration or tuning) not observed in this instance?  
- **Tool Dependencies:** Are there unlisted inputs for `shape_joint` (e.g., `calibrate_bench` or `tune_unit`) that might be required in other contexts?  

**Caveats:**  
- This skill applies only when `treated_core` is pre-existing. If `treated_core` is absent, `form_core` or `treat_core` may be necessary (but not tested here).  
- The failure in R12 does not confirm `shape_joint` cannot use `form_core` or `assemble_unit` in other scenarios.  

**Recommendation:**  
Prioritize `treated_core` availability before invoking `shape_joint`. Avoid unnecessary steps like `form_core` or `assemble_unit` unless their outputs are explicitly required by downstream tools.
</trajectory_skill>