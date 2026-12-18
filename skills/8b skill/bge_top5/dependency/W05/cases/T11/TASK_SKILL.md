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

<trajectory_skill id="R08">


### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules:**  
1. **Dependency Chain:** To deliver a qualified product, the following steps must be executed in this order:  
   - `shape_joint` (to generate `output:shape_joint`)  
   - `assemble_unit` (requires `output:shape_joint` and `output:activate_joint` from starting stock)  
   - `calibrate_bench` (independent, no prerequisites beyond starting stock)  
   - `tune_unit` (requires `output:assemble_unit` and `output:calibrate_bench`)  
   - `package_unit` (requires all prior outputs)  
   - `deliver` (requires all outputs except `output:treat_core` and `output:form_core`, which are in starting stock).  

2. **Submission Condition:** The `deliver` tool is valid only after all required outputs (except those in starting stock) are produced.  

**Observations:**  
- The trajectory confirms that executing these steps in sequence completes the work order with 6 calls, meeting the target of "Produce and deliver one qualified product."  
- The `inspect` tool’s reports verify that each step’s output is added to `available_outputs` without conflicts.  

**Unresolved Cases:**  
- **Alternative Order:** Could `calibrate_bench` or `tune_unit` be reordered without breaking dependencies? The evidence does not rule this out, as the current sequence is one valid path.  
- **Missing Prerequisites:** If `assemble_unit` were performed before `shape_joint`, it would fail (since `output:shape_joint` is a prerequisite). This is ruled out by the observed success.  

**Caveats:**  
- This skill applies to trajectories where `output:treat_core` and `output:form_core` are pre-existing in starting stock.  
- The `deliver` tool’s acceptance depends on the specific acceptance rule for the target "delivered," which is not explicitly defined here.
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

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules:**  
1. **Core Treatment and Formation:** `treat_core` must precede `form_core` (observed in step 1→2).  
2. **Joint Activation Dependency:** `activate_joint` (starting stock) is a prerequisite for `shape_joint` (step 3).  
3. **Calibration as a Precondition:** `calibrate_bench` (step 4) must occur after core and joint processing (steps 1–3).  
4. **Assembly and Tuning Order:** `assemble_unit` (step 5) and `tune_unit` (step 6) follow calibration.  
5. **Packaging Finalizes Output:** `package_unit` (step 7) requires all prior steps (steps 1–6) to complete.  
6. **Delivery as Terminal Step:** `deliver` (step 8) necessitates all outputs from steps 1–7.  

**Applicability:**  
This sequence is valid for product delivery orders requiring `delivered` as the target. The starting stock’s `activate_joint` enables `shape_joint` without additional steps.  

**Unresolved Cases:**  
- **Alternative Orderings:** Could `calibrate_bench` be performed earlier than `form_core`? The evidence does not rule this out, but the observed trajectory prioritizes core treatment before calibration.  
- **Missing Dependencies:** If `assemble_unit` or `tune_unit` were omitted, the final product might fail acceptance (untested).  
- **Parallelism:** Independent operations (e.g., `calibrate_bench` vs. `shape_joint`) could theoretically be reordered, but the observed trajectory enforces a linear flow.  

**Evidence Rules Out:**  
- Repeating steps (e.g., reusing `treat_core`) would scrap the workpiece (per public instructions).  
- Skipping `package_unit` would prevent delivery (terminal step requires all outputs).  

**Note:** This skill is derived from a single successful trajectory and cannot establish universal rules. Other workflows may exist under different constraints.
</trajectory_skill>