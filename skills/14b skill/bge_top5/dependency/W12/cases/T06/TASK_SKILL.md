<trajectory_skill id="R01">


### Provisional Skill: Direct Core Treatment for Treated Core Output

**Observed Rule**:  
The `treat_core` operation directly produces the required `output:treat_core` when executed on the initial unprocessed stock. This was confirmed by the trajectory:  
1. Initial inspection showed no outputs.  
2. `treat_core` was applied, resulting in `output:treat_core` availability.  
3. Subsequent inspection confirmed the output, and submission succeeded.  

**Applicability**:  
This rule applies when the target is `output:treat_core` and the starting stock is unprocessed (no prior operations). The trajectory demonstrates that no intermediate steps (e.g., `form_core`) were required in this case.  

**Unresolved Cases**:  
- **Untested Possibility**: The `form_core` operation might be a prerequisite for `treat_core` (as implied by tool descriptions requiring inputs). However, this was not tested here, as the trajectory omitted `form_core` and still succeeded.  
- **Evidence-Ruled-Out Case**: Repeating `treat_core` or other operations after completion would scrap the workpiece, but this was not triggered here.  

**Alternative Explanations**:  
- The starting stock might already contain a formed core (contrary to the "no processing performed" note), allowing `treat_core` to proceed directly.  
- The `form_core` step might be optional in this specific instance, though this contradicts general tool dependencies.  

**Preserved Dependencies**:  
- `treat_core` is sufficient for the target `output:treat_core` under these conditions.  
- Independent operations (e.g., `inspect`, `finish_work_order`) were used appropriately to confirm progress and submit.  

**Future Guidance**:  
Test whether `form_core` is a hidden prerequisite by attempting to run `treat_core` on a stock that explicitly lacks a formed core. Confirm if the operation fails or if the system implicitly assumes prior formation.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Form Core Output Production

**Supported Rule**:  
To produce the *formed core output* (`output:form_core`), execute the `form_core` processing step. This is confirmed by the trajectory where the target required `output:form_core`, and running `form_core` directly generated the needed output after inspection validated its availability.

**Applicability**:  
- **Observed Conditions**: The starting stock included `output:treat_core`, but the target required `output:form_core`. The `form_core` tool was executed successfully, producing the required output.  
- **Resource Context**: The operation consumed 1 work unit and succeeded without requiring prior steps (e.g., `treat_core` was not a prerequisite for `form_core` in this case).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `form_core` be skipped if `output:form_core` was already present in starting_stock? (Not addressed here; this instance assumes it was absent.)  
- **Alternative Pathways**: Are there scenarios where `form_core` is unnecessary (e.g., if the target were a derivative product requiring `form_core` as input)? The evidence does not rule this out.  

**Constraints**:  
- A single example (this trajectory) does not establish that `form_core` is *always* required for `output:form_core` or that it is *never* redundant.  
- The presence of `output:treat_core` in starting_stock may or may not relate to dependencies for other targets (not tested here).  

**Preserved Explanations**:  
- The trajectory does not confirm whether `form_core` depends on other steps (e.g., `treat_core` or calibration).  
- The success of `finish_work_order` after `form_core` confirms the acceptance rule for this target but does not validate broader dependencies.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Shaped Joint Production

**Supported Rule**:  
When the *activated joint output* is available in the starting stock, applying the `shape_joint` tool directly produces the *shaped joint output* required for the work order. This sequence satisfies the target without requiring additional prerequisites or intermediate steps.

**Applicability**:  
- **Inputs**: The *activated joint output* must be present (as stated in `starting_stock`).  
- **Processing**: Use `shape_joint` to transform the activated joint into the shaped joint output.  
- **Submission**: Use `finish_work_order` to submit the shaped joint output once it is available.  

**Observations from Trajectory**:  
1. The starting stock included the *activated joint output* (`output:activate_joint`).  
2. Running `shape_joint` added the *shaped joint output* (`output:shape_joint`) to available outputs.  
3. Inspection confirmed the successful completion of `shape_joint`.  
4. Submission via `finish_work_order` was valid, as the target output was met.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether other tools (e.g., `activate_joint`, `treat_core`) could indirectly influence the shaped joint output. The trajectory does not explore these paths.  
- **Ruled Out**: No evidence suggests that the *calibrated fixture output* (`output:calibrate_bench`) or *formed core output* (`output:form_core`) are prerequisites for `shape_joint` in this case.  

**Unresolved Cases**:  
- The trajectory does not confirm whether `shape_joint` requires the *activated joint output* as an explicit input (only that it was present). Alternative explanations (e.g., implicit dependencies) remain plausible but unverified.  

**Preserved Alternatives**:  
- If the *activated joint output* were missing, steps like `activate_joint` might be required. However, this case assumes it was already available.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Product-Orion Assembly Sequence  
**Observed Conditions & Required Outputs**  
The trajectory establishes that to produce a qualified `product-orion`, the following outputs must be completed in sequence:  
1. **`form_core`** (core-forming station)  
2. **`assemble_unit`** (assembly station)  
3. **`activate_joint`** (joint-activation station)  
4. **`shape_joint`** (joint-shaping station)  
5. **`calibrate_bench`** (fixture calibration)  
6. **`tune_unit`** (tuning station)  

**Submission** via `finish_work_order` succeeds only after all six outputs are available, as confirmed by the terminal `task_success` and `correct_submission` flags.  

**Unresolved Cases**  
- **Untested Possibilities**: Alternative sequences (e.g., reordering `calibrate_bench` earlier) or omitting steps (e.g., if `treat_core` alone sufficed for `form_core`) are not ruled out by this single example.  
- **Evidence-Ruled-Out Cases**: Repeating a completed operation (e.g., re-running `form_core`) is invalid, as per the "processing is single-use" rule.  

**Constraints**  
- Starting stock includes `output:treat_core` but still requires `form_core` (suggesting distinct prerequisites for core-forming vs. treatment).  
- All steps consume 1 work unit; total 6 units spent here, leaving 18 unused.  

**Preserved Alternatives**  
The acceptance rules for `product-orion` are not explicitly defined in the context, so other valid paths (e.g., using `deliver` instead of `finish_work_order`) remain hypothetical.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Forming the Core Requires Pre-Treatment

**Supported Rule:**  
To successfully produce the `output:form_core`, the `output:treat_core` must be completed first. The trajectory shows that attempting `form_core` without prior `treat_core` processing resulted in a permanent workpiece failure (`candidate_void`). This establishes that `treat_core` is a required prerequisite for `form_core`.

**Applicability:**  
This rule applies when the target is `output:form_core` and the starting stock does not include `output:treat_core`. The observed failure in the trajectory confirms that omitting `treat_core` invalidates the `form_core` operation.

**Unresolved Cases:**  
- The exact input dependencies of `form_core` are not explicitly documented in the tool descriptions. While `treat_core` is inferred as a prerequisite here, alternative dependencies (e.g., `shape_joint` or `calibrate_bench`) cannot be ruled out without further evidence.  
- The trajectory does not test whether `form_core` could succeed if `treat_core` were completed before it.  

**Alternative Explanations Preserved:**  
- The failure might stem from missing resources (e.g., insufficient work units) or an incorrect sequence of operations unrelated to `treat_core`. However, the observed error message (`missing_processing_prerequisite`) directly implicates a missing input, making `treat_core` the most likely candidate.  

**Actionable Insight:**  
For future tasks targeting `output:form_core`, prioritize completing `treat_core` before attempting `form_core`. Reuse existing outputs (e.g., `output:activate_joint` from starting stock) to minimize redundant processing.
</trajectory_skill>