<trajectory_skill id="R01">


### Provisional Skill: Direct Core Treatment for Treated Core Output

**Observed Rule**:  
The `treat_core` operation, when executed on the initial stock (with no prior processing), directly produces the required `output:treat_core` and satisfies the work order target. This was confirmed by the successful submission after `treat_core` completion, with no other operations required.

**Applicability**:  
- **Supported**: In this instance, `treat_core` is sufficient to meet the target, as no other outputs or prerequisites were needed. The starting stock had no prior processing, and `treat_core` required no listed inputs.  
- **Untested Possibilities**: Whether `treat_core` might require intermediate steps (e.g., `form_core`) in other scenarios remains untested here. The tool’s description does not explicitly state input dependencies, but this does not rule out potential hidden prerequisites.  
- **Evidence-Ruled-Out**: The trajectory confirms that operations like `form_core`, `assemble_unit`, or `package_unit` were unnecessary for this specific target. Repeating `treat_core` would scrap the workpiece, as per the single-use processing rule.

**Unresolved Cases**:  
- Whether `treat_core` implicitly depends on prior steps (e.g., `form_core`) in other contexts is not confirmed by this data.  
- The absence of `form_core` in this case does not prove it is never required for `treat_core`—only that it was not needed here.  

**Preserved Alternatives**:  
- The possibility that `treat_core` might require calibration (`calibrate_bench`) or joint operations (`shape_joint`, `activate_joint`) in other configurations is not excluded.  
- The work order’s success here does not preclude scenarios where `treat_core` fails or requires additional steps.  

**Conclusion**:  
Directly applying `treat_core` to the initial stock meets the target. However, this does not establish a universal rule; dependencies may vary across instances.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Assembly-Station Output Production

**Supported Rules & Observations:**  
- **Required Output:** `output:assemble_unit` is the target.  
- **Observed Dependencies:** In this instance, `assemble_unit` was successfully executed **after** completing `treat_core`, `form_core`, and `shape_joint`, with `output:activate_joint` already present in the starting stock.  
- **Resource Usage:** Each processing step (treat_core, form_core, shape_joint, assemble_unit) consumed 1 work unit, totaling 4 units spent.  

**Applicability:**  
- The sequence `treat_core → form_core → shape_joint → assemble_unit` worked here, but the order of independent operations (e.g., `treat_core` and `shape_joint`) may be flexible.  
- `output:activate_joint` was a prerequisite (already present), but no evidence confirms it is strictly required for `assemble_unit` in all cases.  

**Unresolved Cases:**  
- **Untested Possibilities:** Could `assemble_unit` be executed without `treat_core` or `form_core`? Are other sequences (e.g., `shape_joint → treat_core`) valid?  
- **Ruled Out:** Repeating a completed operation (e.g., re-running `treat_core`) would scrap the workpiece, as observed in the rules.  

**Alternative Explanations:**  
- The success here may depend on unobserved dependencies (e.g., `treat_core` modifying a shared resource).  
- The presence of `output:activate_joint` in starting_stock may have bypassed a potential prerequisite for `assemble_unit`.  

**Action Plan:**  
To produce `output:assemble_unit`, process `treat_core`, `form_core`, and `shape_joint` (order TBD) if not already present, then execute `assemble_unit`. Inspect available outputs to confirm prerequisites before submission.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Tuning-Station Output Production

**Established Rules from Observations:**  
- The target `output:tune_unit` requires completing **shape_joint**, **assemble_unit**, **calibrate_bench**, and **tune_unit** in sequence, building on the pre-existing `output:activate_joint`, `output:form_core`, and `output:treat_core` in starting stock.  
- All intermediate steps (`shape_joint`, `assemble_unit`, `calibrate_bench`) are independent of one another but must precede `tune_unit` to satisfy its implicit input dependencies (inferred from successful execution order).  
- Submission via `finish_work_order` is valid once `output:tune_unit` is available.  

**Untested Possibilities:**  
- Whether `calibrate_bench` could be skipped if its output is not strictly required by downstream steps (not ruled out by this trajectory).  
- Whether reordering steps (e.g., `calibrate_bench` before `shape_joint`) would still succeed (not tested here).  

**Unruled-Out Cases:**  
- The necessity of `assemble_unit` and `calibrate_bench` for `tune_unit` is confirmed here, but their role in broader workflows remains untested.  
- Alternative paths leveraging pre-existing stock (e.g., skipping steps with redundant outputs) are not invalidated by this data.  

**Preserved Explanations:**  
- The sequence reflects a valid path for this instance but does not generalize to all cases (e.g., input dependencies may vary in other scenarios).  
- The success of this trajectory does not confirm that other sequences are invalid, only that this one works under the observed conditions.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Tuning-Station Output Production

**Supported Rules:**
- **Prerequisite Dependency:** The `tune_unit` operation requires prior completion of the `assemble_unit` process. This is inferred from the failure at step 4, where `tune_unit` was attempted without `assemble_unit` in available_outputs, leading to irreversible scrapping due to `missing_processing_prerequisite`.
- **Resource Conservation:** The trajectory used 4 calls but failed due to incomplete prerequisites, underscoring the need to prioritize required operations (e.g., `assemble_unit`) before `tune_unit` to avoid scrapping.

**Applicability:**
- **Mandatory Sequence:** To produce `output:tune_unit`, first complete `assemble_unit` (or confirm its availability via `starting_stock`). The observed failure confirms that `tune_unit` cannot be executed without this input.
- **Independent Operations:** Steps like `shape_joint`, `calibrate_bench`, and `form_core` are independent and can be reordered, but they do not satisfy `tune_unit`'s prerequisites.

**Unresolved Cases:**
- **Alternative Prerequisites:** The evidence does not confirm whether other outputs (e.g., `package_unit`, `treat_core`) could satisfy `tune_unit`'s requirements. The system’s fixed acceptance rules for `tune_unit` remain unspecified.
- **Recovery Path:** It is unclear if scrapping could be avoided by reordering steps (e.g., completing `assemble_unit` first) or if the workpiece is irrecoverably invalidated once `tune_unit` fails.

**Observations:**
- The trajectory confirms that `tune_unit` cannot be executed without `assemble_unit` in available_outputs. However, the exact acceptance rules for `tune_unit` are not fully observed, leaving room for alternative dependencies.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Tuning-Station Output Dependency**

**Observed Conditions:**  
The trajectory shows that executing `form_core`, `activate_joint`, `shape_joint`, and `assemble_unit` (steps 1–4) did not satisfy the prerequisite for `tune_unit` (step 5). The failure (`candidate_void`) indicates that the `tune_unit` operation required an unmet dependency, despite the availability of `output:assemble_unit` and other intermediate outputs.  

**Supported Rules:**  
- To produce `output:tune_unit`, steps beyond `assemble_unit` are required.  
- The failure rules out the possibility that `assemble_unit` alone suffices for `tune_unit`.  

**Untested Possibilities:**  
- A missing prerequisite could involve an unexecuted step (e.g., `package_unit`, `calibrate_bench`, or `treat_core` refinement).  
- Alternative sequences (e.g., reordering operations or adding intermediate processing) might resolve the dependency.  

**Unresolved Cases:**  
- The exact prerequisite for `tune_unit` is not specified in the tools or trajectory.  
- The starting_stock included `output:treat_core`, but its role in the dependency chain remains unverified.  

**Preserved Explanations:**  
The failure does not confirm whether `tune_unit` requires additional processing, resource allocation, or a different order of operations. Further testing is needed to isolate the missing condition.
</trajectory_skill>