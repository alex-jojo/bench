

### Reusable Skill: **Process and Publish Based on Required Output Dependencies**

#### **Supported Rules**
1. **Inspect First**: Begin by using `inspect` to identify available outputs and determine missing prerequisites.  
   - *Applicability*: All trajectories start with `inspect` to validate initial state.  
   - *Counterexample*: R11–R13 failed due to skipping `inspect` or acting on incomplete prerequisites.

2. **Expand Groups for Key Materialization**:  
   - If the required output is `account_expanded`, `period_expanded`, or `store_expanded`, use `expand_account`, `expand_period`, or `expand_store` respectively.  
   - *Applicability*: R01–R03, R08, R10.  
   - *Counterexample*: R13 failed when `expand_store` was applied prematurely without required inputs.

3. **Index Accounts for Mapping**:  
   - If the required output is `account_index`, use `index_accounts` after ensuring `account_expanded` and `dictionary_attached` are available.  
   - *Applicability*: R04, R05, R06, R10.  
   - *Counterexample*: R12 failed due to applying `index_accounts` without `dictionary_attached`.

4. **Map Lines for Reporting**:  
   - If the required output is `mapped_rows`, use `map_lines` after `index_accounts` and `expand_store` (if needed).  
   - *Applicability*: R05, R06, R07, R10.  
   - *Counterexample*: R15 failed due to applying `map_lines` without `index_accounts`.

5. **Aggregate for Totals**:  
   - If the required output is `store_totals`, use `aggregate` after `map_lines` and ensuring grouping keys (period, store, reporting line) are expanded.  
   - *Applicability*: R07, R10.  
   - *Counterexample*: R17 failed due to applying `aggregate` without `map_lines`.

6. **Load Dictionary for Account Mapping**:  
   - If the required output involves account dictionaries (e.g., `dictionary_attached`), use `load_dictionary` early to enable subsequent steps like `index_accounts`.  
   - *Applicability*: R04, R06, R09.  
   - *Counterexample*: R14 failed due to skipping `load_dictionary` before `map_lines`.

7. **Publish Only When Required Output is Available**:  
   - Confirm the required output exists in `available_outputs` before calling `publish`.  
   - *Applicability*: All successful trajectories (R01–R03, R04–R07, R08–R10).  
   - *Counterexample*: R11–R13 failed due to premature or missing outputs.

#### **Unresolved Alternatives**
- **Order of Expansions**: For tasks requiring multiple expansions (e.g., `expand_account`, `expand_period`, `expand_store`), the sequence may vary based on dependencies (e.g., R05 vs. R06).  
- **Dictionary Loading**: Some workflows require `load_dictionary` early (R04, R06), while others assume it’s already supplied (R01, R02).  
- **Aggregation Triggers**: `aggregate` depends on mapped rows and grouping keys, but its placement (before/after `map_lines`) may vary (R07 vs. R10).

#### **Key Observations**
- **Prerequisite Checks**: All successful workflows validate prerequisites via `inspect` before proceeding.  
- **Minimal Steps**: Optimal paths (e.g., R03, R07) avoid redundant steps by reusing existing outputs.  
- **Failure Patterns**: Errors stem from missing prerequisites (e.g., R11–R13) or incorrect tool order (e.g., R15, R17).  

This skill balances efficiency and correctness by prioritizing prerequisite validation and tool ordering based on the required output.