<trajectory_skill id="R03">


### Provisional Skill: **Sequential Expansion for Account Materialization**

**Supported Rules:**  
1. **Expansion Order:** Expand `period`, then `store`, then `account` groups sequentially to unlock required outputs. This order aligns with the "outermost remaining group" constraint, as each expansion opens a nested layer.  
2. **Publish Condition:** Once `account_expanded` is generated, publish the worksheet directly. This avoids unnecessary steps (e.g., `map_lines`, `aggregate`) when the target output is already achieved.  
3. **Prerequisite Dependency:** The base worksheet and starting_stock must include `base_worksheet` to initiate expansions. Missing this precludes any processing.  

**Applicability:**  
Valid for tasks requiring `account_expanded` as the final output, with no downstream aggregation or mapping needed. Requires the initial worksheet to contain unprocessed groups (e.g., period, store, account).  

**Unresolved Cases:**  
- **Alternative Expansion Orders:** The trajectory assumes a specific sequence (period → store → account). Other orders (e.g., store → period → account) might fail if intermediate outputs are not available.  
- **Missing Tools:** Tools like `load_dictionary` or `map_lines` are untested here. Their absence does not invalidate the current path but could be critical in other workflows.  
- **Resource Constraints:** The example uses 4 calls and 4 work units. If work units are limited, skipping non-essential steps (e.g., `inspect`) might be necessary, though this is untested.  

**Evidence-Ruled Out:**  
- Publishing before `account_expanded` is unavailable would fail (observed in step 4, where `account_expanded` is present).  
- Reusing outputs like `base_worksheet` without expansion is insufficient (trajectory steps explicitly expand groups).  

**Untested Possibilities:**  
- Whether expanding only `account` directly (skipping period/store) would work.  
- Using `inspect` to verify outputs before publishing.  
- Handling cases where `account_expanded` is already present in starting_stock.  

**Citation:** Trajectory R03 (synthetic) demonstrates success with this sequence, validating the rules but not generalizing to all scenarios.
</trajectory_skill>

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

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Requirement  
**Supported Rule**: When the target output is `dictionary_attached`, the `load_dictionary` tool must be applied **before** publication. This step is necessary to satisfy the required output, as evidenced by trajectory R09, where `load_dictionary` (step 3) directly produced the required output and enabled successful publication.  

**Applicability**: This rule applies specifically to work orders requiring the `dictionary_attached` output, where the base worksheet already contains the supplier's batch and no prior dictionary attachment exists.  

**Unresolved Cases**:  
- **Alternative Tool Use**: While `load_dictionary` is explicitly required here, other tools (e.g., `index_accounts`) might hypothetically interact with dictionaries in different contexts. However, this trajectory rules out such alternatives for the stated deliverable.  
- **Order Dependency**: The sequence `inspect → expand_account → load_dictionary → publish` worked here, but other valid sequences (e.g., skipping `expand_account`) might exist. The evidence does not confirm or deny this.  

**Caveat**: A single instance cannot establish universal rules. This skill is provisional and applies only to the conditions observed in trajectory R09.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment as a Prerequisite for Batch Indexing

**Supported Rule**:  
To successfully produce the `account_index`, the `load_dictionary` tool must be executed **before** the `index_accounts` tool. This is inferred from the failure of `index_accounts` in the trajectory when the dictionary was not attached.

**Applicability**:  
This rule applies to work orders requiring the `account_index` deliverable. It ensures that the account dictionary is attached to the worksheet prior to building the batch index, as the absence of the dictionary leads to irreversible failure (as observed in trajectory R12).

**Unresolved Cases**:  
- **Alternative Explanation**: The failure of `index_accounts` could theoretically stem from other missing prerequisites (e.g., unexpanded groups like `store_expanded` or `source_rows`). However, the trajectory explicitly shows that `source_rows` and `store_expanded` were available at the time of failure, ruling out these factors.  
- **Untested Possibility**: The dictionary might not be strictly required in all contexts, but this trajectory demonstrates that its absence invalidates the `index_accounts` operation. Further testing is needed to confirm if the dictionary is universally mandatory or context-dependent.

**Observations Cited**:  
- Trajectory R12: `index_accounts` failed with `candidate_void` after `expand_account` and `expand_store` succeeded, but `load_dictionary` was never called.  
- The `starting_stock` lacked `dictionary_attached`, and the `listed_tool_order` included `load_dictionary` but did not execute it.  

**Conclusion**:  
The evidence establishes that `load_dictionary` is a critical prerequisite for `index_accounts`. While alternative explanations exist, the trajectory rules out other missing steps, making this rule provisional yet highly applicable for future tasks.
</trajectory_skill>