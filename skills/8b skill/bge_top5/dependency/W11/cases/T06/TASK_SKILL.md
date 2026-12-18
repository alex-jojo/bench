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