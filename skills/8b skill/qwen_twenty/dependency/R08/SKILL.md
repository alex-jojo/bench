<trajectory_skill id="R01">


### Provisional Skill: Period Expansion for Target Output  
**Rule**: When the required output is `period_expanded`, expanding the period group directly is sufficient to satisfy the deliverable.  
**Applicability**: This applies specifically to cases where the target explicitly requires `period_expanded` and no other grouping expansions (e.g., `account_expanded`, `store_expanded`) are needed.  
**Unresolved Cases**:  
- **Untested Possibility**: If multiple grouping expansions are required simultaneously, this rule may not suffice.  
- **Evidence Rules Out**: Other expansions (e.g., `account_expanded`) are unnecessary here, as the trajectory succeeds without them.  
**Observations**:  
- Trajectory R01 confirms that expanding `period` (step 2) produces `period_expanded`, which enables publication (step 4).  
- The minimal call count (2 steps) aligns with directly addressing the required output.  
**Limitation**: This rule does not generalize to workflows requiring additional outputs like `store_totals` or `mapped_rows`.  

Cite: Trajectory R01 (observed `period_expanded` as the sole required output, achieved via `expand_period`).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill:  
**"Expand the account group (`expand_account`) after inspecting the worksheet to produce `account_expanded`, then publish the worksheet if `account_expanded` is the required deliverable."**

---

### Observations & Applicability:  
1. **Established Rule**:  
   - The trajectory demonstrates that `expand_account` directly produces `account_expanded` (required output), which satisfies the work order's target of materializing source account codes.  
   - Publishing was successful after `account_expanded` was available, confirming it meets the deliverable.  

2. **Untested Possibility**:  
   - The trajectory included `expand_period` before `expand_account`, but the required output (`account_expanded`) was achieved without it. This suggests `expand_period` may not be necessary for this specific deliverable. However, the evidence does not rule out scenarios where `expand_period` is required for other outputs (e.g., `period_expanded`).  

3. **Unresolved Cases**:  
   - The trajectory skips steps like `load_dictionary`, `map_lines`, or `aggregate`, which are in the listed tool order. These could be relevant for other deliverables (e.g., `mapped_rows` or `store_totals`), but the current success does not confirm their necessity for `account_expanded`.  
   - The `inspect` step was performed first, but the skill assumes it is always required to check available outputs before processing.  

---

### Notes:  
- **Single Example Limitation**: This trajectory does not establish that `expand_account` is always required for `account_expanded` (e.g., if `account_expanded` is already present in `starting_stock`, it could be skipped).  
- **Alternative Explanations**: Other tools (e.g., `index_accounts`) might also contribute to `account_expanded`, but the trajectory does not test this.  
- **Publication Condition**: Publishing is valid **only** when the worksheet contains the required output (`account_expanded`), as demonstrated here.  

This skill is applicable for work orders requiring `account_expanded` as the deliverable, but further testing is needed for cases involving other outputs or missing prerequisites.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: Direct Expansion for Store Key Materialization  
**Rule**: If the required output is `store_expanded`, applying `expand_store` directly produces the necessary deliverable, enabling publication without intermediate steps.  
**Applicability**: Valid when the target explicitly requires `store_expanded` and no other grouping expansions (e.g., `account_expanded`, `period_expanded`) are needed.  
**Unresolved Cases**: If the worksheet requires aggregated totals (`store_totals`) or mapping (`mapped_rows`), additional tools like `aggregate` or `map_lines` may be necessary.  
**Evidence**:  
- **Trajectory R03** successfully achieved the goal by expanding `store` (step 3) and publishing (step 4), bypassing other expansions.  
- **Ruled Out**: Using `expand_account` or `expand_period` was unnecessary for the final output.  
- **Alternative**: If `store_expanded` were not available, earlier steps (e.g., `expand_account`) might be required, but this case confirms direct expansion suffices for the stated target.  

This skill applies to instances where the deliverable is explicitly `store_expanded` and no dependencies on other groupings exist.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment for Batch Handoff  
**Rule**: When the required output is `dictionary_attached` and it is not present in `available_outputs`, use `load_dictionary` to attach the account dictionary. This is necessary to satisfy the work order's delivery requirement.  

**Applicability**:  
- **Supported by Trajectory R04**: The trajectory confirms that `load_dictionary` produces `dictionary_attached` (step 2), which is the required output. Inspection (step 1 and 3) verifies the initial absence of `dictionary_attached` and its subsequent availability. Publication (step 4) succeeds after this step.  
- **Untested Possibility**: If `dictionary_attached` were already present in `starting_stock`, this rule would not apply. However, the evidence here rules out such a scenario, as `starting_stock` only includes `base_worksheet` and `account_index`.  

**Unresolved Cases**:  
- **Alternative Explanations**: If other tools (e.g., `expand_*`) indirectly enabled `dictionary_attached`, this rule might not be universally required. However, the trajectory explicitly uses `load_dictionary` as the sole path to the required output.  
- **Edge Case**: If `load_dictionary` fails (e.g., due to missing prerequisites), the order would void the candidate. This is not observed in the trajectory but remains a possible failure mode.  

**Conclusion**: This skill is valid for cases where `dictionary_attached` is required and absent, but it does not generalize to all scenarios involving dictionary-related outputs.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Mapping Requires Dictionary and Store Expansion**

**Supported Rules:**  
1. **Dictionary Attachment**: `load_dictionary` must precede `map_lines` to ensure the account dictionary is available for mapping.  
   - *Observation*: In trajectory R05, `load_dictionary` (step 1) enabled `map_lines` (step 3) by producing `dictionary_attached`, a prerequisite for assigning reporting lines.  
   - *Applicability*: Mandatory for any mapping task reliant on account dictionaries.  

2. **Store Expansion**: `expand_store` must occur before `map_lines` to expose store-level data.  
   - *Observation*: Trajectory R05 expanded `store_expanded` (step 2), which was required for `map_lines` to generate `mapped_rows`.  
   - *Applicability*: Critical when the deliverable requires store-specific reporting lines.  

**Unresolved Cases:**  
- **Account/Period Expansion**: The trajectory did not require `expand_account` or `expand_period` (already in `starting_stock`), but their necessity depends on the target deliverable. This sequence does not generalize to all scenarios.  
- **Alternative Prerequisites**: If `store_expanded` were unavailable, could `expand_account` or `expand_period` suffice? The evidence does not rule this out, but R05’s success confirms store expansion sufficed here.  

**Caveats:**  
- This sequence is optimal for R05’s specific target (`mapped_rows`) but may vary for other deliverables (e.g., `store_totals` might require `aggregate` instead).  
- A single example cannot confirm "always" or "never" rules; context-specific dependencies must be evaluated.  

**Cited Evidence:**  
- Trajectory R05: `load_dictionary` → `expand_store` → `map_lines` → `publish` achieved success with `mapped_rows` and `store_expanded` as critical intermediates.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill:  
**Mapping Requires Indexing and Dictionary Attachment**  
To generate `mapped_rows`, the worksheet must first have `account_index` (via `index_accounts`) and `dictionary_attached` (via `load_dictionary`). These prerequisites enable `map_lines` to assign reporting lines to source accounts. Once fulfilled, `publish` can be used to submit the deliverable.  

### Observations:  
- **Established**: The trajectory successfully achieved `mapped_rows` by sequentially applying `index_accounts`, `load_dictionary`, and `map_lines`. This confirms that these tools are required for mapping.  
- **Rules Out**: Skipping `index_accounts` or `load_dictionary` would prevent `map_lines` from completing, as these tools provide critical linkage between source accounts and reporting lines.  
- **Unresolved**: The order of `index_accounts` and `load_dictionary` was not tested (e.g., could `load_dictionary` precede `index_accounts`?). However, the evidence here assumes the sequence used is valid.  

### Applicability:  
This rule applies to work orders requiring `mapped_rows` as the deliverable. It does not apply to scenarios needing `store_totals` or expanded groups (e.g., `expand_store`).  

### Citation:  
Trajectory **R06** (synthetic) demonstrates the successful sequence: `index_accounts` → `load_dictionary` → `map_lines` → `publish`. The terminal success confirms the validity of this dependency chain.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill:  
**"To deliver `store_totals`, load the dictionary, map lines, aggregate, then publish. This sequence ensures required outputs (`dictionary_attached`, `mapped_rows`, `store_totals`) are available for publication."**

---

### Observations Established:  
1. **Dependency Chain**:  
   - `load_dictionary` (step 1) produces `dictionary_attached`, a prerequisite for `map_lines` (step 2).  
   - `map_lines` (step 2) generates `mapped_rows`, required by `aggregate` (step 3) to produce `store_totals`.  
   - `aggregate` (step 3) directly creates the target output `store_totals`.  
   - `publish` (step 4) succeeds only when `store_totals` is present.  

2. **Optimal Efficiency**:  
   The trajectory uses **4 calls** (minimum possible), validated by `terminal.minimum_total_calls` and `terminal.success_and_optimal`.  

3. **Irreversible Success**:  
   No steps were voided (`candidate_voided`: false throughout), and publication was accepted (`publication_accepted`).  

---

### Distinguished Possibilities:  
- **Ruled Out**:  
  - Skipping `load_dictionary` or `map_lines` would fail `aggregate` (prerequisite missing).  
  - Reordering `aggregate` before `map_lines` would fail due to missing `mapped_rows`.  

- **Untested**:  
  - Alternative paths (e.g., expanding groups like `expand_account`/`expand_period`) might exist but are irrelevant to the deliverable (`store_totals`).  
  - Using `inspect` to verify intermediate states could be an optional step, but the trajectory omitted it without penalty.  

---

### Reservations:  
- The sequence assumes `source_rows` and `account_index` (from `starting_stock`) are preloaded.  
- No evidence addresses edge cases (e.g., missing `source_rows` or corrupted `account_index`).  
- While `aggregate` is optimal, other tools (e.g., `map_lines` alone) might hypothetically produce partial results, but this trajectory confirms `aggregate` is sufficient.  

**Cited Trajectory**: R07 (synthetic, optimal, publication-accepted).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill:  
**Rule**: When the required output is `source_rows` and the starting_stock includes `account_index` and `dictionary_attached`, expand the period, account, and store groups in sequence (`expand_period → expand_account → expand_store`) before publishing. This sequence unlocks `source_rows` directly, bypassing the need for `map_lines` or `aggregate`.  

**Applicability**:  
- **Supported by Trajectory R08**: The steps `expand_period`, `expand_account`, and `expand_store` (steps 1–3) were performed in order, followed by `publish` (step 4). The terminal outcome confirmed success (`task_success`: true) with minimal calls (4).  
- **Observations**:  
  - After `expand_store` (step 3), `source_rows` appeared in `available_outputs`, indicating expansions unlock the required output.  
  - No need for `map_lines` or `aggregate` in this case, as `source_rows` was already present post-expansion.  

**Unresolved Cases**:  
- **Alternative Explanations**:  
  - Could `source_rows` have been pre-populated in the `base_worksheet`? The `starting_stock` includes `base_worksheet`, but the trajectory explicitly expands groups before publishing, suggesting expansions are critical.  
  - Might `inspect` have revealed `source_rows` earlier? The trajectory skipped `inspect`, but the `available_outputs` list was updated post-expansion, implying expansions are prerequisites.  

**Caveats**:  
- This rule applies to cases where `source_rows` is already available post-expansion. It does not generalize to scenarios requiring `map_lines` or `aggregate` (e.g., if `source_rows` is absent or needs transformation).  
- The order of expansions (`period → account → store`) is critical; deviations may void the candidate (as per tool constraints).  

**Citation**: Trajectory R08 (synthetic, `success_and_optimal`: true) validates this sequence as efficient and correct for the given conditions.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **"Expand the store group before indexing accounts when source_rows are unavailable."**

#### **Supported Rules**  
1. **Dependency Chain**: To generate `account_index`, the tool `index_accounts` requires `source_rows`, which is unlocked by expanding the store group via `expand_store`.  
   - **Applicability**: This sequence is valid when `source_rows` is not initially available in `starting_stock` (as observed in trajectory R09).  
   - **Evidence**: Trajectory R09 shows that `source_rows` appeared only after `expand_store` (step 2), enabling `index_accounts` (step 3) to produce `account_index`.  

2. **Publication Timing**: Once `account_index` is created, `publish` can be used to submit the deliverable.  
   - **Applicability**: Valid when the worksheet meets the target output (`account_index`) and resources (work units, calls) permit.  
   - **Evidence**: Trajectory R09’s `publish` (step 4) succeeded after `account_index` was generated.  

#### **Unresolved Cases**  
- **Alternative Paths**: If `source_rows` were already present in `starting_stock` (e.g., via `account_expanded` or `period_expanded`), `expand_store` might be unnecessary.  
- **Tool Redundancy**: The `expand_account` or `expand_period` tools could theoretically unlock `source_rows` in other contexts, but this trajectory does not test those scenarios.  

#### **Excluded Possibilities**  
- **Irreversible Failure**: The evidence rules out scenarios where `index_accounts` is applied without `source_rows` (as seen in step 3’s success).  
- **Over-Expansion**: Expanding non-outermost groups (e.g., nested accounts) is invalid, but this trajectory only expands `store` (outermost).  

#### **Limitations**  
- **Single-Instance Scope**: This rule applies to the specific case where `source_rows` are absent. A broader "always" rule cannot be inferred without additional trajectories.  
- **Resource Constraints**: The example used 4 calls (vs. the theoretical minimum of 2), but resource limits (e.g., work units) may influence step ordering.  

**Citation**: Trajectory R09 (step 2–4) demonstrates the necessity of `expand_store` to unlock `source_rows` for `index_accounts`.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rule**: To fulfill a reporting-line detail request requiring `mapped_rows`, the sequence **`expand_account` → `load_dictionary` → `expand_store` → `map_lines` → `publish`** is valid under the conditions that:  
1. `account_index` and `source_rows` are pre-existing in `starting_stock`.  
2. `period_expanded` is already available (not explicitly required here).  
3. No prior processing steps (e.g., `expand_period`) are needed if the target grouping keys are already exposed.  

**Observations from Trajectory R10**:  
- The trajectory successfully achieved the required output `mapped_rows` by executing these steps, with no irreversible failures.  
- `expand_account` and `expand_store` were critical to expose grouping layers needed for `map_lines`.  
- `load_dictionary` was necessary to link source accounts to reporting lines.  

**Untested Possibility**:  
- Could `expand_period` be an alternative prerequisite if period-based grouping is required? The evidence does not rule this out, as the trajectory’s success does not confirm or deny its necessity.  

**Resolved Case**:  
- The example does not establish an "always" rule, but the sequence is valid for this instance. Other workflows might differ based on exposed groups or required aggregation layers.  

**Caveat**:  
- This rule applies only when `starting_stock` includes `account_index` and `source_rows`, and when period expansion is not explicitly required. Alternative paths may exist depending on the worksheet’s initial state.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Expand Account Requires Precondition Checks

**Supported Rule**:  
The `expand_account` operation is necessary to produce the `account_expanded` output, but its application must be preceded by critical prerequisites to avoid irreversible failures. Specifically, the sequence `index_accounts` → `load_dictionary` → `expand_account` is required, but the failure in this trajectory suggests that additional dependencies (e.g., unlisted data structures or state transitions) may be missing.

**Applicability**:  
This rule applies when the target deliverable is `account_expanded`, and the worksheet contains `base_worksheet`, `account_index`, and `dictionary_attached`. The operation `expand_account` must be called after these prerequisites, but its success depends on unobserved conditions (e.g., nested group validity or data alignment).

**Unresolved Cases**:  
- The failure in trajectory R11 (step 4) rules out the possibility that `expand_account` can be applied directly after `index_accounts` and `load_dictionary` without further steps.  
- Alternative explanations (e.g., missing `source_rows`, unexpanded period/store groups, or resource constraints) remain untested but are implied by the irreversible failure.  

**Caveat**:  
A single failure does not confirm a universal rule. Future tasks may require additional steps (e.g., `expand_period`, `expand_store`, or `map_lines`) before `expand_account` to avoid voiding the candidate.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Dictionary Attachment Precedence  
**Supported Rule**: Loading the account dictionary (`load_dictionary`) must occur before expanding groups (`expand_account`, `expand_store`, etc.) to avoid candidate voidance.  
**Applicability**: When the target requires `dictionary_attached` and expansions are needed, `load_dictionary` should be the first action.  
**Unresolved Case**: If the dictionary is not supplied in `starting_stock`, the tool may fail regardless of order. This trajectory’s failure suggests the dictionary was missing, but the tool’s description does not explicitly require it as an input.  
**Evidence**: Trajectory R12 failed at step 4 when `load_dictionary` was applied after expansions. The irreversible failure implies dependencies were unmet, likely due to the dictionary’s absence or incorrect sequencing.  
**Alternative Explanation**: The dictionary might be a prerequisite for expansions, but the tool’s description does not specify this. The failure could also stem from insufficient work units or unmet legal operation constraints.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Group Expansion Order and Prerequisites  
**Supported Rules:**  
1. **Outermost Group Priority:** Expanding a group requires it to be the outermost remaining group. Attempting to expand a non-outermost group voids the candidate.  
2. **Sequential Dependencies:** Expanding nested groups (e.g., period before store) may be necessary, but success depends on the order of operations and whether all prerequisites (e.g., dictionary attachment) are met.  

**Observations from Trajectory R13:**  
- Expanding `period_expanded` succeeded (step 2), adding it to available outputs.  
- Attempting to expand `store_expanded` (step 4) failed, voiding the candidate. The tool description specifies that expansions only open the outermost remaining group, implying the store group was not the outermost at that stage.  

**Untested Possibilities:**  
- The store group might require additional prerequisites (e.g., `dictionary_attached` or `account_expanded`) before expansion.  
- The failure could stem from the store group being nested within another unexpanded group (e.g., account or period).  

**Evidence Rules Out:**  
- Expanding `store_expanded` immediately after `period_expanded` is insufficient without ensuring the store group is the outermost.  
- The failure does not confirm or deny the necessity of `dictionary_attached` or other tools, as the trajectory did not attempt them.  

**Alternative Explanations:**  
- The store group might have been pre-expanded by the supplier, making a second expansion invalid.  
- The order of expansions (e.g., account → period → store) could matter, but this requires further testing.  

**Applicability:** This skill applies to workflows requiring nested group expansions where the outermost group must be explicitly targeted. It does not establish a universal rule but highlights the importance of group hierarchy and prerequisites in such tasks.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Redundant Indexing  
**Rule:** If `account_index` is already present in `available_outputs` (e.g., from `starting_stock`), omit calling `index_accounts` to prevent candidate voiding.  
**Applicability:** Valid when `account_index` is explicitly listed in `starting_stock` or previously generated.  
**Unresolved Case:** If `account_index` is missing, `index_accounts` may be necessary, but its failure in this trajectory suggests dependency on prior steps (e.g., `expand_period`) being incomplete.  
**Evidence:** Trajectory R14 voids the candidate when `index_accounts` is applied after `account_index` is already available (via `starting_stock`). This rules out reusing `index_accounts` in such cases.  
**Alternative:** If `account_index` is absent, `index_accounts` might still be required, but this trajectory does not test that scenario.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Mapping Requires Source Rows  
**Supported Rule**: The `map_lines` tool requires the presence of `source_rows` as a prerequisite. Without it, applying `map_lines` voids the candidate and ends the order.  
**Applicability**: This rule applies when `map_lines` is attempted in a context where `source_rows` is not among the available outputs.  
**Unresolved Case**: If `source_rows` is absent from starting_stock or derived outputs, `map_lines` cannot be used. However, alternative paths (e.g., generating `source_rows` via an unlisted tool) remain untested.  
**Evidence**: Trajectory R15 shows `map_lines` failed due to missing `source_rows` (not in `starting_stock` or available_outputs). The voided candidate confirms the dependency.  
**Excluded Possibility**: The failure does not rule out scenarios where `source_rows` is generated externally or through a tool not listed in the public interface.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill:  
**Rule:** When using `map_lines`, ensure `load_dictionary` is completed first. Failure to attach the dictionary (via `load_dictionary`) before mapping lines voids the candidate.  

**Applicability:**  
- **Supported:** If `load_dictionary` is performed prior to `map_lines`, the mapping step can proceed without voiding the candidate.  
- **Untested:** The necessity of `expand_account` or `expand_period` for `map_lines` remains unresolved. This trajectory does not test their impact.  

**Observations:**  
- In trajectory **R16**, `map_lines` failed after `index_accounts` but before `load_dictionary`, leading to a void. This rules out `map_lines` being applied without `load_dictionary`.  
- The initial missing outputs included `dictionary_attached`, which was never addressed, confirming its critical role as a prerequisite.  

**Alternative Explanations:**  
- The failure might also depend on untested interactions between `index_accounts` and `map_lines` (e.g., incomplete account indexing).  
- The absence of `expand_account`/`expand_period` could affect grouping keys for totals, but this is not confirmed in the trajectory.  

**Caveat:** A single failure does not establish a universal rule. `load_dictionary` is explicitly required here, but other dependencies may exist in different contexts.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Dictionary Attachment Precedes Mapping for Reporting Lines**

#### **Established Observations**  
1. **Necessity of `load_dictionary`**: The trajectory confirms that attaching the account dictionary (`dictionary_attached`) is a prerequisite for subsequent processing. This is validated by the successful completion of the `load_dictionary` step, which unlocks critical data linkage between source accounts and reporting lines.  
2. **Irrelevance of `aggregate`**: The attempt to use `aggregate` failed immediately, voiding the candidate. This rules out the use of aggregation tools for this task, as the required output (`mapped_rows`) is not dependent on grouping operations.  
3. **Missing Critical Step**: The trajectory does not invoke `map_lines`, which is explicitly required to produce the deliverable (`mapped_rows`). This indicates an untested possibility: whether `map_lines` is the sole missing step to complete the task.  

#### **Distinguished Possibilities**  
- **Ruled Out**: The use of `aggregate` is invalid here, as it led to an irreversible failure. This suggests aggregation is unnecessary for this deliverable.  
- **Untested**: The absence of `map_lines` in the trajectory leaves open the possibility that invoking it directly (after `load_dictionary`) would succeed. However, the terminal outcome (task failure) implies that additional steps or prerequisites may still be missing.  

#### **Applicability and Constraints**  
- **Rule**: For tasks requiring `mapped_rows`, `load_dictionary` must precede `map_lines`. Aggregation tools like `aggregate` are irrelevant.  
- **Limitation**: This skill applies only to workflows where `mapped_rows` is the target output and `dictionary_attached` is already available. It does not address cases where other outputs (e.g., `store_totals`) are required.  

#### **Citations**  
- Trajectory **R17** confirms the failure of `aggregate` (Step 4) and the success of `load_dictionary` (Step 2).  
- The untested possibility of `map_lines` remains unresolved, as the trajectory terminates before invoking it.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Expand Store Group for Required Output**

**Supported Rule:**  
If the required output is `store_expanded`, then the `expand_store` tool must be applied **before** publication. This is necessary to materialize the store key on records, as the trajectory demonstrates that omitting this step leads to a rejected publication.

**Applicability:**  
This rule applies when the work order explicitly requires `store_expanded` as the deliverable (e.g., via `required_output` in the work order configuration). It is triggered when the worksheet lacks `store_expanded` and other expansions (e.g., `account_expanded`, `period_expanded`) are not prerequisites for the final output.

**Observations from Trajectory R18:**  
- The trajectory failed to produce `store_expanded` because it expanded `period` and `account` instead.  
- The publication was rejected (`task_success`: `false`) due to the absence of `store_expanded` in the worksheet.  
- The `expand_store` tool was not executed in the sequence, despite being a missing output in the initial state.  

**Unresolved Cases:**  
- **Alternative Path:** Could expanding `account` and `period` first be a prerequisite for `store_expanded`? The evidence does not confirm this, as the trajectory’s partial steps did not test this hypothesis.  
- **Overlapping Dependencies:** If multiple expansions (e.g., `store`, `account`, `period`) are required, the order of execution might matter, but the trajectory does not address this.  

**Caveat:**  
This rule does not generalize to all work orders. For example, if the required output were `store_totals`, the `aggregate` tool would be needed instead. Always verify the deliverable’s dependencies via `inspect` before proceeding.  

**Cited Evidence:**  
Trajectory ID `R18` (synthetic) confirms that omitting `expand_store` results in a failed publication when `store_expanded` is required.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Precedes Publication

**Supported Rule**:  
To satisfy the target deliverable "Hand off the worksheet with the correct account dictionary attached," the `load_dictionary` tool must be executed before `publish`. This ensures the required output `dictionary_attached` is present on the worksheet.

**Applicability**:  
This rule applies when the target explicitly requires a dictionary attachment (e.g., "dictionary_attached" in the required_output field) and the starting_stock does not include this output. The trajectory demonstrates that omitting `load_dictionary` leads to a publication rejection, confirming the necessity of this step.

**Unresolved Cases**:  
- **Alternative Path**: If the dictionary is already attached via a pre-existing batch (e.g., "starting_stock" includes `dictionary_attached`), this step may be unnecessary. However, the provided trajectory explicitly lists `dictionary_attached` as initially missing, ruling out this possibility in this instance.  
- **Tool Dependencies**: The trajectory does not test whether other tools (e.g., `map_lines`, `index_accounts`) interact with the dictionary attachment process.  

**Observations**:  
- Trajectory **R19** fails to call `load_dictionary`, resulting in a rejected publication (`task_success`: false).  
- The `inspect` steps confirm `dictionary_attached` is absent from `available_outputs` until explicitly generated.  

**Caveat**:  
This rule is provisional and derived from a single trajectory. It cannot establish an absolute "always" requirement but is validated as a critical step in this context.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **"Expand account and store, map lines, then aggregate for publication"**

#### **Established Observations**  
1. **Necessary Steps**:  
   - Loading the dictionary (`load_dictionary`) is a prerequisite for subsequent operations, as it attaches the account dictionary to the worksheet.  
   - Expanding `account_expanded` and `store_expanded` groups is required to access granular data (e.g., source accounts, stores).  
   - Mapping lines (`map_lines`) is critical to assign reporting lines to original postings, which is a prerequisite for aggregation.  
   - Aggregation (`aggregate`) produces `store_totals`, which is a required output for publication.  

2. **Failed Publication**:  
   - The terminal outcome indicates that publication was rejected (`publication_rejected`) despite completing steps like `map_lines` and `aggregate`. This suggests the deliverable may require **both** `source_rows` (already present in starting_stock) **and** `store_totals` (produced by aggregation). However, the task explicitly required "one original posting per row," implying `source_rows` alone might suffice, but the system rejected the submission, possibly due to missing intermediate steps or incorrect output alignment.  

#### **Untested Possibilities**  
- **Alternative Output Requirements**: The deliverable might require `mapped_rows` instead of `source_rows`, as `map_lines` was executed. However, the task explicitly named `source_rows` as the required output, so this remains untested.  
- **Order of Operations**: The sequence of `expand_store` before `map_lines` could be critical. If `store_expanded` is not fully processed before mapping, the output might be incomplete.  

#### **Rules and Applicability**  
- **Rule 1**: Always load the dictionary (`load_dictionary`) first to ensure account mappings are available.  
- **Rule 2**: Expand `account_expanded` and `store_expanded` groups to access granular data.  
- **Rule 3**: Map lines (`map_lines`) is mandatory to assign reporting lines, even if `source_rows` are already present.  
- **Rule 4**: Aggregation (`aggregate`) is required to produce `store_totals`, which may be a hidden deliverable requirement.  

#### **Unresolved Cases**  
- **Publication Rejection**: The exact reason for rejection is unclear. It could be due to missing `mapped_rows`, incomplete `store_expanded`, or misalignment between `source_rows` and the system’s expected format.  
- **Redundant Steps**: Expanding `account_expanded` and `store_expanded` might be unnecessary if `source_rows` are already available, but the trajectory shows these steps were executed, suggesting they are required for downstream processing.  

#### **Citations**  
- Trajectory **R20** shows `source_rows` was available in starting_stock but publication failed, indicating the deliverable might require additional processing.  
- Observations after `map_lines` and `aggregate` confirm these steps were executed, but the terminal outcome rules out their sufficiency for publication.
</trajectory_skill>