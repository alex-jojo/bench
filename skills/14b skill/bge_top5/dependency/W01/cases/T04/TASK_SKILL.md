<trajectory_skill id="R01">


### Provisional Skill: Direct Treatment for Treated Core Output

**Observed Rule**:  
When the target is to produce `output:treat_core` and no prior processing exists (as indicated by empty `starting_stock`), applying the `treat_core` tool directly achieves the required output in one step. Inspection confirms availability, and submission via `finish_work_order` completes the task.

**Applicability**:  
This applies to work orders where the target is `output:treat_core` and no intermediate steps (e.g., `form_core`, `assemble_unit`) are required by the acceptance rules. The trajectory shows that `treat_core` can be executed without prerequisites in this specific case.

**Unresolved Cases**:  
- **Untested Possibility**: If `treat_core` required a prerequisite (e.g., `form_core` as input), this trajectory would not confirm its validity.  
- **Evidence-Ruled-Out Possibility**: The need for calibration (`calibrate_bench`) or joint operations (`shape_joint`, `activate_joint`) is excluded here, as they were not required for success in this instance.  

**Note**: A single example does not confirm universality. Alternative workflows (e.g., involving `form_core` → `treat_core`) remain plausible in other contexts.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Form Core Output When Treated Core Is Present

**Observed Rule**:  
If the target is to produce `output:form_core` and `output:treat_core` is already present in the starting stock, then running the `form_core` tool is required to generate the needed `output:form_core`. Inspection confirms availability after processing.

**Applicability**:  
- **Supported**: The trajectory confirms that `form_core` must be executed when `treat_core` is present but `form_core` is missing. This aligns with the goal of producing `output:form_core` and the tool's requirement to generate it.  
- **Unresolved**: Whether `treat_core` is a prerequisite for `form_core` (as implied by the starting stock) or if `form_core` could be generated independently in other contexts (e.g., if `treat_core` were not present). This case does not test scenarios where `treat_core` is absent.

**Untested Possibility vs. Ruled-Out Cases**:  
- **Untested**: Whether `form_core` could be produced without `treat_core` (e.g., if `treat_core` were not in starting stock).  
- **Ruled Out**: The trajectory confirms that `treat_core` alone is insufficient for submission; the target `output:form_core` must be explicitly generated via `form_core` processing.  

**Alternative Explanations**:  
The presence of `treat_core` in starting stock may indicate a prior step (e.g., `treat_core` was completed in a prior work order). However, the rules do not clarify whether `treat_core` is a dependency for `form_core` or merely coincidental in this case. Further evidence is needed to confirm dependencies beyond this instance.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Product-Luma Assembly Sequence

**Established Rules from Observations**  
- To produce a qualified `product-luma`, the sequence **form_core → activate_joint → shape_joint → assemble_unit** must be completed in order, followed by submission via `finish_work_order`.  
- The `treat_core` output was already present in the starting stock, but `form_core` was explicitly executed, suggesting it is a distinct prerequisite for the product.  
- The `assemble_unit` output is required for product acceptance, as it was the final step before submission.  

**Untested Possibilities**  
- Alternative sequences (e.g., reordering `activate_joint` and `shape_joint`) or skipping `form_core` (if `treat_core` alone sufficed) remain unverified.  
- Whether `calibrate_bench` or `tune_unit` could be substituted or omitted is unknown, as they were not used in this trajectory.  

**Evidence-Ruled-Out Cases**  
- Submitting before completing `assemble_unit` is invalid (the order ended only after `assemble_unit` was completed).  
- Reusing outputs from prior operations (e.g., `treat_core`) without explicitly executing required steps (e.g., `form_core`) does not guarantee success.  

**Caveats**  
- This sequence is provisional; a single example cannot confirm universal applicability.  
- Dependencies between `form_core`/`treat_core` and other steps require further validation.  

**Preserved Alternative Explanations**  
- The `treat_core` might have been a byproduct of `form_core`, but this is not confirmed.  
- Other tools (e.g., `package_unit`) might be interchangeable with `assemble_unit` in different contexts.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Assembly-Station Output Production

**Established Rules from Observations:**
- The `assemble_unit` tool requires **form_core** as a prerequisite, as it failed when `form_core` was not completed. The trajectory shows `treat_core` was executed without `form_core`, which likely invalidated subsequent steps.
- `form_core` must be completed **before** `treat_core` and `assemble_unit`, as its absence caused irreversible failure during assembly.

**Untested Possibilities:**
- Other prerequisites for `assemble_unit` (e.g., `calibrate_bench` or `shape_joint`) might also be required, but their necessity is not confirmed by this trajectory.
- The system may allow `treat_core` to proceed without `form_core`, though this led to downstream failure.

**Unresolved Cases:**
- The exact acceptance rules for `assemble_unit` are not fully specified. While `form_core` is critical, additional dependencies (e.g., `package_unit` or `tune_unit`) might exist but were not tested here.
- Alternative paths (e.g., reordering `form_core` before `treat_core`) remain unexplored.

**Actionable Insight:**
Always complete `form_core` **before** `treat_core` or `assemble_unit`. This trajectory confirms that missing `form_core` scrapps the workpiece, but other dependencies for `assemble_unit` remain uncertain.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Core-Assembly Workflow for Delivery**

**Established Rules from Observations**  
- The trajectory completed the following steps in sequence: `treat_core → form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit` before attempting delivery.  
- All outputs from these steps (`output:treat_core`, `output:form_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`) were confirmed as available, along with the pre-existing `output:activate_joint`.  
- Despite fulfilling these steps, the final `deliver` action was rejected, indicating that the set of completed outputs and operations did **not** meet the delivery acceptance criteria.  

**Untested Possibilities**  
- The delivery acceptance rule may require an additional output (e.g., `output:package_unit`) or a specific ordering of operations (e.g., packaging before tuning).  
- The `finish_work_order` tool might have been required instead of `deliver`, though the submission tool was explicitly set to `deliver` in the task context.  

**Evidence-Ruled-Out Cases**  
- The presence of all core-assembly and calibration outputs **alone** (without further steps) is insufficient for delivery acceptance.  
- Repeating or reordering the completed steps (e.g., reusing `treat_core`) would not resolve the rejection, as the workpiece is single-use and irreversible.  

**Alternative Explanations**  
- The missing `output:package_unit` may be a required component of the product, untested in this trajectory.  
- The `calibrate_bench` step might need to precede `assemble_unit` or `tune_unit` in a specific sequence, though this was not validated here.  

**Actionable Insight**  
To meet delivery criteria, confirm whether `package_unit` is a required output or if the sequence of operations must align with explicit acceptance rules (e.g., packaging after tuning). Test these hypotheses in future trajectories.
</trajectory_skill>