<trajectory_skill id="R01">


### Skill: Direct Treated Core Production  
**Supported Rule**: If the target is `output:treat_core` and starting_stock has no prior processing, apply `treat_core` directly.  
**Applicability**: Valid when the work order requires `output:treat_core` and no other outputs are needed (e.g., local orders).  
**Observations**:  
- The trajectory successfully produced `output:treat_core` by calling `treat_core` without prerequisites, confirmed by `inspect` and `finish_work_order`.  
- No prior steps (e.g., `form_core`, `calibrate_bench`, or `shape_joint`) were required in this case.  

**Unresolved Cases**:  
- **Untested Possibility**: If starting_stock included intermediate outputs (e.g., `form_core`), `treat_core` might require additional steps.  
- **Evidence Rules Out**: In this instance, the absence of starting processing operations allows `treat_core` to be applied directly.  

**Preserved Alternatives**:  
- Other workflows (e.g., assembling units or packaging) may still require additional tools, but this rule is specific to the `treat_core` target.  
- The `finish_work_order` submission is valid once `output:treat_core` is available, as confirmed by the terminal success.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Form Core When Treated Core is Preexisting  
**Supported Rules:**  
- If the target is `output:form_core` and `output:treat_core` is already in starting_stock, then `form_core` is the sole required processing step.  
- Submission via `finish_work_order` is valid once `output:form_core` is produced, as the target is met.  
- Inspection confirms availability of prerequisites and outputs, ensuring no redundant steps.  

**Observations Establish:**  
- The trajectory demonstrates that `form_core` was necessary to fulfill the work order’s target, as the starting_stock included only `output:treat_core`.  
- The use of `finish_work_order` after producing `output:form_core` aligns with the submission tool specified in the work order.  

**Unresolved Cases:**  
- If the target required additional outputs (e.g., `output:assemble_unit` or `output:package_unit`), this example does not address those dependencies.  
- The role of `inspect` in verifying intermediate states is critical, but its exact interaction with submission rules remains untested in this context.  

**Evidence Rules Out:**  
- Repeated use of `form_core` after success is invalid (processing is single-use).  
- Submitting via `deliver` instead of `finish_work_order` would fail, as the latter is explicitly designated for the target.  

**Alternative Explanations:**  
- The trajectory might have succeeded even without the second `inspect`, but the observation confirms completeness of required outputs.  
- The `treat_core` prerequisite could theoretically be missing, but the starting_stock explicitly states it is present.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Form Core Requires Additional Prerequisites

**Supported Rules and Applicability:**  
The `form_core` tool requires all of its inputs, which are not fully established in this trajectory. Observations show that `shape_joint` (producing `output:shape_joint`) and `calibrate_bench` (producing `output:calibrate_bench`) were completed, yet `form_core` failed with a "missing_processing_prerequisite" error. This indicates that at least one additional input is required for `form_core` beyond the shaped joint and calibrated fixture.  

**Observed Constraints:**  
- The starting stock included `output:activate_joint` but no other processed outputs.  
- `shape_joint` and `calibrate_bench` were executed, adding `output:shape_joint` and `output:calibrate_bench` to available outputs.  
- `form_core` could not proceed despite these prerequisites, suggesting missing dependencies.  

**Unresolved Cases:**  
- **Untested Possibility:** `form_core` may require `treat_core` (treated core output) or `assemble_unit` (assembly-station output) as inputs, which were not processed in this trajectory.  
- **Ruled Out:** The failure does not confirm or deny the necessity of `output:activate_joint` (already present) or other tools like `tune_unit` or `package_unit`, as their relevance to `form_core` is unobserved.  

**Alternative Explanations:**  
1. The `form_core` tool may require a specific sequence of operations (e.g., `treat_core` before `form_core`).  
2. The error could stem from unobserved constraints (e.g., resource limits or tool-specific dependencies).  

**Recommendation:**  
Future tasks should verify all required inputs for `form_core` (e.g., via `inspect`) before attempting the operation. The failure in this case does not establish a definitive rule but highlights the necessity of ensuring all prerequisites are met.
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