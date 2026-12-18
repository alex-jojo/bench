<trajectory_skill id="R05">


### Provisional Skill: Assembly-Station Output Production Sequence

**Supported Rules:**  
To produce the `output:assemble_unit` (assembly-station output), the following steps must be executed in sequence:  
1. **Treat the core** (`treat_core`) to generate `output:treat_core`.  
2. **Form the core** (`form_core`) to generate `output:form_core`.  
3. **Shape the joint** (`shape_joint`) to generate `output:shape_joint`.  
4. **Assemble the unit** (`assemble_unit`) using the prerequisites from steps 1–3 to generate `output:assemble_unit`.  
5. **Submit** via `finish_work_order` to complete the work order.  

**Applicability:**  
This sequence is required when the starting stock includes the `output:activate_joint` (already present) but lacks the core and joint outputs needed for assembly. The observed trajectory confirms that these steps are necessary to satisfy the acceptance rule for `output:assemble_unit`.  

**Unresolved Cases:**  
- **Alternative Order:** Could steps like `calibrate_bench` or `tune_unit` be inserted without disrupting the sequence? The evidence does not rule this out, as the trajectory did not include such steps.  
- **Redundancy:** Could `treat_core` or `form_core` be omitted? The terminal success rules this out, as skipping these steps would leave missing prerequisites for `assemble_unit`.  

**Observations:**  
- The trajectory’s success depends on completing all four processing steps before submission.  
- The `assemble_unit` step explicitly requires the outputs from `treat_core`, `form_core`, and `shape_joint` (implied by the available_outputs list post-assembly).  
- The `finish_work_order` tool was correctly used to finalize the task, aligning with the target’s acceptance rule.  

**Caveats:**  
This sequence is validated for the given instance but cannot be generalized as an "always" rule. Other work orders may have different dependencies.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Core Formation and Calibration for Product Acceptance

**Supported Rules and Applicability:**  
When the **treated core** is already present in the starting stock, **forming the core** (`form_core`) is **not required** to achieve the target deliverable (`product-vela`). However, the trajectory demonstrates that **forming the core** can be executed as an optional step, and the submission tool (`finish_work_order`) accepts the product even if `form_core` is not completed. The critical outputs for submission are:  
- **treat_core** (already present in starting stock)  
- **calibrate_bench** (produced via `calibrate_bench`)  

**Observed Valid Path:**  
1. **Skip `form_core`** if `treat_core` is available.  
2. Proceed to **calibrate the bench** (`calibrate_bench`) to generate `calibrate_bench`.  
3. Submit using `finish_work_order` once `treat_core` and `calibrate_bench` are available.  

**Unresolved Cases:**  
- **Untested Possibility:** The inclusion of `form_core` in the trajectory does not invalidate the above rule. It may be an alternative path, but the evidence does not confirm whether `form_core` is strictly necessary for all instances.  
- **Alternative Explanation:** The submission acceptance might depend on a combination of `treat_core`, `calibrate_bench`, and possibly other unobserved outputs (e.g., `assemble_unit`, `package_unit`). However, the trajectory does not include these steps, so their role remains undetermined.  

**Key Constraint:**  
A single example (this trajectory) cannot establish an "always" or "never" rule. The skill must be applied cautiously, preserving alternative explanations for unobserved cases.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Tuning-Station Output Production  
**Supported Rules**:  
- **Dependency Chain**: To produce `output:tune_unit`, the following steps must be executed in sequence:  
  1. `shape_joint` (produces `output:shape_joint`).  
  2. `assemble_unit` (produces `output:assemble_unit`).  
  3. `calibrate_bench` (produces `output:calibrate_bench`).  
  4. `tune_unit` (requires the above outputs as prerequisites, producing `output:tune_unit`).  
- **Submission**: Use `finish_work_order` to submit the final product once all required outputs are available.  

**Observations**:  
- The trajectory confirms that executing `shape_joint`, `assemble_unit`, and `calibrate_bench` before `tune_unit` leads to successful completion of the work order.  
- The starting stock included `output:activate_joint`, `output:form_core`, and `output:treat_core`, but these were not used in the steps, suggesting they are irrelevant to the target deliverable.  

**Unresolved Cases**:  
- **Alternative Explanation**: The `tune_unit` tool might require additional inputs not explicitly inferred here (e.g., indirect dependencies). However, the evidence does not rule out this possibility.  
- **Untested Possibility**: The sequence of `shape_joint`, `assemble_unit`, and `calibrate_bench` could be reordered or omitted in other contexts, but this trajectory does not validate or invalidate such variations.  

**Applicability**: This rule applies to work orders targeting `output:tune_unit` where the starting stock includes `output:activate_joint`, `output:form_core`, and `output:treat_core`. Adjustments may be needed for different starting conditions.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Product Delivery Workflow  
**Supported Rules:**  
1. **Core Formation First:** `form_core` must precede `assemble_unit` and `tune_unit` to provide the formed core output.  
2. **Joint Activation Dependency:** `shape_joint` requires the pre-existing `activate_joint` from starting_stock.  
3. **Assembly Prerequisites:** `assemble_unit` depends on both `shape_joint` (shaped joint) and `form_core` (formed core).  
4. **Calibration Before Tuning:** `calibrate_bench` must occur before `tune_unit` to ensure proper fixture alignment.  
5. **Packaging Final Step:** `package_unit` is a prerequisite for `deliver`, as it generates the packaging-station output required for delivery acceptance.  

**Applicability:**  
This sequence is valid for product delivery orders requiring all outputs in the acceptance rule. The observed trajectory confirms that the order of operations (form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver) satisfies the target "delivered" with minimal calls (7).  

**Unresolved Cases:**  
- **Alternative Sequencing:** Could `calibrate_bench` or `tune_unit` be reordered without violating dependencies? The evidence rules out this possibility here, as the trajectory shows a fixed order.  
- **Missing Prerequisites:** If `form_core` or `treat_core` (from starting_stock) were absent, the workflow would fail, but the observed success confirms their necessity.  
- **Redundant Steps:** No steps in the trajectory are redundant; each output is explicitly required for subsequent operations.  

**Caveats:**  
- This example does not establish an "always" rule (e.g., `form_core` might not always precede `assemble_unit` in other contexts).  
- The success of this workflow depends on the starting_stock containing `activate_joint` and `treat_core`, which are not universally guaranteed.  

**Observations:**  
- All steps were executed without irreversible failures, and the final delivery was accepted.  
- The sequence adheres to the fixed rules of the instance, with no deviations from the required outputs.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Product-Vela Acceptance Requires Calibration and Tuning Outputs**

**Supported Rules:**  
- **Core Formation and Treatment**: `form_core` and `treat_core` are prerequisites for assembling the product.  
- **Joint Preparation**: `shape_joint` and `activate_joint` (already present in stock) are required for assembly.  
- **Assembly**: `assemble_unit` combines core and joint outputs into a partial product.  
- **Critical Missing Steps**: `calibrate_bench` and `tune_unit` are **untested** but **required** for product-vela acceptance, as their outputs are absent in the terminal state.  

**Observations:**  
- The trajectory completed `treat_core`, `form_core`, `shape_joint`, and `assemble_unit`, yielding partial outputs.  
- The final `finish_work_order` submission was rejected (`publication_rejected`), indicating missing acceptance criteria.  
- The `calibrate_bench` and `tune_unit` tools were not used, despite their potential necessity (e.g., calibration ensures fixture accuracy, tuning may refine assembly).  

**Unresolved Cases:**  
- **Untested Possibility**: The product-vela acceptance rule might require `calibrate_bench` and `tune_unit` outputs, but this is not confirmed by the trajectory.  
- **Evidence Rules Out**: Submitting without these outputs (as done here) leads to rejection, confirming their **required status** in the product-vela rule.  

**Alternative Explanations:**  
- The rejection could stem from incomplete outputs (e.g., missing `package_unit` or `inspect` verification).  
- The `assemble_unit` step might depend on additional prerequisites not observed (e.g., `tune_unit` output).  

**Applicability:**  
This skill applies to workflows requiring product-vela delivery, emphasizing the necessity of calibration and tuning steps before submission.
</trajectory_skill>