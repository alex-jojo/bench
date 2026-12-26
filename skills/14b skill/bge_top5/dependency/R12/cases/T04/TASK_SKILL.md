<trajectory_skill id="R02">


### Provisional Skill for Store Handoff Tasks

**Supported Rule:**  
If the required output is `store_expanded`, apply `expand_store` to materialize the store key on records. This action directly produces the needed output and enables publication.

**Applicability:**  
This rule applies when the target is to hand off a worksheet with `store_expanded` and the initial worksheet lacks this output. The trajectory confirms that `expand_store` alone suffices to meet the deliverable, as observed in step 3 where `store_expanded` appeared in `available_outputs` after the expansion.

**Unresolved Cases:**  
- The trajectory included an unnecessary `expand_account` step, which produced `account_expanded` but was not required for the deliverable. This suggests an alternative explanation (e.g., overcautious processing) but is not ruled out by evidence.  
- Whether `expand_account` could ever be necessary for `store_expanded` remains untested in this instance.  

**Evidence:**  
- Trajectory R02: After `expand_store` (step 3), `store_expanded` was available, allowing successful publication (step 4).  
- The `inspect` step (step 1) provided no new information, as the required output was already in the starting stock (`base_worksheet`, `account_index`).  

**Note:** A single example cannot establish that `expand_store` is *always* sufficient or that `expand_account` is *never* needed. Alternative dependencies (e.g., account indexing) may exist in other configurations.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-line Assignment Workflow

**Supported Rule:**  
To deliver original postings with reporting lines assigned, **index_accounts** → **load_dictionary** → **map_lines** is a necessary sequence. This produces `mapped_rows`, enabling publication.  

**Applicability:**  
- **Required Output:** `mapped_rows` (explicitly named in the work order).  
- **Prerequisites:** `source_rows` (supplied in starting_stock), and no prior `account_index` or `dictionary_attached` (initially missing).  
- **Observations from R06:**  
  - `index_accounts` creates `account_index` (step 1).  
  - `load_dictionary` attaches the account dictionary (step 2).  
  - `map_lines` generates `mapped_rows` (step 3).  
  - `publish` succeeds once `mapped_rows` is available (step 4).  

**Unresolved Cases:**  
- **Untested Possibilities:**  
  - Could `expand_account` or `expand_period` be required if `source_rows` lacked account/period details?  
  - Might `inspect` be needed to confirm prerequisites before `map_lines`?  
- **Evidence-Ruled-Out Possibilities:**  
  - **No need for `aggregate`** (target is `mapped_rows`, not `store_totals`).  
  - **No need for expansions** (`account_expanded`, etc., were already in starting_stock).  

**Alternative Explanations:**  
- If `account_index` or `dictionary_attached` were pre-existing, steps 1–2 could be skipped.  
- If `map_lines` failed, `inspect` might reveal missing prerequisites (e.g., incomplete `account_index`).  

**Trajectory Reference:**  
- **R06** confirms the 3-step workflow (index → load → map) achieves the deliverable with minimal calls.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Optimize Store Total Generation with Pre-Expanded Groups

**Supported Rules:**
- **When** the worksheet already contains `account_expanded`, `period_expanded`, `store_expanded`, and `source_rows` (as in trajectory R07), **then** the required steps to generate `store_totals` are:  
  1. `load_dictionary` (to attach the account dictionary)  
  2. `map_lines` (to assign reporting lines to postings)  
  3. `aggregate` (to compute totals by grouping keys)  
  4. `publish` (once `store_totals` is available).  

- **Prerequisites are validated** by checking `available_outputs` before applying operations. For example, `map_lines` requires `source_rows` and `account_index` (already present in starting_stock).  

- **Redundant expansions** (`expand_account`, `expand_period`, `expand_store`) are **ruled out** if their outputs are already in `starting_stock`, as in R07.  

**Applicability:**  
This sequence applies when the deliverable is `store_totals`, and the worksheet includes all pre-expanded groups and source data. It avoids unnecessary expansions and reuses supplied outputs to minimize calls.  

**Unresolved Cases:**  
- If `account_index` or `source_rows` are missing, `load_dictionary` or `map_lines` might fail, requiring additional steps.  
- Alternative groupings in `aggregate` (e.g., different keys) could alter the required workflow.  

**Evidence:**  
- Trajectory R07 successfully used this sequence with 4 calls (optimal).  
- Observations confirm `store_totals` was generated after `map_lines` and `aggregate`, with no need to re-expand groups.  

**Key Constraint:**  
A failed publication (e.g., missing `store_totals`) would require diagnosing whether `map_lines` or `aggregate` was incomplete, not the expansion steps.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Expand Store Group After Mapping**

**Supported Rule:**  
To successfully expand a store group (`expand_store`), the worksheet must first have completed the `map_lines` operation, which produces `mapped_rows`. This is inferred from the failure in trajectory **R11**, where `expand_store` was attempted before `map_lines`, leading to an irreversible void. The system likely requires `mapped_rows` as a prerequisite for expanding groups, as mapping prepares the data structure for aggregation or expansion.

**Applicability:**  
- **Required for `expand_store`:** If `mapped_rows` is not present, `expand_store` will fail (as observed in R11).  
- **Order Dependency:** `map_lines` must precede `expand_store` in the workflow to avoid voiding the candidate.  

**Unresolved Cases:**  
- Whether `expand_store` could succeed if `map_lines` is skipped but `source_rows` are otherwise valid (e.g., if mapping is not strictly required). This remains untested in the provided trajectory.  
- Whether other operations (e.g., `index_accounts` or `load_dictionary`) indirectly satisfy prerequisites for `expand_store`.  

**Evidence from R11:**  
- Attempting `expand_store` with available outputs `["account_index", "base_worksheet", "dictionary_attached"]` (but no `mapped_rows`) resulted in a void.  
- The system’s feedback rules out `expand_store` as a valid action in this state, confirming the dependency on `mapped_rows`.  

**Alternative Explanations (Unruled Out):**  
- The failure might also depend on untested conditions, such as missing `source_rows` or incomplete `account_index` data. However, the trajectory does not confirm these as the root cause.  

**Actionable Insight:**  
Always perform `map_lines` before `expand_store` to ensure the worksheet meets the prerequisite state for expanding groups.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Expand Store/Period Groups and Map Lines for Source Rows**

#### **Supported Rules**
1. **Prerequisite Expansions**:  
   - To generate `source_rows`, expand `store` and `period` groups first (via `expand_store` and `expand_period`).  
   - These expansions unlock structural data needed for mapping.  
   - *Observation*: In trajectory **R20**, `source_rows` became available after `expand_period` (step 3), confirming this dependency.  

2. **Mapping as a Mandatory Step**:  
   - `map_lines` must be applied after expansions to assign reporting lines to postings, producing `mapped_rows`.  
   - *Observation*: In **R20**, `mapped_rows` were generated (step 4), but `source_rows` were already present in the worksheet. This suggests `map_lines` may not always be required for `source_rows`, but it is critical for downstream outputs like `store_totals`.  

3. **Publication Requirements**:  
   - `source_rows` alone are insufficient for publication if the deliverable requires structured data (e.g., validated mappings or totals).  
   - *Observation*: In **R20**, `source_rows` were present at step 3, but publication failed. This implies additional validation (e.g., `map_lines` or `aggregate`) may be required depending on the deliverable’s exact specifications.  

---

#### **Unresolved Cases**
- **Aggregation Necessity**:  
  - *Untested possibility*: If the deliverable only requires `source_rows`, `aggregate` might be optional.  
  - *Evidence rules out*: In **R20**, `aggregate` was applied but did not resolve the publication failure, suggesting it may not align with the deliverable’s needs.  

- **Dictionary Dependency**:  
  - *Untested possibility*: `load_dictionary` might be optional if the supplier’s batch already contains necessary account mappings.  
  - *Evidence rules out*: In **R20**, `load_dictionary` was required to unlock `dictionary_attached`, which is likely a prerequisite for `map_lines`.  

---

#### **Alternative Explanations**
- The failure in **R20** could stem from incomplete validation of `source_rows` (e.g., missing fields like signed amounts) rather than missing steps.  
- The deliverable might implicitly require `mapped_rows` or `store_totals` alongside `source_rows`, even if not explicitly stated.  

---

#### **Applicability**
- **Always**: Expand `store` and `period` groups, load the dictionary, and map lines to generate `mapped_rows`.  
- **Sometimes**: Aggregate only if the deliverable requires `store_totals`.  
- **Never**: Skip `aggregate` if the deliverable is strictly `source_rows`.  

*Trajectory ID*: R20  
*Observations*: `source_rows` became available after `expand_period`, but publication failed despite `mapped_rows` and `store_totals` being generated.
</trajectory_skill>