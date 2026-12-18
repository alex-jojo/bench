<trajectory_skill id="R07">


### Provisional Skill: Tuning-Station Output Production  
**Supported Rules:**  
1. **Dependency Chain:** To produce `output:tune_unit`, the following steps must be executed in sequence:  
   - `shape_joint` (requires `output:activate_joint` from starting stock).  
   - `assemble_unit` (requires `output:form_core` and `output:shape_joint` from prior steps).  
   - `calibrate_bench` (requires `output:form_core` from starting stock).  
   - `tune_unit` (requires `output:assemble_unit`, `output:calibrate_bench`, and `output:treat_core` from starting stock).  
2. **Submission Rule:** Use `finish_work_order` after all required outputs are available.  

**Observations:**  
- The trajectory confirms that the sequence of operations (shape_joint → assemble_unit → calibrate_bench → tune_unit) successfully generates the required `output:tune_unit` when starting stock includes `output:activate_joint`, `output:form_core`, and `output:treat_core`.  
- The `inspect` tool validates intermediate outputs (e.g., `output:shape_joint`, `output:assemble_unit`) as prerequisites for subsequent steps.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `calibrate_bench` or `assemble_unit` be omitted if their outputs are already present? The evidence here rules this out, as the starting stock did not include `output:calibrate_bench` or `output:assemble_unit`.  
- **Alternative Explanation:** The `tune_unit` step might depend on additional hidden constraints (e.g., resource availability or tool order), but the trajectory does not provide evidence to confirm or refute this.  

**Applicability:** This skill applies to work orders targeting `output:tune_unit` with the same starting stock configuration. It cannot be generalized to cases where starting stock differs or where dependencies are altered.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Product Delivery Workflow  
**Supported Rules:**  
1. **Dependency Chain for Delivery:**  
   - To deliver a qualified product, the following outputs must be generated in sequence:  
     `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit`.  
   - These steps are required even if starting_stock includes `treat_core`, `form_core`, and `activate_joint`, as the trajectory demonstrates.  
   - The `deliver` tool requires all outputs from the acceptance rule (implied by terminal success), which includes the outputs of the above steps.  

2. **Work Unit and Call Constraints:**  
   - Each processing step consumes 1 work unit and 1 call. The trajectory used 5 work units and 6 calls (including delivery), aligning with the observed `work_units` decrement and `remaining_calls` tracking.  
   - Inspection (`inspect`) is implicitly used to validate available_outputs before submission.  

**Unresolved Cases:**  
- **Alternative Orderings:** The evidence does not rule out other valid sequences (e.g., `calibrate_bench` before `assemble_unit`), but the observed trajectory prioritizes shaping the joint early.  
- **Missing Prerequisites:** If any step in the chain is omitted (e.g., skipping `tune_unit`), the deliver step would fail, as the terminal outcome depends on all outputs being present.  

**Caveats:**  
- This skill applies to cases where starting_stock includes `treat_core`, `form_core`, and `activate_joint`.  
- The `deliver` tool’s acceptance rule is assumed to require all outputs from the processing steps, but this is not explicitly defined in the context.  

**Observations:**  
- The trajectory’s success confirms the validity of the sequence but does not generalize to all configurations (e.g., if starting_stock lacked `form_core`).  
- No irreversible failures occurred, so the steps are reversible in theory but not in practice due to single-use processing.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules:**  
1. **Core Formation and Joint Preparation:** `form_core` and `shape_joint` must precede `assemble_unit` to produce the required outputs (`form_core`, `shape_joint`).  
2. **Assembly and Calibration:** `assemble_unit` and `calibrate_bench` are prerequisites for `tune_unit`, ensuring all components are integrated and calibrated.  
3. **Packaging Finalization:** `package_unit` requires all prior steps to complete, as it depends on the availability of `assemble_unit`, `tune_unit`, and other intermediate outputs.  
4. **Delivery Condition:** The `deliver` tool is applicable only when all outputs (`activate_joint`, `form_core`, `shape_joint`, `assemble_unit`, `treat_core`, `tune_unit`, `package_unit`) are available, and the workpiece meets the target.  

**Applicability:**  
- The observed trajectory validates that the sequence of operations (form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver) satisfies the product delivery acceptance rule.  
- Starting stock provides `activate_joint` and `treat_core`, eliminating the need to reprocess them.  

**Unresolved Cases:**  
- **Reordering Independence:** While the trajectory shows a specific order, the rules permit independent operations to be reordered (e.g., `calibrate_bench` might precede `assemble_unit` if dependencies allow).  
- **Alternative Paths:** If `calibrate_bench` or `tune_unit` were missing, the workflow would require additional steps, but this case does not test such scenarios.  

**Evidence Rules Out:**  
- Skipping `assemble_unit` or `tune_unit` would leave critical outputs missing, preventing successful delivery.  
- Reusing unprocessed outputs (e.g., `form_core` without `shape_joint`) is invalid, as the trajectory shows all steps are executed sequentially.  

**Preserved Alternatives:**  
- The skill does not assume `form_core` or `shape_joint` are always required, but the evidence here ties them to the successful outcome.  
- The `deliver` tool’s applicability depends on the full set of outputs, but no single step in this case establishes a "never" rule for partial completion.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules**:  
1. **Core Preparation**: `treat_core` → `form_core` must precede `assemble_unit` and `tune_unit`.  
2. **Joint and Calibration**: `shape_joint` and `calibrate_bench` are prerequisites for `assemble_unit`.  
3. **Assembly and Tuning**: `assemble_unit` and `tune_unit` must occur before `package_unit`.  
4. **Final Submission**: `deliver` requires all intermediate outputs (`activate_joint`, `form_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`) to be completed.  

**Observations**:  
- The trajectory successfully completes all steps in the order: `treat_core` → `form_core` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`.  
- `activate_joint` was already present in starting_stock, so it was not processed.  
- Each step’s output is explicitly added to `available_outputs`, confirming dependencies are met.  
- The final `deliver` action is valid because all required outputs are present.  

**Unresolved Cases**:  
- **Alternative Order**: Could `calibrate_bench` or `shape_joint` be reordered without affecting the outcome? The evidence does not rule this out, as dependencies are not explicitly defined beyond the observed sequence.  
- **Missing Steps**: No step was omitted in this instance, but a failed episode might reveal dependencies not captured here.  

**Key Distinction**:  
- The evidence **rules out** skipping `treat_core` or `form_core` (as `deliver` failed in earlier steps of other trajectories).  
- The evidence **does not rule out** parallel processing of independent steps (e.g., `calibrate_bench` and `shape_joint`), though the observed trajectory sequenced them linearly.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Assembly-Station Output Requirements  
**Supported Rules**:  
- To produce `output:assemble_unit`, the following must be completed:  
  1. `calibrate_bench` (calibrated fixture output).  
  2. `form_core` (formed core output).  
  3. `treat_core` (treated core output).  
  4. `shape_joint` and `activate_joint` (already present in starting stock).  
- The `assemble_unit` tool requires all outputs in its acceptance rule, which includes the formed core and treated core (not explicitly stated in the tool description but inferred from the terminal failure).  

**Applicability**:  
- This rule applies to work orders targeting `output:assemble_unit` where starting stock includes shaped and activated joints.  
- The sequence `calibrate_bench → form_core → treat_core → assemble_unit` is critical to avoid missing prerequisites.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `treat_core` be optional if `form_core` is skipped? The trajectory’s failure rules out this possibility, as `treat_core` was performed but `form_core` was missing.  
- **Alternative Explanation**: The `assemble_unit` acceptance rule might implicitly require `calibrate_bench` and `form_core`, but the tool description does not explicitly state this. The terminal cause ("missing_processing_prerequisite") confirms `form_core` was unmet.  

**Observations**:  
- The trajectory failed at `assemble_unit` due to a missing prerequisite, likely `form_core`.  
- `treat_core` was completed but did not resolve the failure, suggesting it is not a direct prerequisite for assembly.  
- `calibrate_bench` and `shape_joint/activate_joint` were sufficient for partial progress but insufficient alone.  

**Caveats**:  
- A single example cannot confirm that `form_core` is always required. Further testing is needed to validate this dependency.  
- The tool `assemble_unit`’s acceptance rule may vary across instances, but this trajectory’s failure provides a strong indication of the required sequence.
</trajectory_skill>