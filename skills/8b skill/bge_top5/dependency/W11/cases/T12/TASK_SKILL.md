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