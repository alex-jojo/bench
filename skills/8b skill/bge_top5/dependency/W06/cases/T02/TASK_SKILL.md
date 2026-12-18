<trajectory_skill id="R06">


### Provisional Skill: Joint Shaping and Calibration as Required Precedents  
**Supported Rules:**  
1. **Inspection After Joint Shaping:** Observations confirm that shaping the joint (`shape_joint`) must be followed by an inspection (`inspect`) to validate its completion. This step was executed successfully in the trajectory, ensuring the joint meets quality criteria before proceeding.  
2. **Calibration as a Mandatory Step:** The calibration of the bench (`calibrate_bench`) was performed in the trajectory, suggesting it is a prerequisite for final submission. While the product-vela acceptance rule does not explicitly list `calibrate_bench` as a required output, its inclusion in the available outputs and the successful submission imply it is implicitly necessary for the process.  

**Unresolved Cases:**  
- **Calibration Necessity:** The evidence does not definitively rule out scenarios where calibration might be optional. This step could depend on contextual factors (e.g., tool configuration) not observed in this instance.  
- **Alternative Paths:** The trajectory skips steps like `form_core` or `treat_core`, which are not part of the required outputs for product-vela. This suggests the process may allow for partial workflows, but the evidence does not confirm whether these steps are universally optional or conditional.  

**Applicability:**  
This skill applies to work orders requiring `product-vela` where the starting stock includes an activated joint. It assumes the need for inspection after joint shaping and calibration of the bench, but does not generalize to all configurations.  

**Citations:**  
- Step 1 (`shape_joint`) and Step 2 (`inspect`) establish the inspection requirement.  
- Step 3 (`calibrate_bench`) and Step 4 (`finish_work_order`) indicate calibration precedes submission, though its direct role in the product-vela rule remains untested.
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

<trajectory_skill id="R19">


### Provisional Skill:  
**Product-Vela Acceptance Requires Treated Core, Formed Core, Shaped Joint, Activated Joint, and Assembled Unit**  

#### Observed Rules:  
1. **Starting Stock**: The treated core is already available, eliminating the need to process `treat_core`.  
2. **Processing Sequence**:  
   - `form_core` (produces `output:form_core`) must precede `activate_joint` and `shape_joint`.  
   - `assemble_unit` requires `output:activate_joint`, `output:shape_joint`, and `output:form_core` as inputs.  
3. **Submission Failure**: The terminal outcome (`publication_rejected`) indicates the product-vela’s acceptance rule was unmet, despite completing `form_core`, `activate_joint`, `shape_joint`, and `assemble_unit`.  

#### Untested Possibilities:  
- **Missing Dependencies**: The product-vela might require additional outputs (e.g., `calibrate_bench`, `tune_unit`, or `package_unit`) not included in the steps.  
- **Order Sensitivity**: The sequence of operations (e.g., calibrating before assembling) might affect validity, but this is unconfirmed.  

#### Evidence Rules Out:  
- **Redundant Steps**: `treat_core` was not executed, but the treated core was already in starting stock, so it was not required.  
- **Over-Processing**: No evidence supports needing `calibrate_bench` or `tune_unit` for this instance.  

#### Alternative Explanations:  
- The rejection could stem from unobserved rules (e.g., resource constraints, work-unit limits).  
- The product-vela’s acceptance rule might require all outputs from `form_core` to `package_unit`, but this is not explicitly stated.  

This skill applies only to cases where the treated core is pre-existing and the listed steps are valid. Further testing is needed to resolve ambiguities.
</trajectory_skill>