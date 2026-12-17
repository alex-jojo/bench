

# Markdown Skill: Task Execution for Financial Reporting Workflows

## Application Procedure
1. **Inspect** the worksheet to identify available outputs and remaining resources.
2. **Determine the required deliverable** (e.g., `store_expanded`, `mapped_rows`, `dictionary_attached`).
3. **Follow conditional rules** based on the deliverable and available outputs.
4. **Publish** when the deliverable is fully materialized and no further processing is needed.

---

## Conditional Rules

### **Rule 1: Direct Expansion for `store_expanded`**
- **If** the deliverable is `store_expanded` and no other group expansions are needed:
  - Apply `expand_store`.
  - **Publish** immediately after `store_expanded` is generated.
  - **Unresolved**: If multiple group expansions (e.g., `account_expanded`) are required, additional steps may be needed (see R03, R18).

### **Rule 2: Direct Expansion for `period_expanded`**
- **If** the deliverable is `period_expanded`:
  - Apply `expand_period`.
  - **Publish** after `period_expanded` is generated.
  - **Unresolved**: If other expansions (e.g., `store_expanded`) are required, their necessity depends on the base worksheet configuration (see R01).

### **Rule 3: Direct Expansion for `account_expanded`**
- **If** the deliverable is `account_expanded` and `account_index` is present:
  - Apply `expand_account` after `inspect`.
  - **Publish** once `account_expanded` is available.
  - **Unresolved**: If `period_expanded` is also required, its inclusion may be optional (see R02).

### **Rule 4: Dictionary Attachment for `dictionary_attached`**
- **If** the deliverable is `dictionary_attached` and `account_index` is present:
  - Apply `load_dictionary` immediately after `inspect`.
  - **Publish** once `dictionary_attached` is generated.
  - **Unresolved**: If `dictionary_attached` is already in `starting_stock`, this rule is bypassed (see R04, R19).

### **Rule 5: Mapping Workflow for `mapped_rows`**
- **If** the deliverable is `mapped_rows`:
  - Apply `load_dictionary` (prerequisite for `map_lines`).
  - Apply `expand_store` to generate `source_rows`.
  - Apply `map_lines` to produce `mapped_rows`.
  - **Publish** once `mapped_rows` is available.
  - **Unresolved**: If `source_rows` is already present, `expand_store` may be skipped (see R10, R16).

### **Rule 6: Aggregation for `store_totals`**
- **If** the deliverable is `store_totals`:
  - Apply `load_dictionary` (prerequisite for `map_lines`).
  - Apply `map_lines` to generate `mapped_rows`.
  - Apply `aggregate` to produce `store_totals`.
  - **Publish** once `store_totals` is available.
  - **Unresolved**: If `mapped_rows` is already present, `map_lines` may be skipped (see R07, R17).

### **Rule 7: Source Rows via Group Expansion**
- **If** the deliverable is `source_rows` and `period_expanded` is present:
  - Apply `expand_account` and `expand_store` in sequence.
  - **Publish** immediately after `source_rows` appears in `available_outputs`.
  - **Unresolved**: If `source_rows` is already available, further expansions are unnecessary (see R08, R20).

### **Rule 8: Account Index via Store Expansion**
- **If** the deliverable is `account_index`:
  - Apply `expand_store` to generate `source_rows`.
  - Apply `index_accounts` to produce `account_index`.
  - **Publish** once `account_index` is available.
  - **Unresolved**: If `source_rows` is missing, `expand_store` is required (see R09).

### **Rule 9: Prerequisite Validation**
- **If** any tool requires a prerequisite (e.g., `map_lines` needs `source_rows` or `dictionary_attached`):
  - Verify the prerequisite is in `available_outputs` via `inspect`.
  - If missing, apply the required tool to generate it.
  - **Unresolved**: Missing prerequisites (e.g., `account_index`) may void the candidate (see R11, R15).

### **Rule 10: Avoid Redundant Operations**
- **If** the deliverable is already met (e.g., `store_expanded` is present):
  - Skip unnecessary steps (e.g., `expand_account`, `map_lines`).
  - **Publish** directly.
  - **Unresolved**: Overlapping steps (e.g., `expand_period` and `expand_store`) may be optional (see R03, R20).

---

## Unresolved Cases
1. **Multiple Group Expansions**: If `store_expanded` and `account_expanded` are both required, the order of expansions (e.g., `expand_store` vs. `expand_account`) is unclear (see R03, R02).
2. **Prerequisite Dependencies**: Some tools (e.g., `expand_account`) may require unlisted prerequisites (e.g., `base_worksheet` or metadata) (see R11, R13).
3. **Irreversible Failures**: If a tool fails (e.g., `load_dictionary`), the workflow is voided, but the exact cause (e.g., missing `index_accounts`) is not definitively identified (see R12, R14).
4. **Direct vs. Indirect Paths**: Whether `source_rows` can be generated without group expansions (e.g., via `base_worksheet`) remains untested (see R20).

---

## Notes
- **Failed submissions** are only evidence for the observed case and do not generalize (e.g., `map_lines` failure in R15 does not confirm a universal rule).
- **Generalization**: Rules are instance-specific; workflows with different starting_stock or deliverables may require adjustments.
- **Optimization**: Prioritize direct publication when deliverables are already available (e.g., `store_expanded` in R03).