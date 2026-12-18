<trajectory_skill id="R04">


### Provisional Skill: Direct Shaping from Activated Joint  
**Supported Rule**: If the `output:activate_joint` is available in starting_stock, the `shape_joint` tool can be applied directly to produce `output:shape_joint` without requiring intermediate steps like calibration or core-forming. This satisfies the target for a work order requesting `output:shape_joint`.  

**Observations**:  
- The trajectory confirms `output:activate_joint` was present initially.  
- Applying `shape_joint` (step 2) produced `output:shape_joint`, which was verified by inspection (step 3).  
- Submission via `finish_work_order` (step 4) succeeded, indicating the target was met.  

**Untested Possibilities**:  
- Other work orders requiring `output:shape_joint` might involve additional dependencies (e.g., calibration or assembly), but this case does not rule them out.  
- Alternative paths (e.g., using `treat_core` or `form_core`) could be valid in different contexts but are not observed here.  

**Evidence Rules Out**:  
- No prior processing (e.g., `calibrate_bench`, `form_core`) was required for this specific target.  
- Repeating `shape_joint` or using unrelated tools (e.g., `package_unit`) would be redundant here.  

**Limitation**: This skill applies only to work orders with `output:shape_joint` as the sole target and starting_stock containing `output:activate_joint`. Other configurations may require additional steps.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Product Delivery Workflow  
**Supported Rules**:  
1. **Prerequisites**: The workpiece must include `treated_core`, `formed_core`, and `assemble_unit` from starting stock.  
2. **Processing Sequence**:  
   - `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit` → `package_unit` (in this order, though dependencies may allow reordering).  
   - Each step produces a unique output, and all must be completed before delivery.  
3. **Submission**: Use `deliver` once all required outputs are available.  

**Observations**:  
- The trajectory confirms that the sequence of processing steps (activating, shaping, calibrating, tuning, packaging) generates the necessary outputs for delivery.  
- The `deliver` tool succeeds when all outputs are present, as evidenced by the terminal success.  

**Unresolved Cases**:  
- The order of independent operations (e.g., `calibrate_bench` vs. `tune_unit`) is not definitively tied to success in this case. Alternative sequences might also work, but this instance does not test them.  
- The role of `assemble_unit` (already in starting stock) is untested in other workflows.  

**Caveats**:  
- This sequence is optimal for the given starting stock but does not rule out other valid sequences for different configurations.  
- A single successful example cannot confirm universal applicability.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Form Core Requires Calibration and Shaping

**Supported Rules:**  
To produce the `output:form_core`, the following prerequisites must be met:  
1. **`output:shape_joint`** (from `shape_joint` tool) must be completed.  
2. **`output:calibrate_bench`** (from `calibrate_bench` tool) must be completed.  

**Applicability:**  
This rule applies to work orders targeting `output:form_core` where the starting stock includes `output:activate_joint` but lacks other required inputs. The sequence `shape_joint → calibrate_bench → form_core` is inferred as necessary based on the failure observed in the trajectory.  

**Unresolved Cases:**  
- The exact dependency chain for `form_core` is not fully specified in the tools' descriptions. While `shape_joint` was completed, the failure suggests an unmet prerequisite (likely `calibrate_bench`), but this remains untested.  
- Alternative unobserved dependencies (e.g., `treat_core`, `assemble_unit`, or `tune_unit`) could also be required, but the evidence does not confirm this.  

**Observations:**  
- The trajectory failed at `form_core` due to a `missing_processing_prerequisite` after completing `shape_joint` but not `calibrate_bench`.  
- `output:activate_joint` was present in starting stock, but it was not explicitly used in the failed attempt.  

**Caveats:**  
This skill is provisional and cannot establish an "always" or "never" rule. Further testing is required to confirm dependencies.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: `shape_joint_requires_prerequisites`

**Supported Rules:**  
To produce `output:shape_joint`, the following prerequisites must be fulfilled:  
1. **Calibration**: `output:calibrate_bench` must be completed (fixture calibration).  
2. **Activation**: `output:activate_joint` must be completed (joint activation).  
3. **Core Treatment**: `output:treat_core` must be present (already in starting stock).  

**Applicability:**  
This rule applies to work orders targeting `output:shape_joint` where the starting stock includes `output:treat_core` but lacks calibration or activation steps. The failure in the trajectory confirms that missing these prerequisites invalidates the `shape_joint` process.  

**Unresolved Cases:**  
- **Untested Possibility**: Could `output:assemble_unit` or `output:form_core` act as implicit prerequisites for `shape_joint`? The trajectory’s failure does not rule this out, as the attempted step lacked multiple potential dependencies.  
- **Alternative Explanation**: The failure might stem from an unobserved interaction between `output:assemble_unit` and `output:form_core` (e.g., assembly requiring core alignment).  

**Observations:**  
- The trajectory failed at `shape_joint` due to `missing_processing_prerequisite`, confirming that prerequisites beyond `treat_core` are required.  
- `output:calibrate_bench` and `output:activate_joint` were not executed, leaving their necessity unverified but strongly implied by the failure.  

**Action Guidance:**  
Prioritize completing `calibrate_bench` and `activate_joint` before attempting `shape_joint` to avoid premature failure. Verify if additional steps (e.g., `assemble_unit`) are required based on context.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Core Preparation and Joint Activation  
**Supported Rules**:  
- **Core Treatment**: `treat_core` must precede `form_core` (observed in trajectory).  
- **Joint Shaping**: `shape_joint` requires the pre-existing `activate_joint` (from starting stock).  
- **Core Formation**: `form_core` depends on `treat_core` and `shape_joint` (available after step 3).  
- **Submission Condition**: A product order requires all outputs in its acceptance rule (unobserved, but implied by rejection).  

**Applicability**:  
This sequence (treat_core → shape_joint → form_core) is valid for core/joint preparation but incomplete for final product acceptance. The rejection suggests missing steps (e.g., assembly, packaging, or tuning).  

**Untested Possibilities**:  
- The product-luma acceptance rule may require additional steps like `assemble_unit`, `package_unit`, or `tune_unit`.  
- Calibration (`calibrate_bench`) might be a prerequisite for some operations.  

**Ruled Out**:  
- Submitting after only three steps (treat_core, shape_joint, form_core) is insufficient, as the terminal cause was "publication_rejected."  
- Reusing `activate_joint` (from starting stock) is valid, but its role in the final product is unconfirmed.  

**Alternative Explanations**:  
1. The acceptance rule for "product-luma" includes unobserved dependencies (e.g., calibration or assembly).  
2. The order of operations (e.g., tuning before packaging) may affect success.  
3. Resource constraints (work units) could have limited further steps.  

**Note**: This skill does not establish a universal rule but identifies a valid partial sequence that aligns with observed dependencies.
</trajectory_skill>