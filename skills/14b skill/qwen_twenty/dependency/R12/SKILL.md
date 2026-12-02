<trajectory_skill id="R01">


### Provisional Skill: Expand Account Group for Account Handoff

**Supported Rule**:  
If the required output is `account_expanded` and the starting stock includes `base_worksheet`, apply `expand_account` to fulfill the deliverable. This action directly produces the needed output without requiring additional prerequisites, as observed in trajectory **R01** (steps 2–4). The successful publication after `expand_account` confirms that meeting the required output suffices for completion.

**Applicability**:  
This rule applies when the target is to materialize source account codes (as in "Account handoff") and the worksheet lacks `account_expanded`. No prior steps like `load_dictionary` or `index_accounts` were needed in this case, though they might be required in other contexts.

**Unresolved Cases**:  
- **Untested Possibilities**: Whether `expand_account` depends on other outputs (e.g., `dictionary_attached`) in different configurations.  
- **Ruled Out**: The need for `map_lines` or `aggregate` in this specific task, as they were not required to achieve `account_expanded`.  

**Observations**:  
- Trajectory **R01** shows `expand_account` alone sufficed for the deliverable.  
- Inspection confirmed `account_expanded` was available post-processing (step 3).  
- Publication succeeded after fulfilling the required output (step 4).  

**Limitations**:  
A single example cannot confirm this is a universal rule. Alternative explanations (e.g., task-specific dependencies) remain possible.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Store Expansion for Handoff

**Supported Rule**:  
To achieve the required output `store_expanded` (materializing the store key), the `expand_store` operation is necessary. Observations from trajectory **R02** confirm that applying `expand_store` directly produces `store_expanded` and enables successful publication. This is the minimal step required for the target deliverable.

**Applicability**:  
- **Required Output**: When the work order demands `store_expanded`, prioritize `expand_store`.  
- **Prerequisites**: No prior operations (e.g., `expand_account`, `index_accounts`) are confirmed as mandatory for `expand_store` in this case.  

**Unresolved Cases**:  
- **Untested Possibility**: Whether `expand_account` or other expansions are redundant or optional in this context. The trajectory included `expand_account` (step 2), but the evidence does not confirm if it was necessary or if its omission would still allow publication.  
- **Alternative Explanations**: The `account_index` in starting_stock might implicitly satisfy prerequisites for `expand_store`, but this remains unverified.  

**Evidence Summary**:  
- Trajectory **R02** succeeded with `expand_store` (step 3) followed by `publish` (step 4), achieving `store_expanded` without requiring further steps.  
- The `expand_account` (step 2) did not directly contribute to the deliverable and may represent an inefficient detour.  

**Caveat**:  
A single example cannot confirm universal rules. `expand_store` is sufficient here, but other workflows might require additional steps. Always inspect available outputs and dependencies before acting.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Expand Period for Period Key Materialization

**Supported Rule**:  
When the deliverable requires materializing the period key (`period_expanded`), use the `expand_period` tool to open the exposed period group. This action directly produces the required output and enables successful publication.

**Applicability**:  
- Observed in trajectory **R03**, where `expand_period` was executed as the third step, leading to the availability of `period_expanded` and subsequent successful publication.  
- Confirmed by the terminal outcome: `task_success` with `correct_submission` after `period_expanded` was achieved.  

**Unresolved Cases**:  
- No evidence rules out the need for prior expansions (e.g., `expand_account` or `expand_store`) in this instance, though they were performed before `expand_period`. Their relevance to the deliverable remains untested.  
- A single example cannot establish that `expand_period` is universally required for all period-related tasks.  

**Alternative Explanations**:  
- If the period group was not exposed, `expand_period` might fail or be unnecessary. However, the trajectory shows it succeeded here, implying the group was accessible.  

**Observations**:  
- Trajectory R03: `expand_period` completed with `available_outputs` including `period_expanded` (step 3).  
- Publication succeeded immediately after (step 4), confirming the deliverable was met.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment for Batch Handoff

**Established Rule:**  
When the required deliverable is `dictionary_attached` and the starting stock includes `base_worksheet` (with no prior `dictionary_attached`), the `load_dictionary` tool suffices to complete the task. This is supported by trajectory **R04**, where `load_dictionary` was applied directly after inspection, producing `dictionary_attached` and enabling successful publication.

**Untested Possibilities:**  
- Whether other operations (e.g., `expand_account`, `index_accounts`) could precede or interact with `load_dictionary` in this context.  
- Whether `load_dictionary` would fail if dependencies like `account_index` were missing (not tested here, as `account_index` was already in starting_stock).

**Evidence-Ruled-Out Cases:**  
- **Redundant expansions:** The trajectory does not require expanding groups (`expand_account`, `expand_period`, etc.) when the target is solely `dictionary_attached`. These steps were unused here, suggesting they are unnecessary for this specific deliverable.  
- **Mapping/Aggregation:** Operations like `map_lines` or `aggregate` were irrelevant here, as the task did not involve processing source rows or grouping data.

**Limitations & Alternatives:**  
- A single trajectory cannot confirm that `load_dictionary` is universally sufficient for all `dictionary_attached` tasks (e.g., if additional prerequisites were required).  
- Alternative paths (e.g., inspect → expand → load_dictionary) remain untested but are not ruled out by this evidence.  

**Applicability:**  
This rule applies to tasks where the deliverable is `dictionary_attached`, starting stock includes `base_worksheet`, and no prior processing steps are required.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Map Lines After Dictionary Load and Period Expansion**

**Supported Rule**:  
To deliver original postings with reporting lines assigned to source accounts (`mapped_rows`), **load the account dictionary**, **expand the period group** (to access `source_rows`), and then apply **`map_lines`**. This sequence satisfies the required output and publication conditions, as demonstrated in trajectory **R05**.

**Applicability**:  
- **Prerequisites**:  
  - The worksheet must have `account_index` (supplied in `starting_stock`).  
  - The account dictionary must be attached (`dictionary_attached`) via `load_dictionary`.  
  - `source_rows` becomes available only after expanding the period group (`expand_period`).  
- **Critical Path**:  
  `load_dictionary` → `expand_period` → `map_lines` → `publish`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` or `expand_store` also unlock `source_rows`? The evidence does not rule this out, but trajectory R05 required `expand_period` to proceed.  
- **Alternative Explanations**: The order of `expand_period` and `load_dictionary` might be flexible, but R05’s success confirms their compatibility.  

**Evidence**:  
- Trajectory **R05** achieved `mapped_rows` by following this sequence, with no voided operations or failed publication.  
- `source_rows` was absent initially but became available after `expand_period`, confirming it as a prerequisite for `map_lines`.  

**Caution**:  
A single trajectory cannot confirm that this is the *only* valid path. Other combinations (e.g., reordering expansions) may work in different contexts.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: `map_lines` Dependency on `index_accounts` and `load_dictionary`

**Supported Rule**:  
For deliverables requiring `mapped_rows`, the sequence **`index_accounts` → `load_dictionary` → `map_lines`** is necessary to establish account mappings and reporting line assignments. This was confirmed in trajectory **R06**, where these steps completed successfully before publication.

**Applicability**:  
- **Prerequisites**: `index_accounts` (to link source accounts to supplier keys) and `load_dictionary` (to attach the account dictionary) must precede `map_lines`.  
- **Observations**: Trajectory R06 achieved `mapped_rows` only after completing these three steps, with no conflicts or voided operations.  

**Unresolved Cases**:  
- **Untested Possibilities**: Could `load_dictionary` precede `index_accounts`? (Not ruled out here, but trajectory R06 followed the above order.)  
- **Alternative Paths**: Other workflows might bypass `load_dictionary` if the dictionary is already attached, but this case assumes it is not.  

**Evidence from R06**:  
- `index_accounts` created `account_index` (observed in step 1).  
- `load_dictionary` attached the dictionary (step 2).  
- `map_lines` used both prerequisites to produce `mapped_rows` (step 3).  
- Publication succeeded only after all required outputs were present.  

**Note**: This rule applies to this instance but cannot be generalized without testing other trajectories.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Dictionary-Driven Aggregation Workflow**

**Supported Rules**  
- **When** the deliverable requires `store_totals` and `mapped_rows` is missing, **then** `load_dictionary` → `map_lines` → `aggregate` → `publish` is a valid sequence.  
  - *Observations from trajectory R07*: The workflow succeeded with this sequence, using preloaded `account_expanded`, `period_expanded`, and `store_expanded` (no expansions needed).  
- **If** `dictionary_attached` is absent, `map_lines` cannot proceed.  
  - *Evidence*: `load_dictionary` was required before `map_lines` in R07.  

**Applicability**  
- This rule applies when:  
  - `starting_stock` includes `source_rows` and grouping keys (e.g., `account_expanded`, `period_expanded`, `store_expanded`).  
  - The account dictionary is not preloaded.  
- **Not applicable** if `dictionary_attached` is already present or expansions are required (e.g., if `account_expanded` is missing).  

**Untested Possibilities**  
- Could `expand_account`/`expand_period`/`expand_store` be skipped if their outputs are already in `starting_stock`?  
  - *Evidence rules out*: In R07, expansions were unnecessary because they were preloaded.  
- Could `index_accounts` or `inspect` be used to bypass `load_dictionary`?  
  - *Unresolved*: Not tested here; `index_accounts` was not called, and `inspect` was unused.  

**Alternative Explanations**  
- The success in R07 might depend on the preloaded `account_index` and `source_rows` (not explicitly tested).  
- Other sequences (e.g., `inspect` → `load_dictionary`) might also work but were not explored.  

**Caveat**  
A single trajectory cannot confirm this is the *only* valid path. For example, if `dictionary_attached` were already present, `load_dictionary` could be skipped.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expand Account, Store, and Period Groups to Reveal Source Rows

**Supported Rule**:  
Expanding the account, store, and period groups (via `expand_account`, `expand_store`, and `expand_period`) is necessary to unlock the `source_rows` output required for publication. In trajectory **R08**, these expansions were performed sequentially, leading to the appearance of `source_rows` in available outputs and enabling successful publication.

**Applicability**:  
This rule applies when the deliverable explicitly requires `source_rows` and the initial worksheet lacks them. The expansions are prerequisites for revealing the underlying data structure. The order of expansions in this case did not impact success, though the trajectory followed account → store → period.

**Unresolved Cases**:  
- **Untested Possibility**: Could a subset of these expansions (e.g., only account and store) suffice? The evidence does not rule this out, as the trajectory does not test minimal subsets.  
- **Alternative Explanations**: The `source_rows` might be a byproduct of expansion operations rather than a direct result of any single step. Other tools (e.g., `map_lines`) were not needed here, suggesting the deliverable’s simplicity does not require further processing.  

**Evidence**:  
- Trajectory **R08** confirmed that after expanding all three groups, `source_rows` became available (observed in step 3).  
- Publication succeeded immediately after these expansions, with no further processing required.  
- The initial state lacked `source_rows`, and their appearance correlated directly with the expansions.  

**Limitations**:  
A single trajectory cannot confirm that these expansions are *always* required. Other configurations (e.g., pre-existing expansions, different tool orders) remain untested.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Period Expansion Enables Account Indexing**

**Observations:**  
In trajectory *R09*, the required output `account_index` was generated after expanding the period (`expand_period`) to expose `source_rows`, which were then used by `index_accounts`. The sequence `expand_period → index_accounts → publish` succeeded with a correct submission.  

**Supported Rule:**  
Expanding the period is a prerequisite for indexing accounts when `source_rows` are not already available in the worksheet. This step unlocks the data structure needed for `index_accounts` to link source accounts to supplier keys.  

**Applicability:**  
This applies to tasks requiring `account_index` when `source_rows` are initially absent but become accessible via `expand_period`.  

**Unresolved Cases:**  
- No evidence rules out alternative paths (e.g., expanding stores or accounts first).  
- Unclear if `source_rows` could be obtained via other expansions or pre-existing outputs in different scenarios.  

**Trajectory Evidence:**  
- Step 2: `expand_period` made `source_rows` available.  
- Step 3: `index_accounts` used `source_rows` to produce `account_index`.  
- Step 4: `publish` succeeded with the required output.  

**Note:** A single trajectory cannot confirm this as an *always* rule. Alternative dependencies (e.g., `expand_store` or `expand_account` first) remain plausible in other contexts.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: *Map Lines After Expanding Store/Period and Loading Dictionary*

**Supported Rules**  
1. **Expand Store and Period Groups**: To access `source_rows` (prerequisite for `map_lines`), expand both `store` and `period` groups. This was observed in trajectory R10 (steps 1 and 3), where `expand_store` and `expand_period` unlocked `source_rows` in the worksheet.  
2. **Load Dictionary Before Mapping**: Attaching the account dictionary (`load_dictionary`) is required before `map_lines` can assign reporting lines. Trajectory R10 (step 2) demonstrated this dependency, as `dictionary_attached` was available before `map_lines` was applied.  
3. **Direct Mapping to Deliverable**: Once `source_rows` and `dictionary_attached` are available, `map_lines` directly produces the required `mapped_rows` output (observed in R10, step 4).  

**Applicability**  
- This sequence applies when the target deliverable is `mapped_rows` and the worksheet lacks `source_rows` or `dictionary_attached`.  
- Reuse existing outputs (e.g., `account_expanded` from `starting_stock`) to avoid redundant steps.  

**Unresolved Cases**  
- **Order of Expansions**: Trajectory R10 expanded `store` before `period`, but the system allows reordering independent operations. It is untested whether expanding `period` first would also unlock `source_rows`.  
- **Alternative Prerequisites**: The evidence does not rule out other methods to unlock `source_rows` (e.g., via `expand_account` if the account group is exposed).  

**Trajectory Evidence**  
- R10: `expand_store` → `load_dictionary` → `expand_period` → `map_lines` → `publish` successfully delivered `mapped_rows` with 5 optimal calls.  

**Key Constraint**  
- Avoid applying `aggregate` or `index_accounts` unless `store_totals` or `account_index` are explicitly required, as they are not needed for this deliverable.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Prerequisite Validation for Expansion Operations

**Established Observations:**
- In trajectory **R11**, attempting `expand_store` immediately after `index_accounts` and `load_dictionary` caused a **candidate_void** (terminal failure). This indicates that `expand_store` requires unmet prerequisites in this context.
- The worksheet's `available_outputs` before the failed `expand_store` call included only `account_index`, `base_worksheet`, and `dictionary_attached`, suggesting that **store group exposure** (a precondition for `expand_store`) was not yet achieved.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Ruled Out**: Direct use of `expand_store` without prior exposure of the store group (e.g., via `map_lines` or `aggregate` dependencies) is invalid in this configuration. The failure in R11 confirms that `expand_store` cannot be applied in isolation to achieve `store_expanded`.
- **Untested**: Alternative sequences (e.g., `map_lines → aggregate → expand_store`) might satisfy prerequisites for `expand_store`, but this trajectory does not test them. The failure here does not exclude such paths.

**Applicability & Limitations:**
- This skill applies to **expansion operations** (e.g., `expand_store`, `expand_account`) that depend on prior processing steps. Always verify that the target group is "exposed" via intermediate steps (e.g., mapping, indexing, or aggregation).
- **Single-example caveat**: R11’s failure does not prove that all `expand_store` attempts must follow a specific sequence. Other trajectories might show valid paths, but this case rules out the tested sequence.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Prerequisites

**Observed Conditions (from trajectory R12):**  
- Attempting `load_dictionary` immediately after expanding store/period groups failed, voiding the candidate.  
- Available outputs before `load_dictionary` included `account_expanded`, `base_worksheet`, `period_expanded`, `source_rows`, and `store_expanded`, but not `account_index` or `mapped_rows`.  

**Established Rules:**  
- `load_dictionary` **requires untested prerequisites** (e.g., `account_index` or `mapped_rows`) to succeed. The evidence **rules out** attaching the dictionary without these intermediate steps.  

**Untested Possibilities:**  
- Could `load_dictionary` succeed if `index_accounts` or `map_lines` were executed first? (Not tested in this trajectory.)  

**Limitations:**  
- A single failure does not prove `load_dictionary` **always** requires these steps, nor does it prove they are **never** required. Alternative explanations (e.g., dictionary incompatibility) remain unresolved.  

**Actionable Insight:**  
Future tasks should verify prerequisite outputs (`account_index`, `mapped_rows`) are present before invoking `load_dictionary`.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Account Expansion Precedence for Period Handoff

**Established Rule**:  
To materialize the period key, *expand_account* must be completed before attempting *expand_period*. The trajectory confirms that `expand_account` successfully generated `account_expanded` (observed in step 2), but `expand_period` failed irreversibly (step 4), suggesting a dependency on unmet prerequisites or an invalid state.

**Untested Possibilities**:  
- Whether `expand_period` requires prior `expand_store` or `load_dictionary` (not tested here).  
- If `expand_period` could succeed after additional preparatory steps (e.g., mapping or aggregation).  

**Evidence-Ruled-Out Cases**:  
- Directly applying `expand_period` without prior `expand_account` is invalid (step 4 failure).  
- The trajectory confirms that `expand_account` is a mandatory precursor for period-related operations in this context.  

**Alternative Explanations**:  
The failure in step 4 might stem from missing prerequisites (e.g., unattached dictionaries, unmapped rows) or an irreconcilable worksheet state. Further testing is needed to isolate the exact cause.  

**Trajectory Reference**:  
- *R13*: `expand_account` succeeded (step 2), but `expand_period` voided the candidate (step 4).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Redundant Processing Based on Starting Stock

**Supported Rules:**
- **Observation:** If an output is listed in `starting_stock` (e.g., `account_index`), applying the tool that generates it (e.g., `index_accounts`) will **permanently void the candidate** and end the order.  
- **Applicability:** Always check `starting_stock` before invoking tools. For example, if `account_index` is in `starting_stock`, skip `index_accounts`.  
- **Unresolved Cases:** The trajectory does not confirm whether `index_accounts` is required if `account_index` is missing. This remains untested.  

**Evidence from Trajectory R14:**  
- `account_index` was in `starting_stock`, but `index_accounts` was still applied, causing a void.  
- The system rules out reusing tools for outputs already present in `starting_stock`.  

**Alternative Explanations:**  
- If `account_index` were missing, `index_accounts` might have been necessary. However, this scenario is untested here.  

**Actionable Insight:**  
Reuse only outputs explicitly listed in `available_outputs` or `starting_stock`. Skip tools whose outputs are already supplied to avoid voiding the candidate.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Ensure `source_rows` Availability Before Mapping**

**Observations Establish:**  
- The `map_lines` operation failed due to a missing prerequisite (`source_rows`), which was not present in the initial `available_outputs` list.  
- The trajectory confirms that attempting `map_lines` without `source_rows` voids the candidate and ends the order.  

**Evidence Rules Out:**  
- Direct use of `map_lines` without first generating `source_rows` via expansion (e.g., `expand_period`).  

**Untested Possibility:**  
- Whether expanding the `period` group (via `expand_period`) would have generated `source_rows`, enabling subsequent `map_lines` processing.  

**Applicability:**  
- This rule applies when the required output (`mapped_rows`) depends on `source_rows`, which are not present in the starting stock.  

**Unresolved Cases:**  
- Whether `source_rows` can be derived from other operations (e.g., `expand_store` or `expand_account`) if `expand_period` is not used.  

**Cited Trajectory:**  
- **R15**: `map_lines` failed due to missing `source_rows` (observed in step 4).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Work Order Completion

**Supported Rule:**  
To successfully execute `map_lines`, the `load_dictionary` tool must be applied first to attach the account dictionary. This is evidenced by the failure in trajectory **R16**, where `map_lines` caused a void due to missing prerequisites (dictionary not attached). The observation confirms that `map_lines` requires `dictionary_attached` to proceed.

**Applicability:**  
- **Prerequisite Order:** `load_dictionary` → `index_accounts` → `map_lines` → `aggregate` → `publish`.  
- **Critical Dependency:** Without `dictionary_attached`, `map_lines` cannot produce `mapped_rows`, which is required for `aggregate` to generate `store_totals` (the deliverable).  

**Unresolved Cases:**  
- Whether `load_dictionary` is strictly required for all `map_lines` operations (e.g., if `account_index` alone suffices).  
- Alternative paths if `dictionary_attached` is not explicitly needed (e.g., if `index_accounts` provides sufficient mapping context).  

**Evidence from R16:**  
- `map_lines` failed when `dictionary_attached` was missing (step 4).  
- `aggregate` was never attempted, as the workflow ended after the void.  
- `store_totals` (required output) was not produced, confirming the dependency chain was incomplete.  

**Preserved Alternatives:**  
- Reordering `load_dictionary` and `index_accounts` (e.g., `index_accounts` first, then `load_dictionary`).  
- Testing if `map_lines` can bypass `dictionary_attached` in cases where `account_index` is fully resolved.  

**Actionable Insight:**  
Always verify `dictionary_attached` is present before invoking `map_lines`. This prevents voiding the candidate and ensures `aggregate` can proceed to meet the deliverable.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Aggregation Dependency on Mapping

**Observations:**  
In trajectory R17, attempting to use the `aggregate` tool before `map_lines` resulted in a voided candidate. The system required `mapped_rows` (produced by `map_lines`) as a prerequisite for aggregation, which was missing when `aggregate` was called. The `inspect` steps confirmed that `source_rows` and `account_index` were present but `mapped_rows` were not.

**Supported Rule:**  
Aggregation (`aggregate`) requires `mapped_rows` as input. This is implied by the tool's dependency chain:  
- `map_lines` → produces `mapped_rows`  
- `aggregate` → consumes `mapped_rows` to produce `store_totals`  

**Applicability:**  
This rule applies when the target deliverable depends on `store_totals` (e.g., reporting-line totals). If `mapped_rows` are absent, `aggregate` must be deferred until after `map_lines` is executed.

**Unresolved Cases:**  
- Whether `load_dictionary` or `index_accounts` indirectly affects `map_lines` prerequisites (not tested here).  
- Whether alternative paths (e.g., reusing `source_rows` without `map_lines`) could satisfy deliverables (not ruled out).  

**Key Evidence:**  
- Trajectory R17: `aggregate` failed when `mapped_rows` were missing (step 4).  
- `map_lines` was never called, leaving `mapped_rows` unproduced.  

**Actionable Insight:**  
To avoid voiding the candidate, ensure `map_lines` is executed before `aggregate` when `store_totals` is required.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Period Expansion Required for Handoff

**Supported Rule**:  
To achieve the "Period handoff" deliverable (requiring `period_expanded`), the `expand_period` tool **must be executed**. This is established by the failed publication attempt in trajectory **R18**, where `account_expanded` and `store_expanded` were completed but `period_expanded` was missing, leading to rejection. The evidence rules out completing the task without expanding the period group.

**Applicability**:  
This rule applies when the target is to materialize the period key on records, as specified in the work order. The `expand_period` operation is a prerequisite for publication in this context.

**Untested Possibilities**:  
- Whether `expand_period` alone would suffice for publication (not tested, as the trajectory did not attempt it).  
- Whether alternative sequences (e.g., `expand_period` before `expand_account`/`expand_store`) could yield the same result (not ruled out by this evidence).

**Unresolved Cases**:  
- The interaction between `expand_period` and other expansions (e.g., dependencies or conflicts).  
- Whether partial expansions (e.g., only `period_expanded`) could meet the deliverable without completing all group expansions.  

**Observations Cited**:  
- Trajectory **R18** shows publication failure despite `account_expanded` and `store_expanded` being present, confirming `period_expanded` is required.  
- The terminal state indicates 2/3 required outputs were completed, but `period_expanded` was not among them.  

**Action Guidance**:  
Prioritize `expand_period` before publication when the deliverable requires `period_expanded`. Reuse existing outputs (`account_index`, `dictionary_attached`) to avoid redundant steps.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Requirement

**Observations:**  
- The work order requires the `dictionary_attached` output to complete the "Dictionary handoff" task.  
- In trajectory **R19**, publication failed (`publication_rejected`) despite completing `expand_period` and inspecting the worksheet. The `dictionary_attached` output was missing from `available_outputs` at publication time.  
- The `load_dictionary` tool is the only operation that produces `dictionary_attached`, which is required for task success.  

**Applicability:**  
- If the required output `dictionary_attached` is missing, the `load_dictionary` tool must be invoked before publication.  
- Publication will fail if `dictionary_attached` is not present, even if other steps (e.g., `expand_period`) are completed.  

**Unresolved Cases:**  
- The trajectory does not confirm whether `load_dictionary` would succeed if executed, as the order was terminated after the failed publication.  
- Alternative prerequisites (e.g., dependencies for `load_dictionary`) are not tested in this case.  

**Action Rule:**  
When the deliverable requires `dictionary_attached` and it is absent from `available_outputs`, invoke `load_dictionary` before attempting publication.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Expand Store and Period Groups to Enable Source Rows for Publication**

**Supported Rules and Applicability:**
- **Observations from Trajectory R20** establish that:
  - Expanding the `store` and `period` groups (steps 2–3) makes `source_rows` available in the worksheet.
  - The deliverable requires `source_rows` (original postings with metadata), which is directly achievable via expansion without further processing.
  - Applying `map_lines` (step 4) **replaces** `source_rows` with `mapped_rows`, invalidating the deliverable. This operation is **unnecessary** and **harmful** when the target is `source_rows`.

- **Untested Possibility**: Whether `expand_account` or `index_accounts` are required for `source_rows` in this configuration (not ruled out by evidence).
- **Ruled-Out Possibility**: Aggregation or mapping are required for publication when `source_rows` is already available (confirmed by the failed publication after mapping).

**Unresolved Cases:**
- Whether `load_dictionary` or `index_accounts` are prerequisites for `expand_period`/`expand_store` (not tested in this trajectory).
- If `source_rows` could be invalidated by other operations (e.g., `aggregate`) not tested here.

**Action Plan for Future Tasks:**
1. **Expand `store` and `period` groups** to unlock `source_rows`.
2. **Skip mapping and aggregation** if the deliverable explicitly requires `source_rows`.
3. **Publish immediately** once `source_rows` is available and no conflicting operations have been applied.
</trajectory_skill>