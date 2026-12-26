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