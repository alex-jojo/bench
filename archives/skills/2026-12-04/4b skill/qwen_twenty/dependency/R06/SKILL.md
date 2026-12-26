<trajectory_skill id="R01">


**Provisional Skill:**  
The trajectory establishes that **expanding the account group (`expand_account`)** and **publishing** directly fulfills the deliverable when the required output is `account_expanded`.  

**Observations:**  
- After `expand_account`, `account_expanded` is added to available outputs (Step 2).  
- Publishing is accepted (Step 4) because the worksheet meets the deliverable (`account_expanded` is present).  
- No additional steps (e.g., `aggregate`, `load_dictionary`) are required in this case.  

**Tested vs. Untested Possibilities:**  
- **Tested:** `expand_account` → `account_expanded` → `publish` is a valid, efficient path.  
- **Untested:** Alternative tools (e.g., `aggregate` or `map_lines`) could theoretically produce `account_expanded`, but the evidence does not confirm this. The trajectory does not include such steps, leaving their applicability unresolved.  

**Alternative Explanations:**  
- The success of `expand_account` might depend on the worksheet’s initial state (e.g., `base_worksheet` containing the necessary data).  
- The publication could rely on `account_expanded` being the sole required output, not other metrics like `store_totals`.  

**Rules:**  
- **Applicable:** `expand_account` produces `account_expanded`, which satisfies the deliverable.  
- **Ruled Out:** Missing prerequisites (e.g., `dictionary_attached`) do not invalidate the workflow in this case.  

**Unresolved Cases:**  
- Whether other tools (e.g., `load_dictionary`) are necessary for `account_expanded` in different contexts.  
- Whether `publish` can be triggered without explicitly inspecting the worksheet after processing.
</trajectory_skill>

<trajectory_skill id="R02">


**Provisional Skill:**  
**Rule:** Expanding the period group (`expand_period`) directly produces the required output `period_expanded`, which satisfies the work order's target of "materializing the period key on records." This allows publication without requiring additional expansions (e.g., `expand_account`).  

**Observations:**  
- The trajectory successfully completed the work order in 4 calls (minimum 3), with `period_expanded` achieved via `expand_period` (step 3).  
- `expand_account` was executed but not required for the final output, as the required output (`period_expanded`) was already met.  
- Publication (`publish`) was accepted after `period_expanded` was added to available outputs, confirming the rule.  

**Untested Possibility:**  
Could alternative operations (e.g., `aggregate` or `map_lines`) achieve `period_expanded` without `expand_period`? The evidence does not rule this out, as the trajectory only tested `expand_period`.  

**Ruled Out:**  
`expand_account` is not necessary for the required output (`period_expanded`) in this case, as the work order was completed successfully after `expand_period` alone.  

**Alternative Explanation:**  
The success of the task could also depend on the order of operations (e.g., `inspect` first to confirm available outputs), but the critical step remains `expand_period` → `period_expanded` → `publish`.  

**Trajectory ID:** R02  
**Key Outputs:** `period_expanded` (required), `publish` (accepted).
</trajectory_skill>

<trajectory_skill id="R03">


**Provisional Skill:**  
Expanding the store group (`expand_store`) directly materializes the `store_expanded` output required for publication, as demonstrated in trajectory `R03`.  

**Observations Establish:**  
- The `store_expanded` output becomes available after step 3 (`expand_store`), enabling successful publication (step 4).  
- The required output (`store_expanded`) is explicitly tied to the `expand_store` tool, as no other tool in the trajectory produces it.  
- The publication is accepted (`publication_accepted`) when `store_expanded` is present, confirming its sufficiency for the deliverable.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Whether expanding account or period groups (`expand_account`, `expand_period`) is necessary for `store_expanded` in other contexts. This trajectory does not require them, but their absence does not invalidate the skill.  
- **Ruled-Out:** The necessity of `expand_account` or `expand_period` in this instance. The successful publication occurs without them, and their inclusion does not improve efficiency (minimum total calls: 4).  

**Alternative Explanations:**  
- `store_expanded` might depend on prior steps (e.g., `load_dictionary` or `index_accounts`), but the trajectory shows these are not required here.  
- The `publish` tool’s acceptance could depend on other outputs (e.g., `source_rows`), but the terminal success confirms `store_expanded` is sufficient.  

**Rule Applicability:**  
- **Always:** `expand_store` produces `store_expanded` when applied.  
- **Never:** `expand_account` or `expand_period` are required for `store_expanded` in this instance.  
- **Conditional:** `publish` succeeds if `store_expanded` is present, regardless of other outputs.
</trajectory_skill>

<trajectory_skill id="R04">


**Provisional Skill:**  
The trajectory confirms that the `index_accounts` tool directly produces the required `account_index` output when applied to the base worksheet with the attached dictionary. This establishes that **using `index_accounts` on the supplied inputs** is sufficient to meet the deliverable, bypassing the need for intermediate expansions (e.g., `expand_account`, `expand_period`, `expand_store`) or mappings.  

**Observed Conditions:**  
- The `account_index` is generated successfully in step 2 via `index_accounts`, validated in step 3.  
- The required output (`account_index`) is achieved in 2 steps (vs. the minimum total calls of 2), with no irreversibility or failure.  
- The `dictionary_attached` input is explicitly required for `index_accounts` to function, as its absence would invalidate the tool’s application.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could alternative tools (e.g., `map_lines` or `aggregate`) indirectly generate `account_index` through chaining? The trajectory does not explore this, as the deliverable is fulfilled directly by `index_accounts`.  
- **Ruled Out:** Expanding accounts (`expand_account`) or periods (`expand_period`) is unnecessary here, as the trajectory skips these steps without compromising the outcome.  

**Alternative Explanations:**  
- The `dictionary_attached` might have been redundant, but its inclusion is critical for `index_accounts` to map source accounts to supplier keys.  
- The `publish` step succeeds immediately after `index_accounts`, confirming no further processing is required for submission.  

**Rule Applicability:**  
- **Always:** `index_accounts` produces `account_index` when applied to `base_worksheet` and `dictionary_attached`.  
- **Never:** Expansions (e.g., `expand_account`) are irrelevant for this deliverable.  

**Trajectory ID:** R04  
**Key Observation:** The direct application of `index_accounts` achieves the target output with minimal steps, validating its standalone utility.
</trajectory_skill>

<trajectory_skill id="R05">


**Provisional Skill:**  
Assign reporting lines to source accounts via `index_accounts`, `expand_store`, and `map_lines`, followed by `publish` to deliver `mapped_rows`.  

**Observations Establish:**  
- The trajectory successfully completes the task in 4 calls (minimum required) by:  
  1. **`index_accounts`**: Builds the account index (required for mapping).  
  2. **`expand_store`**: Opens the store group (critical for contextualizing source rows).  
  3. **`map_lines`**: Assigns reporting lines to source accounts (fulfills the deliverable).  
  4. **`publish`**: Submits the worksheet with `mapped_rows` as the required output.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out**: Expanding account (`expand_account`) or period (`expand_period`) groups was unnecessary here. The `store_expanded` output alone sufficed to enable mapping without additional expansions.  
- **Untested**: Could `map_lines` have been applied directly to `source_rows` without first expanding the store? The trajectory assumes store expansion is required for contextual mapping, but this dependency is not explicitly validated in the evidence.  

**Alternative Explanations:**  
- The success of `map_lines` might depend on the `dictionary_attached` output (from `load_dictionary`), which was present in the starting stock. However, the trajectory did not explicitly call `load_dictionary`, implying it was pre-attached.  
- The `store_totals` output (from `aggregate`) was not used, suggesting aggregation was irrelevant to this task.  

**Rules Preserved:**  
- Only necessary tools are applied (no redundant expansions).  
- `publish` is triggered only when `mapped_rows` is present.  
- Single-use processing avoids invalidating prior steps.  

**Trajectory ID:** R05  
**Key Evidence:** Terminal `task_success` with `mapped_rows` and `process_score` of 1.0 confirms the skill’s validity.
</trajectory_skill>

<trajectory_skill id="R06">


**Provisional Skill:**  
The trajectory demonstrates that loading the account dictionary (`load_dictionary`), building the account index (`index_accounts`), and mapping lines (`map_lines`) in sequence directly produces the required output `mapped_rows` for the "Reporting-line detail" work order. This sequence is validated by the successful publication of the worksheet (`publish`) after these steps, with no irreversibility or failure in intermediate operations.  

**Observed Conditions:**  
- `load_dictionary` was applied first, attaching the account dictionary (critical for `index_accounts`).  
- `index_accounts` used the dictionary to link source accounts to supplier records.  
- `map_lines` assigned reporting lines to source accounts, producing `mapped_rows` (the required output).  
- `publish` succeeded, confirming the worksheet met the deliverable.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Using `expand_account` or `expand_period` (e.g., to drill down into groups) could alternatively prepare data for mapping, but the trajectory did not require them. The evidence does not rule out their potential utility in other contexts.  
- **Ruled-Out:** Expanding groups (`expand_account`, `expand_period`, `expand_store`) was unnecessary here, as the mapping tool (`map_lines`) directly operated on `source_rows` without requiring hierarchical expansion.  

**Alternative Explanations:**  
- The success of `map_lines` might depend on the dictionary being preloaded (`load_dictionary`), but the trajectory confirms this prerequisite was met.  
- The single example does not generalize to all cases (e.g., workflows requiring expansions), but the evidence explicitly supports the sequence in this instance.  

**Key Rule:**  
`map_lines` requires `account_index` and `dictionary_attached` to assign reporting lines, and these dependencies were fulfilled in the trajectory.
</trajectory_skill>

<trajectory_skill id="R07">


**Provisional Skill:**  
The sequence of operations `index_accounts`, `map_lines`, and `aggregate` is sufficient to produce the required output `store_totals` when the initial available outputs include `account_expanded`, `period_expanded`, and `store_expanded`. This sequence avoids the need for explicit expansion of account or period groups, as their expanded states are already present in the starting stock.  

**Observations:**  
- **Confirmed Rule:** `index_accounts` must precede `aggregate` to build the account index, which is a prerequisite for aggregation.  
- **Confirmed Rule:** `map_lines` is required to assign reporting lines before aggregation.  
- **Ruled Out:** Expansion of account (`expand_account`) or period (`expand_period`) groups is unnecessary, as their expanded states (`account_expanded`, `period_expanded`) are already available in the starting stock.  
- **Untested Possibility:** The necessity of `expand_store` (to access `store_expanded`) is unverified, as its presence in the starting stock allows aggregation to proceed without explicit expansion.  

**Alternative Explanations:**  
- The availability of `store_expanded` in the starting stock may bypass the need for `expand_store`, but this remains untested.  
- The success of the task could alternatively rely on `store_expanded` being pre-expanded, even if `expand_store` was not explicitly called.  

**Trajectory ID:** R07  
**Key Steps:** `index_accounts` → `map_lines` → `aggregate` → `publish` (4 calls, optimal).
</trajectory_skill>

<trajectory_skill id="R08">


**Provisional Skill:**  
Expanding account, period, and store groups (`expand_account`, `expand_period`, `expand_store`) enables publication of the required deliverable (`source_rows`) when the worksheet contains the necessary pre-existing outputs (e.g., `account_index`, `dictionary_attached`).  

**Observed Conditions:**  
- After expanding these three groups, `source_rows` became available in `available_outputs`, allowing successful publication (`publish`).  
- The terminal outcome confirmed the deliverable was met with `task_success`: `true` and `correct_submission`: `true`.  

**Tested vs. Ruled-Out Possibilities:**  
- **Tested:** Expanding account, period, and store groups sufficed to meet the deliverable without requiring additional tools like `map_lines` or `aggregate`.  
- **Ruled-Out:** No need for `map_lines` (which would generate `mapped_rows`) or `aggregate` (which would generate `store_totals`) in this case, as `source_rows` were already present.  

**Unresolved Cases:**  
- Alternative paths (e.g., using `load_dictionary` first) could also yield valid results, but the trajectory did not explore them.  
- The success of this trajectory does not universally apply to all cases; other scenarios might require different combinations of tools.  

**Preserved Alternative Explanations:**  
- The availability of `source_rows` after expansions could depend on the specific data structure of the worksheet, not just the tools used.  
- The `publish` tool’s acceptance might rely on the presence of `source_rows` and other pre-existing outputs, which were already provided in the starting stock.
</trajectory_skill>

<trajectory_skill id="R09">


**Provisional Skill:**  
To attach the account dictionary for a work order requiring `dictionary_attached`, the `load_dictionary` tool must be explicitly called. This is supported by the trajectory where `load_dictionary` was executed (step 3), resulting in `dictionary_attached` being added to available outputs, which enabled successful publication (step 4).  

**Observed Conditions:**  
- The `load_dictionary` tool is the only method to produce `dictionary_attached` in the worksheet.  
- The publication succeeded only after `dictionary_attached` was present, confirming its necessity for the deliverable.  

**Tested Possibility:**  
The tool `load_dictionary` is required to attach the dictionary. No alternative tool in the provided interface achieves this.  

**Untested Possibility:**  
Could the dictionary be attached without explicitly calling `load_dictionary` (e.g., via a hidden or undocumented method)? The evidence does not rule this out, as the interface’s toolset is limited to the listed operations.  

**Alternative Explanation:**  
The success of the task could rely on pre-existing dictionary data in `starting_stock`, but the trajectory shows `dictionary_attached` was not initially present, necessitating the explicit call to `load_dictionary`.
</trajectory_skill>

<trajectory_skill id="R10">


**Provisional Skill:**  
The trajectory establishes that the required output `mapped_rows` is achieved by sequentially applying `expand_period`, `index_accounts`, `expand_store`, and `map_lines`, followed by `publish`. The successful publication (`task_success: true`) confirms that the worksheet meets the deliverable criteria.  

**Observed Rules:**  
1. **Order of Operations:** `expand_period` must precede `index_accounts` (step 1 → step 2), as `index_accounts` relies on `period_expanded` (available after step 1).  
2. **Prerequisite Availability:** `map_lines` requires `account_index` and `store_expanded` (available after steps 2 and 3).  
3. **Publication Condition:** `publish` is triggered only when `mapped_rows` is produced (step 4), which is validated by the terminal `task_success`.  

**Untested Possibility:**  
Could `expand_account` be used instead of `expand_store` to achieve the same result? The trajectory does not test this alternative, as `store_expanded` is explicitly required for `map_lines` (step 4).  

**Ruled Out:**  
- `aggregate` is unnecessary here, as the deliverable requires `mapped_rows`, not aggregated totals (`store_totals`).  
- `load_dictionary` is already attached (`dictionary_attached` in starting stock), so it is not re-applied.  

**Alternative Explanations:**  
- The success could theoretically result from a different sequence of tools (e.g., `expand_store` before `expand_period`), but the trajectory’s step order aligns with the required dependencies.  
- The `process_score` reaching 1.0 suggests optimal steps, but no formal proof exists to exclude other valid paths.  

**Trajectory ID:** R10  
**Key Observation:** The workflow correctly applies tools in dependency order, producing `mapped_rows` and triggering publication.
</trajectory_skill>

<trajectory_skill id="R11">


**Provisional Skill:**  
The trajectory establishes that the `expand_period` tool is critical for materializing the period key, but its application in this instance resulted in a candidate void, indicating a failure to meet prerequisites or an invalid operation.  

**Observed Conditions:**  
- The `expand_period` action was attempted (step 4), but it triggered an irreversible failure (`candidate_void`), ending the work order.  
- The required output `period_expanded` was not achieved, and the terminal state confirmed the task failed (`task_success`: false).  
- The `expand_period` tool is single-use, and reapplication or missing prerequisites (e.g., unexposed period groups) void the candidate.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** The period group might have been exposed but not properly linked to the worksheet’s structure, preventing `expand_period` from succeeding.  
- **Ruled Out:** The period group was not exposed, or the operation was applied after prior expansion (violating single-use rules).  

**Alternative Explanations:**  
- The `expand_period` tool may have failed due to insufficient data (e.g., missing period records) rather than a tool-specific error.  
- The failure could stem from an unmet dependency (e.g., unresolved account indexing) rather than the tool itself.  

**Rules Supported:**  
- Applying `expand_period` without an exposed period group voids the candidate.  
- A failed `publish` after incomplete processing (e.g., missing `period_expanded`) results in a scrapped order.  

**Trajectory ID:** R11  
**Key Observation:** The failure to expand the period group directly invalidated the deliverable, highlighting the necessity of proper prerequisite checks before tool application.
</trajectory_skill>

<trajectory_skill id="R12">


**Provisional Skill:**  
The `index_accounts` tool requires the `dictionary_attached` output to be present before it can be applied. The trajectory demonstrates that attempting to use `index_accounts` without `dictionary_attached` resulted in a `candidate_void` failure, confirming that `dictionary_attached` is a prerequisite.  

**Observations:**  
- The `index_accounts` tool was called in step 4 but failed, ending the work order.  
- The `dictionary_attached` output was not present in the available outputs at the time of the call.  
- The failure was classified as an irreversible failure (`candidate_void`), indicating the tool could not proceed without its prerequisites.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested possibility:** Could `index_accounts` function without `dictionary_attached` if the supplier’s batch already contains the necessary data?  
- **Ruled-out case:** The tool’s failure in the trajectory confirms that `dictionary_attached` is required for `index_accounts` to succeed.  

**Alternative Explanations:**  
- The failure might have been due to missing prerequisites (e.g., `source_rows` or `store_expanded`), but the tool’s description explicitly ties it to the dictionary.  
- The supplier’s batch may have included implicit data, but the system enforces explicit dependency on `dictionary_attached`.  

**Rules Supported:**  
- `index_accounts` requires `dictionary_attached` to be present.  
- Applying a tool with missing prerequisites voids the candidate and ends the order.  

**Trajectory ID:** R12  
**Key Step:** Step 4 (`index_accounts`) failed due to missing `dictionary_attached`.
</trajectory_skill>

<trajectory_skill id="R13">


**Provisional Skill:**  
The trajectory establishes that applying `expand_store` under the recorded conditions results in a candidate void, ending the order. This rules out the possibility of successfully expanding the store group (producing `store_expanded`) without violating constraints.  

**Observed Conditions:**  
- `expand_store` was attempted but caused an irreversible failure (`candidate_voided: true`), terminating the order.  
- The required output `store_expanded` was not achieved, despite the initial availability of `base_worksheet` and `dictionary_attached`.  
- The failure occurred after `expand_account` succeeded, suggesting the issue lies in the store group's state or prerequisites.  

**Un-tested Possibility vs. Ruled-Out Case:**  
- **Ruled Out:** `expand_store` can be applied without voiding the candidate (e.g., if the store group is exposed or prerequisites are met).  
- **Un-tested:** Whether alternative paths (e.g., using `aggregate` or `map_lines` directly) could achieve `store_expanded` without expanding the store group.  

**Alternative Explanations:**  
- The store group may not be exposed, making `expand_store` invalid.  
- Missing prerequisites (e.g., `account_index` or `period_expanded`) could prevent successful expansion, though the trajectory does not explicitly confirm this.  

**Applicability:**  
This skill applies to scenarios where `expand_store` is attempted but fails due to unmet conditions, necessitating alternative workflows for `store_expanded`.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**Rule**: The `load_dictionary` tool must be called exactly once. Reapplying it after the dictionary is already attached voids the candidate and ends the order.  

**Applicability**:  
- The trajectory shows that `load_dictionary` was called (step 4), but the dictionary was already in the starting stock (`dictionary_attached`). Reapplying it caused an irreversible failure (`candidate_void`), confirming the rule.  
- This rules out the possibility of safely reattaching the dictionary after it is already attached.  

**Untested Possibility**:  
- Could the dictionary be reloaded without voiding the candidate (e.g., via a different tool or workflow)? The evidence does not confirm this; the failure occurred in this instance.  

**Alternative Explanation**:  
- The failure might stem from a conflict between the preloaded dictionary and the tool’s logic, not a universal rule. However, the trajectory’s outcome strongly supports the rule that `load_dictionary` must be called only once.  

**Citation**: Trajectory `R14`, step 4 (`load_dictionary` failure).
</trajectory_skill>

<trajectory_skill id="R15">


**Provisional Skill:**  
The tool `map_lines` requires the presence of `source_rows` in the worksheet to execute successfully. The trajectory demonstrates that attempting `map_lines` without `source_rows` results in a candidate void, confirming that `source_rows` is a prerequisite.  

**Observations:**  
- **Tested Rule:** `map_lines` fails when `source_rows` is missing (trajectory step 4).  
- **Rule Eliminated:** `map_lines` does not require `store_expanded` or `account_index` for execution (no evidence of success with these).  
- **Untested Possibility:** `source_rows` might be generated by an unperformed step (e.g., `expand_store`), but the trajectory does not confirm this.  
- **Alternative Explanation:** The failure could stem from a missing dependency unrelated to `source_rows`, but the tool’s documentation explicitly ties `map_lines` to `source_rows`.  

**Applicability:**  
- **Supported Rule:** `map_lines` must have `source_rows` available.  
- **Unresolved Case:** Whether `source_rows` is implicitly generated by other tools (e.g., `expand_store`) remains unverified.  

**Trajectory ID:** R15  
**Key Step:** Step 4 (`map_lines`) failed due to missing `source_rows`.
</trajectory_skill>

<trajectory_skill id="R16">


**Provisional Skill:**  
The trajectory establishes that applying `map_lines` when the required output is `store_totals` (produced by `aggregate`) leads to a candidate void, ruling out this approach. The evidence confirms that `map_lines` is incompatible with the deliverable's requirement for aggregated totals.  

**Observed Rules:**  
1. **`map_lines` is invalid for this deliverable**: The attempt to use `map_lines` (step 4) resulted in a candidate void, confirming it cannot produce `store_totals` as required.  
2. **`aggregate` is the correct tool for `store_totals`**: The required output (`store_totals`) is explicitly tied to the `aggregate` tool, which was not used in this trajectory.  

**Untested Possibility:**  
Whether `aggregate` can be applied directly without prior `map_lines` (e.g., if `source_rows` are already mapped) remains untested. The trajectory did not attempt this path, leaving it as an unresolved case.  

**Alternative Explanation:**  
The failure of `map_lines` might stem from missing prerequisites (e.g., unexpanded `account` or `period` groups), but the trajectory’s `available_outputs` after step 3 included `account_expanded` and `period_expanded`, suggesting these were present. Thus, the failure is more likely due to `map_lines`’s incompatibility with the deliverable’s goal, not missing data.  

**Applicability:**  
This skill applies to work orders requiring `store_totals` as the deliverable, where `map_lines` should be avoided in favor of `aggregate`.
</trajectory_skill>

<trajectory_skill id="R17">


**Provisional Skill:**  
The `aggregate` tool cannot be applied directly without first ensuring `mapped_rows` are available, as its use in this trajectory voided the candidate.  

**Observations:**  
- The `aggregate` operation failed (status: `candidate_void`) when executed, ending the order.  
- `mapped_rows` (required output) was never produced, as the trajectory skipped `map_lines` and attempted aggregation prematurely.  
- `account_index` was generated via `index_accounts`, but this alone was insufficient to satisfy the aggregation’s prerequisites.  

**Tested vs. Untested:**  
- **Ruled out:** Aggregation requires `mapped_rows` as a prerequisite. The failure confirms that `aggregate` cannot proceed without this output.  
- **Untested:** Whether expanding account/period/store groups (`expand_account`, `expand_period`, `expand_store`) first would resolve the aggregation issue. The trajectory did not test this alternative.  

**Alternative Explanations:**  
- The failure might stem from incorrect grouping keys in `aggregate`, not the absence of `mapped_rows`.  
- The `dictionary_attached` (present in starting stock) could have influenced mapping, but this was not verified.  

**Applicability:**  
- **Rule:** Always apply `map_lines` before `aggregate` to ensure `mapped_rows` are available.  
- **Unresolved Case:** The role of `expand_account`/`expand_period` in enabling aggregation remains unexplored.  

**Trajectory ID:** R17  
**Key Step:** Step 4 (`aggregate`) caused task failure due to missing `mapped_rows`.
</trajectory_skill>

<trajectory_skill id="R18">


**Provisional Skill:**  
The required output `store_expanded` must be explicitly generated by applying the `expand_store` tool, as its absence leads to publication rejection despite partial expansions.  

**Observations Establish:**  
- **Confirmed:** `expand_account` and `expand_period` are valid intermediate steps (successfully applied in steps 2 and 3).  
- **Confirmed:** `store_expanded` is a required output for publication (not present in the final worksheet, causing `publish` to fail).  
- **Confirmed:** `expand_store` is necessary to generate `store_expanded`, but it was not executed in this trajectory.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether alternative tools (e.g., `aggregate` or `map_lines`) could indirectly produce `store_expanded` without explicit `expand_store`.  
- **Ruled-Out:** Using only `expand_account` and `expand_period` is insufficient for publication, as `store_expanded` remains unmaterialized.  

**Alternative Explanations:**  
- The failure could stem from missing prerequisites (e.g., `dictionary_attached` or `account_index` not being fully utilized).  
- `store_expanded` might depend on additional unperformed steps (e.g., `map_lines` or `aggregate`) that were not executed in this trajectory.  

**Applicability:**  
- **Rule:** `store_expanded` is required for publication; it must be generated via `expand_store`.  
- **Exception:** If `store_expanded` is already present in the starting stock, `expand_store` may be optional.  

**Trajectory ID:** `R18`  
**Key Step:** `publish` failed due to missing `store_expanded`, which was not generated by `expand_store`.
</trajectory_skill>

<trajectory_skill id="R19">


**Provisional Skill:**  
The trajectory establishes that expanding the store group (`expand_store`) is a necessary but insufficient step for generating the required `account_index`. The `index_accounts` tool must be explicitly applied after expanding relevant groups (e.g., store, account, or period) to produce the `account_index`.  

**Observed Rules:**  
1. **`expand_store` is required**: The trajectory includes `expand_store` in the listed tool order, and its output (`store_expanded`) is available in the worksheet after step 2.  
2. **`publish` fails without `account_index`**: The attempt to publish (step 4) was rejected, confirming that `account_index` is a required output for the deliverable.  
3. **Single-use processing**: Applying `expand_store` (step 2) does not void the candidate, but subsequent steps (e.g., `publish`) fail due to missing prerequisites.  

**Untested Possibility**:  
Whether expanding other groups (e.g., `expand_account` or `expand_period`) is required before `index_accounts` remains untested. The trajectory only expands the store, and the failure to generate `account_index` could be due to missing prerequisites (e.g., unexpanded accounts or periods).  

**Alternative Explanation**:  
The failure to publish might also result from incomplete mapping (`mapped_rows`) or aggregation (`store_totals`), but the required output `account_index` is explicitly missing, ruling out these as the primary cause.  

**Citation**: Trajectory `R19` (steps 2–4), observations from `inspect` and `publish` actions.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Preserve `source_rows` before publication.**  
The observations establish that the terminal publication was rejected because `source_rows` was not present in the available outputs. The trajectory applied `map_lines`, which replaced `source_rows` with `mapped_rows`, violating the requirement to deliver "one original posting per row with its period, store, source account and signed amount." This confirms that `source_rows` must be explicitly preserved (not overwritten) to meet the deliverable.  

### Distinguished Possibilities:  
- **Tested (ruled out):** Applying `map_lines` invalidates `source_rows`, leading to publication rejection. The trajectory’s use of `map_lines` directly caused the failure.  
- **Untested (alternative explanation):** Could `source_rows` be implicitly generated by the `base_worksheet` without explicit processing? The initial `starting_stock` includes `base_worksheet`, but the trajectory’s steps replaced `source_rows` with `mapped_rows`, suggesting `source_rows` is not inherently present in the base worksheet.  

### Resolved Cases:  
- The required output `source_rows` must be explicitly retained, not overwritten by tools like `map_lines`.  
- The publication failure was caused by the absence of `source_rows`, not by other factors (e.g., insufficient work units or invalid grouping).  

### Unresolved Cases:  
- Whether `source_rows` is derived from the `base_worksheet` without explicit processing remains unverified.  
- The role of `aggregate` in preserving `source_rows` is unclear, as it produces `store_totals` instead.  

### Key Rule:  
**`source_rows` must be preserved in available outputs before publication.**  
This applies to all instances where the deliverable explicitly requires `source_rows` as a raw output.
</trajectory_skill>