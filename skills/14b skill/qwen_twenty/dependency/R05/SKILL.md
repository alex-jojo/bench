<trajectory_skill id="R01">


### Provisional Skill: Expand Account Group for Materialized Source Accounts

**Supported Rule**:  
If the required output is `account_expanded` (as in this case for "Account handoff"), **expanding the account group** via the `expand_account` tool is sufficient to materialize source account codes on the worksheet. This action directly produces the needed output without requiring prior mapping or aggregation.

**Applicability**:  
- **Observations**: The trajectory confirms that `expand_account` alone achieved the target state (`account_expanded`), enabling successful publication.  
- **Resource Efficiency**: This approach used 2 calls (inspect + expand_account) but the actual episode used 4 calls, indicating potential for optimization by skipping redundant inspections.  

**Unresolved Cases**:  
- **Untested Possibilities**: Could `load_dictionary` or `index_accounts` also enable `account_expanded`? (Not ruled out here, as this trajectory did not test them.)  
- **Dependencies**: No evidence here about whether `expand_account` requires prerequisites like `dictionary_attached` or `account_index` (assumed not needed in this case).  

**Caveats**:  
- A single example cannot confirm that `expand_account` is universally sufficient for `account_expanded`—other workflows might require additional steps.  
- The `inspect` step before `expand_account` was redundant in this case but may be useful in other contexts to confirm unmet prerequisites.  

**Trajectory Reference**:  
- **ID**: R01  
- **Key Observation**: `expand_account` produced `account_expanded` directly, satisfying the work order's required output.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Period Expansion for Key Materialization

**Supported Rules:**
- **When the required output is `period_expanded`, directly apply `expand_period`** to materialize the period key on the worksheet. This action was sufficient to meet the deliverable in trajectory `R02`, as confirmed by the accepted publication after step 3.

**Applicability:**
- This rule applies when the target task explicitly requires `period_expanded` and no prior dependencies (e.g., `account_expanded`) are mandated by the work order. In `R02`, the agent achieved success by expanding the period group directly, despite also expanding the account group (which was not required).

**Unresolved Cases:**
- **Untested Possibility:** Whether `expand_account` or other operations (e.g., `map_lines`, `aggregate`) could be omitted or reordered without affecting the outcome. The evidence does not rule out that `expand_account` was unnecessary in this case, but it also does not confirm whether it could be safely skipped in similar scenarios.
- **Alternative Explanation:** The agent may have followed a heuristic to expand all exposed groups (account, period) by default, but the trajectory shows this was not required for success. Future tasks should verify if such steps are redundant or context-dependent.

**Observations from R02:**
- `expand_period` produced `period_expanded`, which fulfilled the work order's target.
- The `expand_account` step did not contribute to the required output but did not void the candidate, suggesting it was harmless but unnecessary here.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Expand Store Group to Materialize Store Key**

**Supported Rule**:  
When the required deliverable is `store_expanded` (as in this task), the necessary step is to apply the `expand_store` tool. This action produces the `store_expanded` output, which satisfies the target of materializing the store key on the worksheet. The trajectory confirms this via successful execution of `expand_store` followed by `publish`.

**Applicability**:  
This rule applies when the target explicitly requires `store_expanded` and no prior expansions or dependencies (e.g., `source_rows`) are already present. In this case, `expand_store` was the final expansion needed before publication.

**Unresolved Cases**:  
- **Untested Possibilities**: Could `store_expanded` be achieved through alternative methods (e.g., combining `map_lines` with `aggregate`)? The evidence does not rule this out, but the toolset defines `expand_store` as the sole producer of `store_expanded`.  
- **Ruled-Out Cases**: The trajectory confirms that `expand_account` and `expand_period` alone are insufficient to meet the deliverable, as they do not produce `store_expanded`.  

**Caveats**:  
This skill is provisional and derived from a single trajectory (R03). While the evidence supports `expand_store` as a necessary step here, other scenarios might require different sequences or dependencies (e.g., if `source_rows` were missing). Always verify prerequisites and tool outputs in new contexts.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule**:  
When the required output is `dictionary_attached` and the worksheet already contains `account_index` (as in starting_stock), applying `load_dictionary` directly fulfills the deliverable. This is evidenced by trajectory **R04**, where `load_dictionary` produced `dictionary_attached` in 1 call, enabling successful publication.

**Applicability**:  
This rule applies to tasks where the target is to attach an account dictionary and the `account_index` is preloaded. The trajectory confirms that no prior expansions (e.g., `expand_account`, `expand_store`) or mappings (`map_lines`) were needed for this specific handoff.

**Unresolved Cases**:  
- **Untested Possibilities**: Other workflows (e.g., using `index_accounts` first or expanding groups) might also achieve `dictionary_attached` in different contexts. These remain untested here.  
- **Ruled Out**: The evidence excludes the need for `map_lines` or `aggregate` in this task, as their outputs (`mapped_rows`, `store_totals`) were not required for publication.  

**Alternative Explanations**:  
A single example cannot confirm `load_dictionary` is universally required for dictionary attachment. Other tasks might necessitate additional steps (e.g., expanding groups first). However, in this instance, **R04** establishes `load_dictionary` as a valid, minimal-path solution when prerequisites are met.  

**Cited Trajectory**: R04 (steps 2–4).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: `map_lines` Dependency Chain

**Supported Rule**:  
To produce `mapped_rows` (the required output for "reporting-line detail"), the sequence **load_dictionary → expand_store → map_lines** is necessary.  

**Applicability**:  
- **load_dictionary** attaches the account dictionary, enabling account-to-line mapping.  
- **expand_store** exposes `source_rows`, a prerequisite for `map_lines`.  
- **map_lines** directly generates `mapped_rows`, fulfilling the deliverable.  

**Observations from R05**:  
- `load_dictionary` (step 1) provided `dictionary_attached`, enabling subsequent mapping.  
- `expand_store` (step 2) unlocked `source_rows`, required for `map_lines`.  
- `map_lines` (step 3) produced `mapped_rows`, allowing successful publication.  

**Untested Possibilities**:  
- Could `expand_store` precede `load_dictionary`? The trajectory does not test this.  
- Is `account_index` (already in starting_stock) redundant here? Not ruled out.  

**Unresolved Cases**:  
- No evidence confirms whether `index_accounts` is ever required for `map_lines`.  
- Alternative paths (e.g., reordering expansions) remain unvalidated.  

**Conclusion**:  
This sequence achieves the deliverable with minimal calls, but single-example validation preserves ambiguity.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Index Accounts, Attach Dictionary, Map Lines, Publish**

**Supported Rules**  
- **Required Sequence**: To deliver `mapped_rows` (reporting-line detail), the steps `index_accounts` → `load_dictionary` → `map_lines` → `publish` are necessary and sufficient when starting from `source_rows` and prerequisite outputs (`account_expanded`, etc.).  
- **Prerequisite Dependency**: `map_lines` requires both `account_index` (from `index_accounts`) and `dictionary_attached` (from `load_dictionary`).  
- **Publication Trigger**: `publish` succeeds only when `mapped_rows` is present and all prior steps are completed without voiding the candidate.  

**Applicability**  
- **Trajectory ID**: R06 confirms this sequence with 4 calls (optimal).  
- **Observations**: `index_accounts` and `load_dictionary` enable `map_lines`, which generates the required `mapped_rows`.  

**Unresolved Cases**  
- **Untested Possibilities**:  
  - Could `load_dictionary` be skipped if the workbook already contains the dictionary?  
  - Could `map_lines` be reordered with `aggregate` or expansions?  
- **Ruled Out by Evidence**:  
  - Skipping `index_accounts` or `load_dictionary` would fail `map_lines` (prerequisite missing).  
  - Publishing before `mapped_rows` is generated would fail.  

**Alternative Explanations**  
- The dictionary might not be strictly necessary if `account_index` alone suffices for mapping, but this case depends on the dictionary.  
- Other tool orders (e.g., expanding groups first) might be valid but were not tested here.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Instance R07

**Supported Rule**:  
When the worksheet lacks `dictionary_attached`, `mapped_rows`, and `store_totals`, the sequence **load_dictionary → map_lines → aggregate → publish** completes the deliverable with minimal calls. This path was validated in trajectory R07, where all operations succeeded, and publication was accepted.

**Applicability**:  
- **Required Conditions**:  
  - Starting stock must include `source_rows`, `account_index`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  
  - No prior use of `index_accounts`, `expand_*`, or `inspect` steps (as these were not needed here).  

- **Unresolved Cases**:  
  - **Untested Possibilities**:  
    - Could `index_accounts` or `expand_*` steps be substituted if starting stock is incomplete?  
    - Might reordering steps (e.g., `inspect` before `load_dictionary`) yield equivalent results?  
    - Could `map_lines` succeed without `dictionary_attached` if the dictionary is implicitly available?  
  - **Evidence-Ruled-Out Cases**:  
    - Applying `aggregate` before `map_lines` would fail, as `mapped_rows` is a prerequisite for aggregation (trajectory R07’s success depends on this dependency).  
    - Reusing `store_totals` from prior steps would void the candidate (trajectory R07’s steps were single-use and irreversible).  

**Preserved Alternatives**:  
- If starting stock lacks expanded groups, `expand_store`, `expand_period`, or `expand_account` might be required.  
- If `account_index` is missing, `index_accounts` could be necessary before `map_lines`.  

**Observations from R07**:  
- `load_dictionary` attaches the dictionary, enabling `map_lines` to assign reporting lines.  
- `aggregate` produces `store_totals`, fulfilling the deliverable’s requirement for "one signed total per period, store, and reporting line."  
- No resource exhaustion occurred (work_units remained at 4 after publication).  

**Limitations**:  
This rule applies only to cases where starting stock includes all prerequisites. Other configurations may require different steps.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expand Account, Period, and Store Groups to Generate Source Rows

**Supported Rule**:  
Expanding the account, period, and store groups in sequence (via `expand_account`, `expand_period`, `expand_store`) generates the required `source_rows` output, enabling publication without additional processing steps. This was confirmed in trajectory **R08**, where these expansions produced `source_rows` directly, allowing immediate publication.

**Applicability**:  
This rule applies when the deliverable requires `source_rows` with period, store, source account, and signed amount details. The trajectory shows that expanding these groups unlocks the necessary data structure for the worksheet to meet the target.

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_store` alone suffice if the worksheet already contains period and account data? (Not tested here.)  
- **Evidence-Ruled-Out**: Use of `map_lines` or `aggregate` is unnecessary in this case, as `source_rows` were available post-expansion without mapping or aggregation.  

**Observations from R08**:  
- After `expand_store`, `source_rows` appeared in `available_outputs`, fulfilling the deliverable.  
- Publication succeeded without invoking `map_lines` or `aggregate`, confirming that expansion alone met requirements.  

**Limitation**:  
A single example cannot establish an "always" rule. Alternative explanations (e.g., pre-existing data in `base_worksheet`) remain possible but unverified.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Account Index Generation Workflow

**Supported Rule:**  
To deliver the `account_index` output, **expand_store** must first be applied to generate `source_rows`, followed by **index_accounts**. This sequence is supported by trajectory **R09**, where `expand_store` (step 2) provided `source_rows`, enabling **index_accounts** (step 3) to produce the required `account_index`. The observation confirms that `source_rows` was a prerequisite for `index_accounts` in this case.

**Applicability:**  
This rule applies when `account_expanded` is already present (as in the starting stock of R09) and `source_rows` is missing. The workflow assumes `account_expanded` is available, as it was in the initial state of the work order.

**Unresolved Cases:**  
- **Untested Possibility:** Could `source_rows` be obtained via methods other than `expand_store`? (e.g., a supplier-provided batch or prior processing step).  
- **Evidence-Ruled-Out Case:** The trajectory confirms that **index_accounts** cannot be applied without `source_rows` (as attempting it before step 2 would have failed).  

**Alternative Explanations Preserved:**  
Other pathways to `source_rows` (e.g., pre-existing worksheet data) are not excluded by this evidence. The rule is provisional and context-dependent on the initial availability of `account_expanded`.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**When the required output is `mapped_rows`, perform `expand_period`, `load_dictionary`, `expand_store`, and `map_lines` in sequence.**  

#### Observations from Trajectory R10:  
- The successful delivery of `mapped_rows` required:  
  1. Expanding the period (`expand_period`) to unlock period-specific data.  
  2. Attaching the account dictionary (`load_dictionary`) to map accounts correctly.  
  3. Expanding the store group (`expand_store`) to access source rows.  
  4. Applying `map_lines` to assign reporting lines to postings.  
- The initial `starting_stock` included `account_expanded` and `account_index`, bypassing the need for `index_accounts` or `aggregate` in this case.  

#### Untested Possibilities vs. Ruled-Out Cases:  
- **Untested**: Whether `expand_store` and `expand_period` could be reordered (e.g., expanding the store first) if their prerequisites are met.  
- **Ruled Out**: The need for `index_accounts` or `aggregate` here, as they were unused and the deliverable was achieved without them.  

#### Limitations:  
This sequence is valid for this instance but does not guarantee universal applicability. Other workflows may require `index_accounts` or `aggregate` depending on missing prerequisites or deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Expanding Period Groups Requires Outermost Group Precondition**

**Supported Rule**:  
Attempting to expand a period group (`expand_period`) fails if it is not the outermost remaining group on the worksheet. This is inferred from the irreversible failure in step 4 of trajectory R11, where `expand_period` was called but resulted in `candidate_void` with no further operations allowed. The available outputs at that step included only `base_worksheet`, `account_index`, and `dictionary_attached`, suggesting no prior expansion had unlocked the period group.

**Applicability**:  
This rule applies when the worksheet's structure requires hierarchical expansion (e.g., store → account → period). The failure in R11 indicates that `expand_period` cannot be applied until outer groups (e.g., `expand_store` or `expand_account`) are first processed, even if the period group is explicitly required in the work order.

**Unresolved Cases**:  
- **Untested Possibility**: If `expand_store` or `expand_account` had been called before `expand_period`, the period expansion might have succeeded. This remains untested in R11, as the trajectory directly attempted `expand_period` without prior expansions.  
- **Evidence-Ruled-Out Case**: The direct application of `expand_period` without prerequisites is invalid, as confirmed by the irreversible failure in R11.  

**Alternative Explanations**:  
The failure could also stem from missing prerequisites like `source_rows` or `mapped_rows`, but these are not explicitly linked to period expansion in the tool descriptions. The skill focuses on the observed dependency between group expansion order and the irreversibility of the failure.  

**Trajectory Reference**:  
- **R11**: `expand_period` failed irreversibly after indexing and dictionary loading, indicating outermost-group dependencies.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Prerequisites

**Supported Rule**:  
To attach the account dictionary (`dictionary_attached`), the `index_accounts` operation must be completed first to generate the `account_index` prerequisite. This is inferred from the failure of the `load_dictionary` action in trajectory **R12**, which voided the candidate despite being called after `expand_store`. The absence of `account_index` in the available outputs (initially missing) suggests that `index_accounts` was never executed, violating the implicit dependency chain:  
`index_accounts` → `load_dictionary` → `dictionary_attached`.

**Applicability**:  
This rule applies when the target deliverable requires `dictionary_attached` and the starting stock lacks `account_index`. The trajectory confirms that skipping `index_accounts` leads to irreversible failure when invoking `load_dictionary`.

**Unresolved Cases**:  
- Whether `load_dictionary` could succeed if `index_accounts` is run *after* `load_dictionary` (though this contradicts typical dependency logic).  
- Whether the `account_expanded` in starting_stock could substitute for `account_index` (not observed here).  

**Observations Cited**:  
- Trajectory **R12** failed at step 4 (`load_dictionary`) with `candidate_void`, despite `account_expanded` being present.  
- `account_index` was initially missing and never generated.  

**Alternative Explanation**:  
The system might allow `load_dictionary` to proceed without `account_index` if the dictionary is pre-attached in the base worksheet. However, the failure in R12 rules out this possibility for this instance.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Store Expansion Prerequisites

**Supported Rules**  
- To achieve `store_expanded`, **expanding the store group** (`expand_store`) must be preceded by **resolving dependencies** not explicitly tested in this trajectory.  
- The failure of `expand_store` in **trajectory R13** (step 4) confirms that **direct expansion of the store group is invalid** in this state, ruling out the possibility of completing the task without prerequisite steps.  

**Applicability**  
- The required output `store_expanded` depends on **untested prerequisites**, such as:  
  - Expanding the period group (`expand_period`) first (not attempted here).  
  - Mapping lines (`map_lines`) to prepare source data (not confirmed).  
  - Loading a dictionary (`load_dictionary`) to resolve account keys (not tested).  

**Unresolved Cases**  
- **Untested possibility**: `expand_store` might succeed if `expand_period` or `map_lines` is executed first (not validated in this trajectory).  
- **Ruled out**: Direct use of `expand_store` without prior steps (as shown by the voided candidate in R13).  

**Observations**  
- Trajectory R13: `expand_store` failed (voided candidate), confirming that **store expansion cannot be completed without resolving dependencies**.  
- The `account_expanded` output was successfully generated, but this alone did not enable `store_expanded`.  

**Alternative Explanations**  
- The missing `period_expanded` or unresolved `source_rows` might block `expand_store`.  
- The `account_index` (present in starting_stock) may require further processing (e.g., `load_dictionary`) before store expansion.  

**Actionable Insight**  
Future tasks requiring `store_expanded` should **test prerequisite steps** (e.g., `expand_period`, `map_lines`) before attempting `expand_store`.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: **Avoid Reapplying Operations with Preexisting Outputs**

**Supported Rules and Observations:**  
- **Observation (R14):** Attempting `index_accounts` after `account_index` was already in `starting_stock` voided the candidate. This confirms that **reapplying an operation whose output is already present (via starting_stock or prior steps) is invalid** and ends the order.  
- **Applicability:** Always check `available_outputs` before invoking a tool. If the tool’s output is already present, skip it to avoid voiding the candidate.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Using `index_accounts` when `account_index` is preloaded (as in R14).  
- **Untested:** Whether expanding other groups (e.g., `expand_store`, `expand_period`) or using `map_lines` could generate `source_rows` (the required output). The trajectory did not attempt these steps, so their efficacy remains unproven.  

**Alternative Explanations:**  
- The `source_rows` requirement might depend on unexpanded groups or unmapped data. However, since `map_lines` (which produces `mapped_rows`) was never invoked, it is unclear if this would resolve the missing `source_rows`.  

**Actionable Insight:**  
Prioritize expanding groups (`expand_account`, `expand_store`, `expand_period`) and mapping lines (`map_lines`) to generate intermediate outputs before attempting aggregation or publication. Always verify `available_outputs` to avoid redundant operations.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Prerequisite Validation for Mapping Operations

**Supported Rule**:  
The `map_lines` tool requires the presence of `source_rows` in available outputs to execute successfully. Attempting `map_lines` without this prerequisite voids the candidate and ends the order.  

**Applicability**:  
Observed in trajectory **R15** (step 4): The agent attempted `map_lines` when `source_rows` was explicitly listed as a missing output in the initial state. This triggered an irreversible failure (`candidate_void`), confirming that `source_rows` is a mandatory prerequisite for `map_lines`.  

**Untested Possibility**:  
Whether `expand_store` (which produces `store_expanded`) could implicitly generate or expose `source_rows` as part of its output. This remains unverified, as the trajectory did not attempt `expand_store` before `map_lines`.  

**Unresolved Case**:  
The trajectory does not confirm if other expansions (e.g., `expand_account`, `expand_period`) could also generate `source_rows` or if `source_rows` is strictly dependent on `expand_store`. Alternative explanations for `source_rows` availability are preserved.  

**Observation Context**:  
- Initial missing outputs included `source_rows` (trajectory R15, initial state).  
- `map_lines` failure in step 4 directly correlates with the absence of `source_rows`.  
- No alternative steps (e.g., `expand_store`) were executed to resolve this dependency.  

**Conclusion**:  
Always verify the presence of `source_rows` before invoking `map_lines`. If absent, prioritize expansions that might expose it (e.g., `expand_store`), though this remains untested in this case.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Dictionary Attachment Before Indexing**

**Supported Rules:**
- **Observation:** In trajectory R16, the `index_accounts` operation was executed before `load_dictionary`, resulting in a `candidate_void` during `map_lines`. This suggests that `load_dictionary` (attaching the account dictionary) may be a prerequisite for `index_accounts` to produce a valid `account_index` required for subsequent mapping.
- **Applicability:** The failure during `map_lines` (step 4) occurred after `index_accounts` (step 3) was completed, indicating a potential dependency chain: `load_dictionary` → `index_accounts` → `map_lines` → `aggregate`. The absence of `dictionary_attached` in available outputs at step 3 implies the dictionary was not loaded before indexing, which may have invalidated the `account_index` or its use in mapping.
- **Untested Possibility:** The system may allow `index_accounts` without `load_dictionary`, but this case shows it can lead to failure in downstream steps. The evidence does not rule out alternative dependencies (e.g., `index_accounts` might not strictly require `load_dictionary` if the dictionary is implicitly available).

**Unresolved Cases:**
- A single trajectory cannot confirm whether `load_dictionary` is universally required before `index_accounts`. Alternative explanations (e.g., the dictionary was already implicitly attached) remain plausible.
- The exact prerequisites for `map_lines` are unclear. While `source_rows` and `account_index` were present, the failure suggests a missing dependency (e.g., a valid `account_index` requiring `dictionary_attached`).

**Key Takeaway:**  
To avoid voiding the candidate, prioritize attaching the dictionary (`load_dictionary`) before indexing accounts (`index_accounts`). This ensures downstream operations like `map_lines` and `aggregate` have valid prerequisites. However, this rule is provisional and requires further testing to confirm universality.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Mapping Precedence and Prerequisite Validation

**Supported Rules:**
- **Load dictionary before mapping:** The trajectory shows that `load_dictionary` must be completed before `map_lines` can be applied, as the dictionary is required for assigning reporting lines to accounts. This is inferred from the successful `load_dictionary` step (Step 2) preceding the failed `aggregate` attempt (Step 4), which likely required mapped data.
- **Map before aggregate:** Aggregation (`aggregate`) requires `mapped_rows` as input (since aggregation replaces `mapped_rows` with `store_totals`). The failure in Step 4 (voiding the candidate) confirms that `aggregate` cannot be applied without first generating `mapped_rows` via `map_lines`.

**Applicability:**
- This skill applies when the deliverable requires `mapped_rows` (as in this task). If the deliverable instead required `store_totals`, aggregation would be necessary after mapping. However, this example does not test that scenario.

**Unresolved Cases:**
- **Necessity of `load_dictionary`:** While the trajectory shows `load_dictionary` was performed, it is unclear if this step is strictly required for `map_lines` or if the `account_index` in starting_stock could suffice. This remains untested.
- **Alternative paths to `mapped_rows`:** The trajectory does not confirm whether `map_lines` is the only way to generate `mapped_rows` (e.g., could `source_rows` be modified directly?).

**Evidence Summary:**
- **Ruled out:** Applying `aggregate` without prior `mapped_rows` (Step 4 failure).
- **Untested:** Whether `load_dictionary` is redundant if `account_index` is already present; whether `map_lines` can be skipped if `mapped_rows` already exists. 

**Trajectory ID:** R17  
**Observation Key:** Attempting `aggregate` without `mapped_rows` voids the candidate.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Expand Store Group for Store Key Materialization

**Supported Rule**:  
To materialize the store key (`store_expanded`), the `expand_store` operation must be performed. This is evidenced by trajectory **R18**, where the publication failed despite completing `expand_account` and `expand_period` because `store_expanded` was never generated. The required output `store_expanded` was missing from `available_outputs` at termination, directly causing the rejected submission.

**Applicability**:  
- **Required Output**: When the deliverable explicitly demands `store_expanded` (e.g., "store handoff"), `expand_store` is a necessary prerequisite.  
- **Resource Constraints**: Prioritize `expand_store` over other expansions (e.g., `expand_account`, `expand_period`) to avoid redundant steps and ensure the worksheet meets publication criteria.

**Unresolved Cases**:  
- **Alternative Paths**: The evidence does not rule out scenarios where `store_expanded` might be derived indirectly (e.g., via aggregation or mapping). However, no such pathway is documented in the tool descriptions or trajectory observations.  
- **Dependency Conflicts**: If `expand_store` requires prerequisites (e.g., `dictionary_attached`, `account_index`), these must be validated separately. Trajectory R18 already included these, so their presence was not the issue.

**Caveats**:  
- A single trajectory cannot confirm that `expand_store` is *always* required. Other workflows might bypass it if `store_expanded` is already present in `starting_stock` or generated by prior supplier steps.  
- Publication should only occur after verifying `store_expanded` is in `available_outputs`, as demonstrated by the failure in R18.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule:**  
To achieve the "dictionary_attached" deliverable, the `load_dictionary` tool **must be explicitly applied**. The trajectory shows that the required output was absent when publication was attempted, and the task failed despite completing expansions and inspections. This establishes that `load_dictionary` is a necessary prerequisite for the target deliverable.

**Applicability:**  
- **Observations:** The initial state included `starting_stock` with `account_expanded` and `period_expanded`, but `dictionary_attached` was missing. The failed publication at step 4 confirms that the deliverable was incomplete without this output.  
- **Dependencies:** The `load_dictionary` tool produces `dictionary_attached` directly, with no evidence of alternative pathways to this output in the provided tools.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `load_dictionary` require prior expansions (e.g., `expand_account` or `expand_period`) as prerequisites? The trajectory does not test this, as `expand_account` was in the initial `starting_stock` but not explicitly used.  
- **Alternative Explanations:** The failure might also stem from missing resources (e.g., work units) or incorrect tool ordering, but the task explicitly required `dictionary_attached`, which was never produced.  

**Trajectory Evidence:**  
- **R19** confirms that the `load_dictionary` tool was not called, and the required output `dictionary_attached` was never generated. The publication attempt at step 4 failed because the deliverable was incomplete.  

**Conclusion:**  
The skill requires applying `load_dictionary` to attach the account dictionary. This step is critical and cannot be inferred from expansions or inspections alone. Future tasks must prioritize this tool to meet the deliverable.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Expand Store Group to Enable Source Rows

**Observations & Applicability**  
- **Established Rule**: The `expand_store` operation is required to generate `source_rows` (observed in trajectory R20, step 3). Without this, the deliverable's core requirement ("one original posting per row") cannot be fulfilled.  
- **Dependency Chain**: `expand_store` → `source_rows` → `map_lines` (produces `mapped_rows`) → `aggregate` (produces `store_totals`). These steps were executed in R20 but failed publication, suggesting additional prerequisites may be unmet (e.g., incomplete mapping or missing dictionary linkage).  

**Untested Possibility vs. Ruled-Out Cases**  
- **Ruled Out**: Expanding `store` alone is insufficient for publication (R20 failed despite `source_rows`, `mapped_rows`, and `store_totals` being present).  
- **Untested**: Whether `load_dictionary` (executed in R20) must precede `map_lines` to ensure accurate reporting line assignments.  

**Alternative Explanations**  
- The publication failure in R20 may stem from incomplete data linkage (e.g., `account_index` not fully utilized) or an unmet deliverable criterion (e.g., missing `period` data). Further testing is needed to confirm if `expand_period` or `index_accounts` are also required for publication.  

**Trajectory Reference**  
- R20: `expand_store` enabled `source_rows`, but publication failed despite completing `map_lines` and `aggregate`.  

**Preserved Ambiguity**  
- The minimal call count (3) vs. actual calls (6) in R20 suggests redundant steps (e.g., `load_dictionary` and `inspect`) may not be strictly necessary, but this requires validation.
</trajectory_skill>