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