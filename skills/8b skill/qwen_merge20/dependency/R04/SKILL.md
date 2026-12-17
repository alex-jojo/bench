

# Markdown Skill: Work Order Processing Workflow

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to determine available outputs and remaining resources.
2. **Check Required Output**: Identify the target deliverable (e.g., `store_expanded`, `mapped_rows`, `dictionary_attached`).
3. **Follow Conditional Rules**: Execute steps based on the required output and available prerequisites.
4. **Publish When Ready**: Use `publish` only when the worksheet meets the deliverable criteria.

---

## Conditional Rules

### **Rule 1: Direct Expansion for Store/Account/Period**
- **If** the required output is `store_expanded`, `account_expanded`, or `period_expanded`:
  - Apply `expand_store`, `expand_account`, or `expand_period` directly.
  - **Publish immediately** if no further processing is needed (e.g., R01, R02, R03).
  - **Exception**: If nested expansions (e.g., store → period) are required, expand outermost groups first (R08).

### **Rule 2: Dictionary Attachment for Mapping**
- **If** the required output is `dictionary_attached`:
  - Execute `load_dictionary` to attach the account dictionary.
  - **Publish immediately** if no additional steps are needed (R04).
  - **Exception**: If mapping or aggregation is required, load the dictionary first (R05, R06).

### **Rule 3: Mapping Workflow**
- **If** the required output is `mapped_rows`:
  1. Ensure `dictionary_attached` is present (via `load_dictionary`).
  2. Expand `period` to unlock `source_rows` (R05, R10).
  3. Apply `map_lines` to assign reporting lines.
  4. **Publish** once `mapped_rows` is generated.
  - **Exception**: If `source_rows` are already available, skip period expansion (R20).

### **Rule 4: Aggregation for Store Totals**
- **If** the required output is `store_totals`:
  1. Ensure `dictionary_attached` is present.
  2. Execute `map_lines` to generate `mapped_rows`.
  3. Apply `aggregate` to produce `store_totals`.
  4. **Publish** once `store_totals` is available (R07).

### **Rule 5: Avoid Redundant Operations**
- **If** an operation's output is already present in `starting_stock` or `available_outputs`:
  - Reapplying the tool voids the candidate (R14).
  - **Exception**: If the output is incomplete or invalid, reapplication may be necessary (R15).

### **Rule 6: Prerequisite Validation**
- **If** `map_lines` or `expand_period` is required:
  - Ensure `dictionary_attached` is present before applying these tools (R13, R16).
- **If** `expand_account` is required:
  - Ensure `source_rows` and `dictionary_attached` are available (R11).

---

## Unresolved Cases

1. **Nested Expansion Dependency**: 
   - Uncertain if `store_expanded` requires `period_expanded` (R02 vs. R03). 
   - **Evidence**: R02 succeeds without `period_expanded`, but R03 requires it for publication.

2. **Period Expansion Necessity**:
   - Uncertain if `expand_period` is strictly required for `period_expanded` (R18). 
   - **Evidence**: R18 fails without `period_expanded`, but R03 succeeds with it.

3. **Mapping Prerequisites**:
   - Uncertain if `source_rows` alone is sufficient for publication (R20). 
   - **Evidence**: R20 rejects publication despite `source_rows`, suggesting additional steps may be required.

4. **Tool Order Flexibility**:
   - Uncertain if `expand_account` can precede `load_dictionary` (R11 vs. R12). 
   - **Evidence**: R11 fails without `dictionary_attached`, while R12 voids the candidate after `expand_account`.

---

## Output Requirements
- **Publication**: Only valid when the worksheet contains the required deliverable (e.g., `store_expanded`, `mapped_rows`, `dictionary_attached`).
- **Work Unit Costs**: Each tool application costs 1 work unit; insufficient units render actions ineffective.

---

## Notes
- This skill is context-specific to the described task and does not generalize to all scenarios.
- Conflicts between rules are resolved based on evidence from trajectories (e.g., R01 vs. R03). Remaining ambiguities are explicitly noted.