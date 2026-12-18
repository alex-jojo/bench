<trajectory_skill id="R05">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rules**:  
1. **Sequence Requirement**: To produce `mapped_rows`, the operations `index_accounts` (to generate `account_index`), `expand_account` (to unlock `source_rows`), and `map_lines` (to assign reporting lines) must be executed in that order.  
2. **Prerequisite Dependency**: `expand_account` is required to access `source_rows`, which is a prerequisite for `map_lines`.  
3. **Publication Trigger**: Once `mapped_rows` is generated, `publish` can be used to finalize the deliverable.  

**Applicability**:  
- Valid when the starting stock lacks `source_rows` and requires expanding the account group.  
- Applicable to work orders targeting `mapped_rows` as the required output.  

**Unresolved Cases**:  
- If `source_rows` are already present (e.g., via preloaded data), `expand_account` may be skipped. This scenario is not tested in the provided trajectory.  
- Alternative paths (e.g., skipping `expand_account` if `source_rows` are available) remain unexplored.  

**Cited Evidence**:  
- Trajectory **R05** demonstrates the successful sequence: `index_accounts` → `expand_account` → `map_lines` → `publish`, achieving the target output with 4 calls.  
- Observations confirm that `source_rows` became available after `expand_account`, validating its necessity in this context.  

**Note**: This skill is derived from a single successful trajectory and cannot establish universal rules. Variations in starting stock or tool availability may require adjustments.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Sequential Tool Application for Reporting-Line Mapping  
**Supported Rules**:  
1. **Load Dictionary First**: `load_dictionary` must precede `index_accounts` to attach the account dictionary, enabling account-to-record key linkage.  
2. **Index Accounts Before Mapping**: `index_accounts` (producing `account_index`) is required before `map_lines` to assign reporting lines to source accounts.  
3. **Publish After Mapping**: `publish` is valid only after `mapped_rows` is generated, as confirmed by the accepted publication in this trajectory.  

**Applicability**:  
- Applies to work orders requiring `mapped_rows` as the deliverable.  
- Assumes starting_stock includes `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  

**Unresolved Cases**:  
- **Alternative Order**: Could `expand_store` or `inspect` be interleaved without voiding the candidate? The trajectory does not test this.  
- **Missing Prerequisites**: If `account_index` is absent, `map_lines` fails (as seen in the irreversible failure rule).  

**Cited Evidence**:  
- Trajectory **R06** demonstrates success with `load_dictionary → index_accounts → map_lines → publish` (4 calls).  
- Observations confirm `mapped_rows` is the required output, and publication is accepted when it exists.  

**Excluded Possibilities**:  
- Publishing before `mapped_rows` is created would fail (not tested here but ruled out by the irreversible failure rule).  
- Reordering tools like `expand_account` before `load_dictionary` is unnecessary, as the trajectory does not attempt it.  

**Note**: This skill is context-specific to the "Reporting-line detail" target and the provided starting_stock. Variations in work orders may require adjustments.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Store Totals Generation via Indexed Mapping  
**Supported Rules**:  
1. **Sequence Dependency**: To produce `store_totals`, the workflow requires:  
   - `index_accounts` → `map_lines` → `aggregate` → `publish`.  
   - This order ensures prerequisites are met: `account_index` (from `index_accounts`) enables `map_lines` to assign reporting lines, and `mapped_rows` (from `map_lines`) feeds into `aggregate` for grouping by period, store, and line.  
   - **Applicability**: Valid when `starting_stock` includes `account_expanded`, `period_expanded`, `store_expanded`, `source_rows`, and `dictionary_attached`.  

2. **Publication Trigger**: `publish` is valid only after `store_totals` is generated via `aggregate`, as confirmed by the terminal `task_success` and `publication_accepted` in trajectory R07.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `aggregate` be used earlier? No—`aggregate` requires `mapped_rows` (produced by `map_lines`), which depends on `account_index` (from `index_accounts`).  
- **Resource Constraints**: If `work_units` fall below 1 during steps (e.g., after 3 calls in R07), `aggregate` or `publish` might fail, but this is not tested here.  

**Evidence**:  
- Trajectory R07 demonstrates the sequence completes in 4 calls with no failures.  
- Observations confirm each step’s output is critical for the next (e.g., `account_index` enables `map_lines`).  
- A failed publication (e.g., missing `store_totals`) would invalidate the workflow, but this case succeeds.  

**Caveats**:  
- This sequence assumes `starting_stock` includes all expanded groups and `source_rows`. Missing components (e.g., no `dictionary_attached`) would void the workflow.  
- The skill does not generalize to deliverables requiring non-aggregated outputs (e.g., raw `mapped_rows`).  

**Citation**: Trajectory R07 (synthetic, but consistent with interface rules).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill:  
**Group Expansion Sequence for Source Rows**  
- **Supported Rule**: Expanding `period`, `store`, and `account` groups in sequence (Step 1–3) enables `source_rows` availability, which is required for publication (Step 4).  
- **Applicability**: Valid when `starting_stock` includes `account_index` and `dictionary_attached`, and the deliverable requires `source_rows` with period, store, and source account details.  
- **Unresolved Cases**:  
  - Alternative expansion orders (e.g., `store` before `period`) may or may not work; this trajectory only tests one sequence.  
  - Skipping expansions (e.g., omitting `account_expanded`) would fail to produce `source_rows` (observed in `initially_missing_outputs`).  
- **Evidence**:  
  - Trajectory **R08** confirms that expanding `period`, `store`, and `account` groups (Steps 1–3) generates `source_rows` (Step 3 observation).  
  - Publishing `source_rows` directly (Step 4) succeeds without needing intermediate aggregation (`store_totals`) or mapping (`mapped_rows`).  
  - **Rules Out**: Using `aggregate` or `map_lines` is unnecessary here, as `source_rows` is already available via group expansions.  

**Caveat**: This sequence is optimal for this instance but does not guarantee universal applicability. Other workflows might require additional steps or differ in order.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**Sequence of Operations for Generating Mapped Rows and Publication**  
- **Required Steps**: Expand store (`expand_store`), index accounts (`index_accounts`), expand account (`expand_account`), map lines (`map_lines`), and publish (`publish`).  
- **Observations Establish**:  
  1. The trajectory successfully generates `mapped_rows` (required output) via `map_lines` after prerequisite outputs (`account_expanded`, `account_index`, `store_expanded`) are created.  
  2. The publication step (`publish`) is valid once `mapped_rows` is available, confirming the deliverable meets the work order's target.  
- **Ruled Out**:  
  - Applying redundant operations (e.g., re-expanding groups already expanded) or omitting prerequisites (e.g., skipping `index_accounts` before `map_lines`) would void the candidate, as seen in the irreversible failure consequences described in the interface.  
- **Untested Possibilities**:  
  - Alternative ordering of independent operations (e.g., expanding `period_expanded` before `store_expanded`).  
  - Using `aggregate` or `load_dictionary` if not required by the target deliverable.  
- **Limitation**:  
  A single successful trajectory (e.g., R10) does not confirm this sequence is the only valid path. Other sequences might work if prerequisites are met, but this example demonstrates a valid minimal call path.  

**Citation**: Trajectory R10 (synthetic) shows `mapped_rows` is achieved via `map_lines` after expanding groups and indexing accounts, with publication accepted as the final step.
</trajectory_skill>