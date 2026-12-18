<trajectory_skill id="R04">


### Provisional Skill: Direct Account Index Generation with Attached Dictionary

**Supported Rule**:  
If the `dictionary_attached` output is already present in the worksheet and the target deliverable is `account_index`, then directly call `index_accounts` to produce the required output without prior expansions (e.g., `expand_account`, `expand_period`, etc.). This avoids unnecessary steps and optimizes call efficiency.

**Applicability**:  
- **Valid in this case**: The trajectory (R04) demonstrates that `index_accounts` succeeded immediately after `dictionary_attached` was available, bypassing expansions. The publication of `account_index` was accepted with minimal calls (2 operations: `index_accounts` and `publish`).  
- **Requires**: The `dictionary_attached` output must already exist in `starting_stock` or be generated before `index_accounts`.  

**Unresolved Cases**:  
- **Alternative explanation**: If `dictionary_attached` were missing, expansions like `expand_account` might be necessary to access required data. However, this trajectory rules out such a need here.  
- **Generalization caution**: This rule applies only when `dictionary_attached` is pre-existing. Other workflows may require additional steps (e.g., expansions) if prerequisites are incomplete.  

**Citation**:  
Trajectory R04 (synthetic) confirms that `index_accounts` produced `account_index` directly after `dictionary_attached` was available, with no need for intermediate expansions. The terminal outcome (`task_success`: true) validates this sequence as optimal.  

**Limitation**:  
A single example (R04) cannot establish an "always" rule. Other instances may require expansions if `dictionary_attached` is absent or if additional grouping keys (e.g., period, store) are needed for aggregation.
</trajectory_skill>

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

<trajectory_skill id="R13">


### Provisional Skill: **Account Expansion Requires Prior Indexing**

**Supported Rule**:  
To successfully expand an account group (`expand_account`), the `account_index` must be generated first via `index_accounts`. This dependency ensures proper linkage between source accounts and supplier records, preventing premature expansion that would void the worksheet.

**Applicability**:  
This rule applies when the target deliverable requires `account_expanded` and the `account_index` is not yet available. It is critical in workflows where account grouping depends on indexed supplier records.

**Observations**:  
- In trajectory **R13**, the step `expand_account` failed with a `candidate_void` error after `index_accounts` was omitted from the tool sequence.  
- The initial missing outputs included `account_index`, indicating a prerequisite gap.  
- The terminal outcome confirmed the failure to meet the required output (`account_expanded`) due to this dependency violation.  

**Unresolved Case**:  
If `account_index` is already present (e.g., from prior supplier processing), `expand_account` may proceed without indexing. However, this scenario is not tested here.  

**Alternative Explanation**:  
The failure could also stem from a missing `source_rows` prerequisite for `expand_account`, but the trajectory’s initial missing outputs explicitly listed `account_index` as unmet, making indexing the primary cause.  

**Citation**:  
Trajectory **R13** (step 4) demonstrates the irreversible failure of `expand_account` without `account_index`, validating the dependency.
</trajectory_skill>