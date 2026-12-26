<trajectory_skill id="R05">


### Provisional Skill: Assembly-Station Output Production

**Supported Rules:**  
- To produce `output:assemble_unit`, the `form_core` operation must be completed first. This is evidenced by the trajectory where `form_core` was executed before `assemble_unit`, and `output:form_core` was available when `assemble_unit` was processed.  
- The `treat_core` output was already present in the starting stock, eliminating the need to process it explicitly.  

**Applicability:**  
- This rule applies when the target is `output:assemble_unit` and `treat_core` is pre-existing. The `form_core` step is mandatory to generate the required intermediate output for assembly.  

**Unresolved Cases:**  
- **Untested Possibilities:** Whether `calibrate_bench`, `shape_joint`, or other tools are prerequisites for `assemble_unit` in different configurations (not required here).  
- **Ruled Out:** `assemble_unit` cannot be completed without `form_core` in this instance, as attempting it without `form_core` would fail (per the irreversible failure rule).  

**Alternative Explanations Preserved:**  
- The trajectory does not confirm if `form_core` is universally required for `assemble_unit` across all scenarios (e.g., if `treat_core` were missing). This example only establishes a dependency under the given starting conditions.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Product-orion Assembly Workflow**

**Established Rules from Observations:**  
1. **Required Outputs for Product-orion:**  
   - `output:shape_joint` (joint-shaping station)  
   - `output:calibrate_bench` (fixture calibration)  
   - `output:tune_unit` (tuning station)  
   These three outputs were completed in sequence and submitted via `finish_work_order` to achieve successful product acceptance.  

2. **Submission Logic:**  
   - The `finish_work_order` tool is valid for product-orion targets when all required outputs are present.  
   - No intermediate inspection was needed; submission succeeded directly after completing the three steps.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:**  
  - Whether alternative sequences (e.g., `calibrate_bench` before `shape_joint`) or additional steps (e.g., `form_core`, `treat_core`) could also satisfy the product-orion acceptance rule.  
  - Whether partial reuse of starting_stock (e.g., skipping `shape_joint` if `output:activate_joint` sufficed) would work.  

- **Ruled Out:**  
  - Repeating a completed operation (e.g., re-running `shape_joint`) would not be valid, as it would scrap the workpiece (per common_instructions).  
  - Submitting before completing all three required outputs (`shape_joint`, `calibrate_bench`, `tune_unit`) is invalid, as the terminal outcome only succeeded after all were completed.  

**Preserved Alternatives:**  
- The acceptance rule for product-orion might require exactly these three outputs, but the instance does not confirm whether they are minimal or if other combinations (e.g., `assemble_unit` + `package_unit`) could also work.  
- The role of `output:activate_joint` in starting_stock remains untested as a potential substitute for `output:shape_joint`.  

**Applicability:**  
This skill applies to product-orion targets in this instance but cannot generalize to other product types or delivery orders without further evidence.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Product Delivery Workflow

**Supported Rules & Applicability**  
- **Required Outputs for Delivery**: The trajectory confirms that delivering a qualified product requires completing the following processing steps in any order (as independent operations are reorderable):  
  1. `shape_joint` (to generate `output:shape_joint`)  
  2. `assemble_unit` (to generate `output:assemble_unit`)  
  3. `calibrate_bench` (to generate `output:calibrate_bench`)  
  4. `tune_unit` (to generate `output:tune_unit`)  
  5. `package_unit` (to generate `output:package_unit`)  
  These outputs, combined with the pre-existing `output:treat_core` and `output:form_core` in starting_stock, satisfy the delivery acceptance rule.  

- **Submission Timing**: The `deliver` tool must be called **after** all required outputs are generated (as evidenced by the final step in the trajectory).  

**Unresolved Cases**  
- **Alternative Sequences**: The trajectory does not test whether subsets of these steps could be reordered or omitted (e.g., whether `calibrate_bench` is strictly required or if `tune_unit` could precede `package_unit`). The evidence only confirms that the specific sequence used was valid.  
- **Redundancy**: The pre-existing `output:treat_core` and `output:form_core` were not reprocessed, but it is unclear if reprocessing them would invalidate the delivery (no evidence rules this out).  

**Evidence-Ruled-Out Possibilities**  
- Missing any of the five dynamically generated outputs (`shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) **before** calling `deliver` would fail delivery (as the trajectory’s success depended on their completion).  
- Repeating a completed operation (e.g., re-running `shape_joint`) would scrap the workpiece, as per the "single-use processing" rule.  

**Preserved Explanations**  
- The delivery acceptance rule likely requires **all** outputs listed in the final `available_outputs` (excluding pre-existing ones) to be generated via processing.  
- The starting_stock’s `output:treat_core` and `output:form_core` were not regenerated, suggesting they are acceptable as-is for delivery.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Product Delivery Workflow

**Established Rules from Observations**  
- **Required Processing Sequence**: To deliver a qualified product, the trajectory confirms the necessity of completing the following steps in a logically ordered workflow:  
  1. **treat_core** (core treatment)  
  2. **shape_joint** (joint shaping)  
  3. **calibrate_bench** (fixture calibration)  
  4. **tune_unit** (unit tuning)  
  5. **form_core** (core forming)  
  6. **assemble_unit** (assembly)  
  7. **package_unit** (packaging)  
  8. **deliver** (final submission).  

- **Initial Stock Dependency**: The activated joint (`output:activate_joint`) was pre-existing in the starting stock, eliminating the need for `activate_joint` processing.  

- **Resource Management**: The trajectory used 7 work units (out of 24 available) and 8 calls, achieving optimal efficiency.  

**Untested Possibilities**  
- **Reordering Independence**: While the observed sequence worked, the instructions allow reordering of "independent legal operations." Alternative valid sequences (e.g., `calibrate_bench` before `treat_core`) are not ruled out by this evidence.  
- **Optional Steps**: No evidence confirms whether steps like `tune_unit` or `calibrate_bench` are strictly required or if their omission could be compensated by other processes.  

**Unresolved Cases**  
- **Acceptance Rules**: The exact acceptance criteria for `deliver` (e.g., whether all listed outputs in the trajectory are mandatory) are not explicitly defined in the public context.  
- **Single-Example Limitation**: This trajectory cannot establish universal rules (e.g., "always perform `treat_core` first")—only that this sequence succeeded in this instance.  

**Preserved Explanations**  
- The success of this workflow depends on completing all steps leading to `deliver`, but alternative paths may exist. Further testing is required to validate dependencies or redundancies.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Assembly-Station Output Production

**Supported Rules:**
- To produce `output:assemble_unit`, prerequisites likely include completing `form_core` and `treat_core` (as inferred from the failure to assemble_unit despite completing treat_core but missing form_core in available outputs).
- `assemble_unit` requires all outputs in its acceptance rule, which may include `form_core`, `treat_core`, and other untested dependencies.

**Applicability:**
- This rule applies when the workpiece lacks `form_core` (not present in starting_stock or generated in the trajectory) and attempts to assemble_unit fail due to missing prerequisites.
- Independent operations like `calibrate_bench`, `tune_unit`, and `shape_joint` can be performed in parallel but do not fulfill assembly-unit prerequisites.

**Unresolved Cases:**
- The exact acceptance rule for `assemble_unit` is not explicitly observed. While `treat_core` was completed, the missing `form_core` (not generated in the trajectory) likely caused the failure. Alternative explanations (e.g., missing `package_unit` or `activate_joint`) are ruled out by the observed starting_stock and available_outputs.
- A single example cannot confirm whether `form_core` is universally required for `assemble_unit` or if other configurations might bypass it.
</trajectory_skill>