<trajectory_skill id="R01">


### Provisional Skill: Direct Treated Core Production  
**Supported Rules:**  
- **Target-specific processing:** For a work order requiring `output:treat_core`, the `treat_core` tool directly produces the required output without prerequisites (e.g., `form_core` or `calibrate_bench`).  
- **Inspection confirmation:** After processing `treat_core`, an inspection step (`inspect`) confirms the output is available and valid.  
- **Submission via `finish_work_order`:** Once `output:treat_core` is available, the `finish_work_order` tool is the correct submission method for this target.  

**Applicability:**  
This rule applies only to work orders explicitly targeting `output:treat_core` with no additional outputs required (e.g., no packaging or assembly steps).  

**Unresolved Cases:**  
- **Alternative paths:** The trajectory does not test whether other sequences (e.g., `form_core` → `treat_core`) could also achieve the goal.  
- **Resource constraints:** The example uses 2 work units (treatment and submission), but efficiency might vary with different starting resources.  

**Evidence-Ruled Out:**  
- Steps like `calibrate_bench` or `assemble_unit` are unnecessary for this specific target.  
- Repeating `treat_core` or using `deliver` instead of `finish_work_order` would fail due to incorrect submission tools or missing outputs.  

**Preserved Alternatives:**  
- If the target required additional outputs (e.g., packaging), this skill would not apply.  
- Other tools (e.g., `shape_joint`) might be relevant in different contexts not observed here.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Direct Core Formation with Pre-Treated Core  
**Supported Rules:**  
- If `output:treat_core` is present in starting_stock, `form_core` can be executed directly without prior steps.  
- Submission via `finish_work_order` is valid once `output:form_core` is produced, as it matches the target deliverable.  

**Observations Establish:**  
- The trajectory confirms that `form_core` succeeded when `output:treat_core` was already available, eliminating the need for additional preprocessing.  
- The final submission used `finish_work_order`, aligning with the work order’s target of producing `output:form_core`.  

**Untested Possibility vs. Rule Out:**  
- **Untested:** If `output:treat_core` were absent, might `form_core` require alternative inputs (e.g., `calibrate_bench` or `shape_joint`)?  
- **Rule Out:** The evidence shows no such dependency here, as `form_core` completed successfully with only `output:treat_core` present.  

**Alternative Explanations:**  
- The `inspect` steps verify that `form_core` was the sole required operation, leaving no ambiguity about its necessity.  
- The use of `finish_work_order` rather than `deliver` suggests the deliverable is a local target, not a product for external delivery.  

**Applicability:**  
This skill applies only when `output:treat_core` is pre-existing in starting_stock. Other workflows may require additional steps.
</trajectory_skill>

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

<trajectory_skill id="R11">


### Skill: Formed Core Production Requirements  
**Supported Rules**:  
- To produce `output:form_core`, the workpiece must have both `output:shape_joint` (from `shape_joint`) and `output:calibrate_bench` (from `calibrate_bench`) as prerequisites.  
- The `form_core` tool cannot be executed without these inputs, as evidenced by the terminal failure in the trajectory.  
- The `finish_work_order` tool must be used for submission once all required outputs (`output:form_core`) are achieved.  

**Applicability**:  
This rule applies to work orders targeting `output:form_core` where the starting stock includes `output:activate_joint` but requires additional steps (e.g., calibration, joint shaping) to meet the tool’s prerequisites.  

**Unresolved Cases**:  
- The trajectory does not confirm whether `calibrate_bench` is a mandatory prerequisite for `form_core` or if other unobserved tools (e.g., `treat_core`, `assemble_unit`) might also be required.  
- The failure could also stem from untested dependencies (e.g., resource constraints or missing intermediate steps).  

**Observations**:  
- The failed `form_core` attempt in the trajectory rules out the possibility of completing it without `output:calibrate_bench` or `output:shape_joint`.  
- The sequence `shape_joint → calibrate_bench → form_core` is implied as necessary but not explicitly validated.  
- The `inspect` tool confirms that `output:shape_joint` was available, but the missing `calibrate_bench` output caused the failure.  

**Caveats**:  
A single trajectory cannot establish an "always" rule. Alternative explanations (e.g., insufficient work units, tool-specific constraints) remain possible but are not ruled out by the evidence.
</trajectory_skill>