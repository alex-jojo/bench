<trajectory_skill id="R04">


**Provisional Skill:**  
When the `dictionary_attached` output is present, the `index_accounts` tool directly produces the required `account_index` output, fulfilling the deliverable. This is confirmed by the trajectory where `index_accounts` was applied after `dictionary_attached` was available, resulting in successful publication.  

**Observed Conditions:**  
- The `dictionary_attached` output is a prerequisite for `index_accounts`.  
- Applying `index_accounts` when `dictionary_attached` is present generates `account_index` (required output).  
- The trajectory uses only 2 calls (inspect + index_accounts + publish), aligning with the goal of minimizing calls.  

**Tested vs. Untested Possibilities:**  
- **Tested:** `index_accounts` produces `account_index` when `dictionary_attached` is available.  
- **Untested:** Could another tool (e.g., `map_lines` or `aggregate`) indirectly generate `account_index`? The tool descriptions explicitly state only `index_accounts` produces `account_index`, ruling out alternative methods.  

**Alternative Explanations:**  
- The `dictionary_attached` output might have been derived from a different process, but the trajectory assumes it is preloaded.  
- The `publish` step succeeds because `account_index` is explicitly required, not because of implicit conditions.  

**Resolving Uncertainty:**  
The evidence confirms `index_accounts` is the sole valid pathway for `account_index` when `dictionary_attached` is present. No other tool or step in the trajectory achieves this, making the skill robust for this instance.
</trajectory_skill>

<trajectory_skill id="R06">


**Provisional Skill:**  
**"Assign reporting lines to source accounts via dictionary loading, indexing, and mapping."**  

**Observations establish:**  
- The sequence `load_dictionary → index_accounts → map_lines` produces `mapped_rows` (required output) with 100% success in this trajectory.  
- `publish` was accepted after `mapped_rows` was generated, confirming the worksheet met the deliverable.  

**Untested possibility vs. ruled-out:**  
- **Ruled out:** Using `aggregate` or `expand_*` tools (e.g., `store_expanded`) before `map_lines` would violate the "only missing processing needed" rule, as these are unrelated to reporting-line assignment.  
- **Untested:** Alternative mappings (e.g., using `map_lines` without `index_accounts`) could theoretically work, but this trajectory confirms `index_accounts` is necessary for valid mappings.  

**Alternative explanations preserved:**  
- The success of `map_lines` might depend on the dictionary's structure, which is not fully specified here.  
- `publish` could fail in other cases due to missing prerequisites (e.g., `dictionary_attached` not being present), but this trajectory confirms all dependencies were met.  

**Applicability:**  
This skill applies to work orders requiring reporting-line assignment when a dictionary and account index are available.
</trajectory_skill>

<trajectory_skill id="R09">


**Provisional Skill:**  
**Rule:** The `load_dictionary` tool must be applied when the required output is `dictionary_attached`, as confirmed by the trajectory.  

**Observations:**  
- After `load_dictionary` (step 3), the process score increased to **0.5**, and `dictionary_attached` was added to available outputs.  
- Publishing (step 4) succeeded with a **1.0 process score**, indicating the worksheet met the deliverable.  

**Tested Possibility:**  
- The sequence `inspect → expand_period → load_dictionary → publish` is valid for this task, as it achieved the required output and publication.  

**Untested Possibility:**  
- Whether `expand_period` is strictly required before `load_dictionary` remains unverified. The trajectory includes it, but alternative paths (e.g., skipping `expand_period`) could also work if the dictionary is loaded directly.  

**Alternative Explanations:**  
- The `process_score` increase after `load_dictionary` might reflect partial progress toward the deliverable, not full completion.  
- The success of `publish` could depend on other unobserved factors (e.g., `source_rows` or `account_index`), though they were not explicitly used in this trajectory.  

**Citation:** Trajectory `R09` (steps 3–4), with `dictionary_attached` achieved via `load_dictionary` and `publish` accepted.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**Observations establish** that the `expand_account` tool successfully expands the account group (producing `account_expanded`), but the `load_dictionary` tool fails with an irreversible candidate void, ending the work order.  

**Rules derived from evidence**:  
1. **`load_dictionary` cannot be reapplied** once the dictionary is already attached (as indicated by the initial `dictionary_attached` in `starting_stock`). Attempting it again voids the candidate, ruling out its necessity in this context.  
2. **`expand_account` is valid** when applied, as it produces `account_expanded` without violating constraints.  

**Untested possibility**:  
The failure of `load_dictionary` might stem from an incorrect parameter (e.g., mismatched dictionary version), not from the dictionary being already attached. The initial `dictionary_attached` in `starting_stock` could have been redundant, but this remains unconfirmed.  

**Alternative explanations preserved**:  
- The `load_dictionary` failure could result from a tool-specific error (e.g., invalid input) rather than a state conflict.  
- The `account_expanded` output might still require further processing (e.g., `map_lines` or `aggregate`) to fulfill the deliverable `source_rows`, which was not completed.  

**Applicability**:  
- Use `expand_account` when expanding account groups is required.  
- Avoid reapplying `load_dictionary` if the dictionary is already attached.  
- Further steps (e.g., `map_lines`, `aggregate`) may be needed to complete the deliverable.
</trajectory_skill>

<trajectory_skill id="R17">


**Provisional Skill:**  
After indexing accounts (`index_accounts`), the required output `mapped_rows` must be generated via `map_lines` rather than `aggregate`.  

**Observations Establish:**  
- The trajectory attempted `aggregate` after `index_accounts`, which resulted in a **candidate void** (`operation.status`: "candidate_void").  
- The required output `mapped_rows` is produced by `map_lines`, not `aggregate` (as `aggregate` generates `store_totals`).  
- The initial `dictionary_attached` and `account_index` are correctly available, but `map_lines` was not executed.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Using `aggregate` to generate `mapped_rows` (though `aggregate` produces `store_totals`, not `mapped_rows`).  
- **Ruled Out:** `aggregate` cannot fulfill the target deliverable (`mapped_rows`), as its output (`store_totals`) is unrelated to the task.  

**Alternative Explanations:**  
- The failure to use `map_lines` might stem from missing prerequisites (e.g., unprocessed `source_rows` or unexpanded groups like `store_expanded`).  
- The `aggregate` failure could also reflect a misalignment between the task’s grouping keys and the available data.  

**Applicability:**  
This skill applies to work orders requiring `mapped_rows` as the deliverable, where `aggregate` is irrelevant. Always prioritize `map_lines` after `index_accounts` and ensure `dictionary_attached` is present.
</trajectory_skill>