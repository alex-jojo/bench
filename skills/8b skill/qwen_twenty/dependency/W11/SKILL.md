<trajectory_skill id="R01">


### Provisional Skill: Direct Core Treatment for Treated Core Output  
**Supported Rules**:  
- If the target is `output:treat_core` and no prior processing steps are required (as indicated by `starting_stock`), directly using the `treat_core` tool produces the required output.  
- Inspection after treatment confirms availability of `output:treat_core`, and submission via `finish_work_order` completes the work order.  

**Applicability**:  
- Valid for work orders with a target of `output:treat_core` and no dependencies on other outputs (e.g., `form_core`, `calibrate_bench`).  
- Requires no additional tools or steps in this specific case, as the trajectory demonstrates a direct path to success.  

**Unresolved Cases**:  
- **Untested Possibility**: If the target required intermediate steps (e.g., calibration or assembly), this approach might fail. However, the evidence here rules out such dependencies for the treated core output.  
- **Alternative Explanations**: Other workflows (e.g., forming a core first) could theoretically apply, but the observed trajectory confirms that `treat_core` alone suffices for this instance.  

**Caveats**:  
- This example does not establish a universal rule. Other work orders with the same target might require additional steps if dependencies exist.  
- The success here hinges on the absence of prerequisites; if `treat_core` required inputs not provided in `starting_stock`, the outcome would differ.  

**Observations**:  
- The trajectory confirms that `treat_core` produces the required output without prior operations.  
- Submission via `finish_work_order` accepts the output, ending the work order efficiently.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Form Core Directly When Treated Core is Available  
**Supported Rules**:  
- If the **treated_core** output is already present in starting_stock, the **form_core** tool can be applied directly to produce **output:form_core** without requiring additional preprocessing steps.  
- The **finish_work_order** tool is valid for submission when **output:form_core** is achieved, as demonstrated by the terminal success in this trajectory.  

**Observations**:  
- The trajectory confirms that **form_core** was successfully produced (step 2) and accepted (step 4) without intermediate steps like **calibrate_bench** or **assemble_unit**.  
- The presence of **treated_core** in starting_stock (initial state) was not utilized as an input for **form_core**, suggesting no dependency between these outputs in this case.  

**Untested Possibilities**:  
- The **treated_core** output might still be required for **form_core** in other contexts, but this instance does not confirm or refute that.  
- Alternative paths involving **shape_joint**, **activate_joint**, or **package_unit** could be valid for different deliverables but are not explored here.  

**Evidence Rules Out**:  
- Reusing **treated_core** as an input for **form_core** is unnecessary in this scenario.  
- The **form_core** tool does not require prior operations like **calibrate_bench** or **shape_joint** when **treated_core** is already available.  

**Reservations**:  
This single example does not establish a universal rule. Other work orders might require additional steps, and dependencies could vary based on unobserved conditions.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Direct Output Production and Submission for Local Orders  

**Supported Rules:**  
1. **Direct Tool Use:** If the target requires a single output (e.g., `output:activate_joint`), the corresponding tool (`activate_joint`) produces it directly without prerequisites.  
2. **Inspection Confirmation:** After producing the output, an inspection confirms its availability and tracks completed operations.  
3. **Submission via `finish_work_order`:** For local orders requiring only the named output, submission via `finish_work_order` completes the task.  

**Applicability:**  
- Valid when the work order’s `required_output` matches a tool’s `produces` field and no dependencies exist.  
- Requires starting_stock to have no prior operations (as in this case).  

**Unresolved Cases:**  
- **Multiple Outputs:** If the target requires multiple outputs (e.g., a product order), additional steps (e.g., assembly, packaging) may be needed.  
- **Dependencies:** If the output depends on intermediate steps (e.g., `treat_core` requires `form_core`), the example’s single-step approach would fail.  

**Observed Evidence:**  
- `activate_joint` produced `output:activate_joint` directly.  
- Inspection confirmed the output’s availability.  
- `finish_work_order` correctly submitted the output, ending the order.  

**Excluded Possibilities:**  
- Repeating `activate_joint` after success would scrap the workpiece (per rules).  
- Using `deliver` instead of `finish_work_order` would be invalid for a local order.  

**Note:** This skill applies to tasks with standalone outputs but does not generalize to complex workflows or product orders.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Shaped Joint Production  
**Supported Rules:**  
- **Dependency:** `shape_joint` requires `output:activate_joint` as a prerequisite (already present in starting stock).  
- **Acceptance Condition:** Once `output:shape_joint` is produced, submission via `finish_work_order` completes the task.  
- **Observation:** The trajectory confirms that `shape_joint` can be executed directly when `output:activate_joint` is available, bypassing other tools like `calibrate_bench` or `form_core`.  

**Applicability:**  
Valid for work orders targeting `output:shape_joint` with `output:activate_joint` pre-existing in starting stock.  

**Unresolved Cases:**  
- **Alternative Path:** If `output:activate_joint` were absent, additional steps (e.g., `activate_joint`) would be required, but this case does not test that scenario.  
- **Tool Redundancy:** The use of `inspect` before submission is confirmed here, but its necessity in other configurations (e.g., complex product orders) remains untested.  

**Evidence Rules Out:**  
- Repeating `shape_joint` after success would scrap the workpiece (per tool constraints).  
- Skipping `inspect` before submission risks invalid submissions, as seen in the terminal diagnostic (`prefix_correct_steps` errors).  

**Caveat:** This skill is context-specific to the given trajectory and does not generalize to all work orders or tool combinations.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Assembly-Station Output Production  
**Supported Rules:**  
1. **Prerequisite Chain:** To produce `output:assemble_unit`, the `form_core` operation must be completed first. This is inferred from the trajectory where `form_core` was executed before `assemble_unit`, and the latter's success depended on the former's output.  
2. **Inspection Requirement:** After `form_core`, an inspection (`inspect`) is necessary to confirm its completion. The trajectory includes an inspection step post-`form_core`, which validated the availability of `output:form_core` and allowed progression.  
3. **Submission Tool:** The `finish_work_order` tool is the correct submission mechanism for the target `output:assemble_unit`, as demonstrated by the successful terminal acceptance in the trajectory.  

**Applicability:**  
- This rule set applies to work orders requiring `output:assemble_unit` as the deliverable, provided the starting stock includes `output:treat_core` (as in this case).  
- The `form_core` step is critical, even if `output:treat_core` is pre-existing, because the trajectory explicitly used `form_core` to generate `output:form_core` as an input for `assemble_unit`.  

**Unresolved Cases:**  
- **Alternative Input Dependency:** While `output:treat_core` is present in starting stock, the trajectory does not use it. This could imply it is unnecessary for this specific task, but other workflows might require it.  
- **Inspection Necessity:** The inspection after `form_core` was performed, but the trajectory does not confirm whether omitting it would fail. Thus, the rule "inspect after `form_core`" is supported here but not universally proven.  

**Cited Observations:**  
- `form_core` → `assemble_unit` dependency is explicitly validated by the trajectory's step sequence and output availability.  
- `finish_work_order` submission succeeded, confirming its correctness for this target.  
- `output:treat_core` was unused, suggesting it is not required for this particular deliverable.  

**Preserved Alternatives:**  
- The `treat_core` output might be required in other workflows but is irrelevant here.  
- The inspection step could be optional in some contexts, though this instance mandates it.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Calibrated Fixture Production Sequence  
**Supported Rules**:  
1. **Dependency Chain**: To produce `output:calibrate_bench` (calibrated fixture), the sequence `activate_joint` → `shape_joint` → `calibrate_bench` must be executed. This is inferred from the trajectory where these steps were completed in order, and the final submission succeeded.  
2. **Submission Tool**: Use `finish_work_order` when the target `output:calibrate_bench` is available, as demonstrated in the terminal step.  

**Applicability**:  
This sequence applies to work orders targeting the calibrated fixture output (`required_output`: `output:calibrate_bench`). It assumes no prior processing (as in the starting_stock) and that the acceptance rule for the deliverable requires only the calibrated fixture.  

**Unresolved Cases**:  
- **Alternative Dependencies**: The evidence does not rule out scenarios where `calibrate_bench` might require additional steps (e.g., core-forming or tuning) in other contexts.  
- **Order Flexibility**: While the trajectory shows a specific sequence, the instructions allow independent operations to be reordered. This example does not confirm whether the joint-activation/shaping steps are strictly required or optional.  

**Caveats**:  
- A single successful instance cannot establish universal rules (e.g., whether joint steps are always needed for calibration).  
- The trajectory does not test paths involving `form_core`, `treat_core`, or `package_unit`, leaving their relevance ambiguous.  

**Observations**:  
- The trajectory confirms that completing `activate_joint`, `shape_joint`, and `calibrate_bench` in sequence, followed by submission, achieves the target.  
- No irreversible failures occurred, and resource usage (work units, calls) aligns with optimal efficiency.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Product-Acceptance Workflow for Orions with Pre-Activated Joints**

#### **Supported Rules**  
1. **Dependency Order**:  
   - If the `activated_joint` is present in starting_stock, proceed with `shape_joint` → `calibrate_bench` → `tune_unit` before submission.  
   - These three steps (shaping, calibration, tuning) are sufficient to meet the `product-orion` acceptance rule when combined with the pre-existing `activated_joint`.  

2. **Submission Rule**:  
   - Use `finish_work_order` for product acceptance when the workpiece includes `activated_joint`, `shape_joint`, `calibrate_bench`, and `tune_unit` outputs.  

#### **Observations**  
- The trajectory confirms that the sequence `shape_joint`, `calibrate_bench`, `tune_unit` (in that order) completes the required outputs for `product-orion` without needing `form_core`, `treat_core`, or `assemble_unit`.  
- The pre-existing `activated_joint` in starting_stock eliminates the need to re-activate it.  
- The terminal success validates that the combination of these four outputs (including the pre-activated joint) satisfies the product acceptance rule.  

#### **Unresolved Cases**  
- **Alternative Paths**:  
  - The evidence does not rule out scenarios where `form_core` or `treat_core` might be required in other configurations (e.g., if the core is a mandatory component).  
  - The order of `calibrate_bench` and `tune_unit` was followed here, but other valid sequences (if allowed by rules) could exist.  
- **Generalization**:  
  - This workflow assumes the presence of `activated_joint` in starting_stock. If absent, `activate_joint` would be required, but this case does not test that scenario.  

#### **Key Constraints**  
- **No Overlap**: Repeating steps (e.g., re-calibrating after tuning) would fail due to irreversible processing rules.  
- **Resource Limits**: The trajectory used 3 work units (4 steps × 1 unit each), leaving 21 units, indicating no resource exhaustion in this case.  

This skill is applicable only to work orders with `activated_joint` in starting_stock and a target of `product-orion`. Other configurations may require additional steps or tools.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules:**  
1. **Core and Joint Preparation:**  
   - `shape_joint` must precede `assemble_unit` to produce the required shaped joint output.  
   - `form_core` and `treat_core` (from starting stock) are prerequisites for `assemble_unit`.  
   - `calibrate_bench` is required to generate the calibrated fixture output, which is a dependency for `tune_unit`.  

2. **Assembly and Tuning:**  
   - `assemble_unit` (using shaped joint, formed core, and treated core) produces an intermediate product.  
   - `tune_unit` (dependent on calibrated fixture) refines the assembly.  

3. **Packaging and Delivery:**  
   - `package_unit` (final step before delivery) requires all prior outputs to create a deliverable product.  
   - `deliver` is the final action, contingent on all acceptance rules being met.  

**Applicability:**  
This sequence is valid for product delivery orders requiring `delivered` as the target. It assumes starting stock includes `form_core`, `treat_core`, and `activate_joint`.  

**Unresolved Cases:**  
- **Alternative Order:** `calibrate_bench` could theoretically be reordered after `tune_unit` if calibration is not strictly prerequisite.  
- **Omission Risk:** Skipping `calibrate_bench` would fail `tune_unit`, but the example does not test this scenario.  
- **Parallel Steps:** The example assumes linear processing; parallel operations (e.g., tuning while packaging) are untested.  

**Observations:**  
- The trajectory confirms that all steps except `calibrate_bench` (which was added in step 3) were necessary.  
- The final delivery succeeded with all required outputs, validating the sequence.  
- No evidence rules out other valid sequences, but this path is optimal per the example.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Product Delivery Workflow  
**Supported Rules**:  
1. **Core Formation**: `form_core` must be executed first to produce the formed core, as it is a prerequisite for subsequent assembly steps.  
2. **Assembly Dependency**: `assemble_unit` requires the formed core (`form_core`) and activated joint (`activate_joint` from starting stock) to generate the assembly-station output.  
3. **Joint Shaping**: `shape_joint` depends on the activated joint (already available) and must precede calibration.  
4. **Calibration Requirement**: `calibrate_bench` is necessary before tuning (`tune_unit`) to ensure fixture alignment.  
5. **Tuning and Packaging**: `tune_unit` and `package_unit` are sequential steps that require prior assembly, shaping, and calibration.  
6. **Delivery**: `deliver` is the final step, requiring all outputs from `form_core`, `assemble_unit`, `shape_joint`, `calibrate_bench`, `tune_unit`, and `package_unit`, plus the pre-existing `activate_joint` and `treat_core` from starting stock.  

**Observations**:  
- The trajectory confirms that the sequence `form_core → assemble_unit → shape_joint → calibrate_bench → tune_unit → package_unit → deliver` completes the product delivery target with 7 calls, using 6 work units.  
- Starting stock provides `activate_joint` and `treat_core`, eliminating the need to process those tools.  
- All intermediate outputs are additive, and no steps were repeated or skipped.  

**Unresolved Cases**:  
- **Alternative Order**: The evidence does not rule out scenarios where `calibrate_bench` or `tune_unit` might be reordered independently, but this trajectory validates the observed sequence.  
- **Tool Redundancy**: The `inspect` tool is not used, so its role in verifying dependencies or resource constraints remains untested in this context.  

**Applicability**: This skill applies to product delivery orders requiring the listed tools and starting stock. It does not generalize to local orders or workflows with different starting materials.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules**:  
- **Core Treatment First**: `treat_core` must precede `form_core` and other downstream steps.  
- **Joint Activation Dependency**: `activate_joint` (pre-supplied) is a prerequisite for `shape_joint` and `assemble_unit`.  
- **Calibration and Tuning Order**: `calibrate_bench` and `tune_unit` must occur before `assemble_unit` and `package_unit`.  
- **Final Packaging**: `package_unit` is required before `deliver` to meet delivery acceptance criteria.  

**Observations**:  
- The trajectory successfully completes all 7 required outputs (`treat_core`, `shape_joint`, `calibrate_bench`, `tune_unit`, `form_core`, `assemble_unit`, `package_unit`) in sequence, leading to valid delivery.  
- The order of operations is critical: omitting or reordering steps (e.g., `form_core` before `treat_core`) would fail acceptance rules.  

**Unresolved Cases**:  
- **Alternative Sequencing**: Could `calibrate_bench` or `tune_unit` be reordered independently? The evidence does not rule out this possibility, but the observed success depends on their current placement.  
- **Parallelism**: Are some steps (e.g., `shape_joint` and `calibrate_bench`) truly independent, or could dependencies exist beyond the observed sequence?  

**Key Constraint**:  
A single trajectory cannot confirm universal rules; this sequence is optimal for the recorded conditions but may not apply to all configurations.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Core Formation Dependency  
**Supported Rule**: The `form_core` tool requires the `treat_core` output as a prerequisite.  
**Applicability**: This rule applies when the target is to produce `output:form_core` and the `treat_core` output has not been generated prior to attempting `form_core`.  
**Observed Evidence**:  
- The trajectory failed at `form_core` with a `missing_processing_prerequisite` error, despite having `output:shape_joint`, `output:calibrate_bench`, and `output:tune_unit` available.  
- The `treat_core` output was not completed in the sequence, suggesting it is a required input for `form_core`.  
**Unresolved Cases**:  
- The dependency chain between `treat_core` and `form_core` is inferred but not explicitly documented in the tool descriptions. Other untested possibilities (e.g., `assemble_unit` or `package_unit` as prerequisites) remain unresolved.  
**Alternative Explanations**:  
- The failure might stem from unobserved resource constraints (e.g., work units) or hidden dependencies not captured in the tool's stated rules.  
- The `form_core` tool could require additional outputs not listed in the trajectory (e.g., `activate_joint` or `calibrate_bench`), though the current evidence points to `treat_core` as the critical missing prerequisite.  

This skill is provisional and should be validated against further instances to confirm the necessity of `treat_core` for `form_core`.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: **Dependency of `shape_joint` on `activate_joint`**

**Supported Rules:**  
- To produce `output:shape_joint`, `output:activate_joint` must be completed first.  
- The `shape_joint` tool requires its input `output:activate_joint` (unspecified in tool descriptions but inferred from failure).  

**Applicability:**  
- Observed in the trajectory: `shape_joint` failed with a "missing_processing_prerequisite" error after `form_core`, `assemble_unit`, and `treat_core` were completed.  
- The starting stock included `treat_core` but not `activate_joint`, and no prior steps in the trajectory executed `activate_joint`.  

**Unresolved Cases:**  
- **Alternative Input Requirements:** While `shape_joint` may depend on other unobserved inputs (e.g., `calibrate_bench` or `assemble_unit`), the evidence rules out these possibilities because `assemble_unit` was completed and `calibrate_bench` was not executed.  
- **Order of Operations:** The failure definitively rules out `shape_joint` being executed without `activate_joint`, but does not confirm whether `activate_joint` is a mandatory prerequisite or one of multiple possible prerequisites.  

**Observations:**  
- The trajectory demonstrates that omitting `activate_joint` prevents `shape_joint` from completing, even when other required outputs (e.g., `form_core`, `treat_core`) are present.  
- The error "missing_processing_prerequisite" directly links the failure to an unmet input for `shape_joint`, which is not explicitly listed in the tool's description.  

**Untested Possibility:**  
- The `shape_joint` tool might require additional inputs not observed in this case (e.g., `calibrate_bench` or `tune_unit`). However, the evidence does not support this, as `assemble_unit` was completed and the failure occurred before those steps.  

**Conclusion:**  
This trajectory establishes that `activate_joint` is a critical prerequisite for `shape_joint`, but does not confirm whether it is the sole or one of multiple required inputs. Future tasks must include `activate_joint` before attempting `shape_joint`.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Assembly-Station Output Dependency  
**Supported Rules:**  
- **Required Inputs for `assemble_unit`:** The `assemble_unit` tool requires the `form_core` output (treated core) and the `activate_joint` output (already present in starting stock).  
- **Processing Order:** `form_core` must precede `treat_core`, which must precede `assemble_unit`.  
- **Acceptance Condition:** A product or delivery order requires all outputs in its acceptance rule (e.g., `output:assemble_unit`).  

**Observations:**  
- The trajectory failed at `assemble_unit` due to a **missing prerequisite** (`form_core` not produced).  
- `treat_core` was executed before `form_core`, which may violate dependency rules (if `treat_core` requires `form_core` as input).  
- The starting stock included `activate_joint` but not `form_core`, and no prior steps produced it.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `assemble_unit` require additional outputs (e.g., `calibrate_bench` or `tune_unit`)? The evidence does not confirm or rule this out.  
- **Alternative Explanation:** The failure might stem from insufficient work units or reordered operations, but the terminal cause explicitly cites a **missing processing prerequisite**.  

**Applicability:**  
This skill applies to work orders requiring `output:assemble_unit`, emphasizing the necessity of `form_core` as a foundational step. Reordering `form_core` before `treat_core` and `assemble_unit` could resolve the dependency issue.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Calibrated Fixture Output Dependency  
**Supported Rules:**  
- To produce `output:calibrate_bench`, the following steps must be completed in sequence:  
  1. `form_core` (produces `output:form_core`).  
  2. `assemble_unit` (produces `output:assemble_unit`).  
  3. `activate_joint` (produces `output:activate_joint`).  
- These steps are necessary but insufficient, as the final attempt to call `calibrate_bench` failed with a `missing_processing_prerequisite` error.  

**Observations:**  
- The trajectory confirms that `form_core`, `assemble_unit`, and `activate_joint` were successfully executed, adding their outputs to the available set.  
- The `calibrate_bench` step failed despite these prerequisites, suggesting an unobserved dependency (e.g., an unlisted input or an additional step like `treat_core` or `shape_joint`).  
- The starting stock included `output:treat_core`, which may be a hidden prerequisite for `calibrate_bench`, but its role remains unresolved.  

**Unresolved Cases:**  
- **Untested Possibility:** `calibrate_bench` might require `output:treat_core` or other outputs not explicitly processed in the trajectory.  
- **Evidence Rules Out:** The sequence `form_core → assemble_unit → activate_joint` alone is insufficient to satisfy `calibrate_bench`'s requirements.  

**Note:** A single example (this trajectory) cannot establish a universal rule. Alternative explanations, such as tool-specific input constraints or ordering dependencies, must be considered.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Tuning-Station Output Production  
**Supported Rules**:  
- To produce `output:tune_unit`, the following steps must be completed in sequence:  
  1. `treat_core` → generates `output:treat_core`.  
  2. `form_core` → generates `output:form_core`.  
  3. `activate_joint` → generates `output:activate_joint`.  
  4. `assemble_unit` → generates `output:assemble_unit`.  
  5. `shape_joint` → generates `output:shape_joint`.  
  6. `tune_unit` → requires **all prior outputs** (`output:assemble_unit`, `output:shape_joint`, `output:form_core`, `output:treat_core`, `output:activate_joint`) and **no missing prerequisites** to succeed.  

**Observations**:  
- The trajectory completed steps 1–5 successfully, producing all intermediate outputs.  
- Step 6 (`tune_unit`) failed due to a **missing processing prerequisite**, indicating **at least one required input was absent** despite prior outputs being available.  
- The failure does not confirm or deny dependencies beyond the listed steps.  

**Unresolved Cases**:  
- **Untested Possibility**: `tune_unit` might require an additional unobserved input (e.g., a combined output or external resource).  
- **Evidence Rules Out**: The failure was not due to resource exhaustion (work units remained at 18) or tool misapplication (tool `tune_unit` was correctly invoked).  

**Alternative Explanations**:  
- The prerequisite for `tune_unit` could involve an unlisted dependency (e.g., calibration via `calibrate_bench` or a specific order of operations).  
- The failure might stem from a **non-observed interaction** between intermediate outputs (e.g., `assemble_unit` and `shape_joint` needing to be processed together).  

**Applicability**: This skill applies to work orders requiring `output:tune_unit`, but **additional steps or prerequisites** may be needed in other contexts.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Package Unit Requires Assemble Unit as Prerequisite**

**Supported Rules:**  
- **Product Acceptance Rule for `package_unit`:** Requires `assemble_unit` output to be completed before activation.  
- **Processing Order Dependency:** `assemble_unit` must precede `package_unit` in workflows targeting `package_unit`.  

**Observations Establish:**  
1. The `package_unit` step failed due to a **missing_processing_prerequisite** (terminal cause), indicating an unmet input requirement.  
2. Available outputs before the failed step included `output:form_core`, `output:calibrate_bench`, `output:tune_unit`, and others, but **`assemble_unit` was absent**.  
3. The starting stock already provided `treat_core`, `activate_joint`, and `shape_joint`, but these were not linked to the failure.  

**Distinguished Cases:**  
- **Ruled Out:** The failure was not due to missing `calibrate_bench` or `form_core` (both were available).  
- **Untested Possibility:** The failure could stem from an unobserved input (e.g., `tune_unit` or `assemble_unit`), but the evidence **strongly implicates** `assemble_unit` as the missing prerequisite.  

**Alternative Explanations Preserved:**  
- The `package_unit` might require additional outputs (e.g., `tune_unit` or `calibrate_bench`) not yet tested in this context.  
- The failure could result from an unobserved rule (e.g., resource constraints or order-specific dependencies).  

**Applicability:**  
This skill applies to workflows targeting `package_unit` where `assemble_unit` is not already completed. It does not establish an absolute rule but highlights a **high-likelihood dependency** inferred from the observed failure.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Packaging Requires Tuning  
**Supported Rules:**  
- **Dependency Rule:** `package_unit` requires `tune_unit` as a prerequisite.  
- **Order Rule:** `tune_unit` must be completed before `package_unit` can be executed.  
- **Acceptance Rule:** A product order for `output:package_unit` necessitates all outputs in its acceptance criteria, including `tune_unit`.  

**Observations Establish:**  
- The trajectory failed at step 5 when attempting `package_unit` due to a **missing_processing_prerequisite**.  
- Prior steps completed `activate_joint`, `shape_joint`, `calibrate_bench`, and `assemble_unit`, but **`tune_unit` was unexecuted**.  
- Starting stock included `form_core` and `treat_core`, which were not prerequisites for `package_unit` in this case.  

**Untested Possibility:**  
- `package_unit` might require additional inputs beyond `tune_unit` (e.g., `assemble_unit` or others), but the evidence rules out `form_core`/`treat_core` as the cause.  

**Resolved Case:**  
- The failure directly correlates to the absence of `tune_unit`, confirming its necessity for `package_unit`.  
- A correct workflow would include `tune_unit` before `package_unit` to satisfy the acceptance rule.  

**Alternative Explanation:**  
- If `package_unit` required `assemble_unit` (already completed), the failure might still occur due to a different unobserved dependency. However, the explicit terminal cause points to `tune_unit` as the critical missing step.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Core Formation Redundancy and Submission Requirements

**Supported Rules:**  
1. **Redundant Core Formation:** If the treated core (`output:treat_core`) is already present in starting_stock, the `form_core` step is unnecessary.  
   - *Applicability:* Valid when `output:treat_core` is explicitly listed in `starting_stock`.  
   - *Evidence:* The trajectory included `form_core` despite the treated core being pre-existing, but this step consumed a work unit and did not contribute to the final product acceptance.  

2. **Submission Dependency on Assembly and Calibration:**  
   - The `assemble_unit` and `calibrate_bench` steps are prerequisites for submission.  
   - *Applicability:* Required for product-orion acceptance, as these outputs were included in the final available_outputs list.  
   - *Evidence:* The trajectory completed these steps, but the submission failed, indicating additional unmet requirements (e.g., missing `tune_unit` or `package_unit`).  

**Unresolved Cases:**  
- **Missing Outputs for Acceptance:** The terminal failure (`publication_rejected`) suggests the product-orion acceptance rule requires outputs beyond `assemble_unit` and `calibrate_bench`. Possible candidates: `tune_unit` or `package_unit`, which were not executed in the trajectory.  
- **Irrelevance of `form_core`:** While the treated core was pre-existing, the trajectory included `form_core`. This could be an error or a rule-specific exception (e.g., if `form_core` is required for downstream steps not observed here).  

**Alternative Explanations for Failure:**  
- The submission might have failed due to incomplete packaging (`package_unit`) or tuning (`tune_unit`), which are not explicitly tied to the rejection in the trajectory.  
- The `finish_work_order` tool might require all outputs in the product-orion acceptance rule (e.g., including `package_unit`), which were not fulfilled.  

**Key Takeaway:**  
Avoid redundant steps (e.g., `form_core` when `treat_core` is present) and verify all outputs in the product-orion acceptance rule before submission. The trajectory’s failure highlights the need to align completed operations with the target’s exact requirements.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Delivery Requires Full Acceptance Rule Outputs**

**Supported Rules:**  
- **Delivery acceptance** requires **all outputs in the target rule** (e.g., `delivered`).  
- **Missing steps** (e.g., `package_unit`) invalidate submission, even if other outputs are present.  
- **Inspection** (`inspect`) may be implicitly required before submission, but is not explicitly enforced in this instance.  

**Observations Establish:**  
- The trajectory completed **5/6 required outputs** (`treat_core`, `form_core`, `calibrate_bench`, `tune_unit`, `assemble_unit`) but **omitted `package_unit`**.  
- The `deliver` step failed with `publication_rejected`, correlating with the absence of `package_unit` in `available_outputs`.  
- No `inspect` tool use occurred, leaving unresolved whether inspection is a prerequisite for delivery.  

**Ruled Out:**  
- The failure is **not due to missing joints** (`activate_joint`/`shape_joint` were in starting stock).  
- The failure is **not due to resource exhaustion** (work units dropped from 24 to 19, leaving 19 remaining).  

**Untested Possibilities:**  
- **Unpackaged product** (`package_unit` missing) directly caused rejection.  
- **Implicit inspection** step was skipped, potentially invalidating the product.  

**Alternative Explanations:**  
- The `deliver` tool might require explicit `inspect` prior to submission, but this is not enforced in the observed steps.  
- The `package_unit` step could be optional in some configurations, but the terminal outcome rules this out for this instance.  

**Applicability:**  
This skill applies to product delivery orders requiring **all outputs in the acceptance rule**. It does not establish a universal rule but highlights the observed dependency on `package_unit` in this case.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Direct Submission of Pre-Existing Outputs**

**Supported Rules:**  
- If the required output (e.g., `output:treat_core`) is already present in the starting stock, no further processing is needed.  
- The `finish_work_order` tool should be used to submit the pre-existing output directly, avoiding redundant operations.  

**Applicability:**  
This rule applies when the target output is explicitly stated as available in the starting stock (e.g., "The treated core output is already present in the supplied stock"). Reprocessing such outputs (e.g., re-running `treat_core`) is invalid and causes failure due to irreversible resource loss.  

**Observed Evidence:**  
- In trajectory R20, `output:treat_core` was already in starting stock.  
- Attempting to reprocess it via `treat_core` (step 4) caused the workpiece to be voided, ending the order with a "reprocessing_initially_spent_operation" error.  
- Inspection (step 1) confirmed the output was available without prior processing.  

**Unresolved Cases:**  
- If the starting stock includes an output but the acceptance rule requires additional steps (e.g., calibration or assembly), the skill does not address those dependencies.  
- The rule assumes the pre-existing output meets the target criteria; if the target requires a different output (e.g., `output:form_core`), further processing may still be necessary.  

**Alternative Explanations:**  
- The failure could stem from a misinterpretation of the starting stock, but the evidence explicitly states `output:treat_core` was present.  
- The system might require explicit validation of pre-existing outputs, but the rules do not specify such a step.  

**Conclusion:**  
The trajectory demonstrates that reprocessing an already available output is invalid. The correct action is to submit the pre-existing output directly, preserving resources and avoiding irreversible errors. This rule does not apply to cases where additional processing is required to meet the target's acceptance criteria.
</trajectory_skill>