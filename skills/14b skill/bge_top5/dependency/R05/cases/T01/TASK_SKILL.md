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