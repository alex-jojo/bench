---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Core Rules
### 1. Expansion Prerequisites
- To generate **store_expanded**, execute **expand_store** (Trace R09/R01). If **store_expanded** is in starting_stock, skip this step.
- To generate **period_expanded**, execute **expand_period** (Trace R09/R02). If **period_expanded** is in starting_stock, skip this step.
- To generate **account_expanded**, execute **expand_account** **only if** it is not in starting_stock (Trace R09/R05). **expand_account** requires **dictionary_attached** or **account_index** as prerequisites (Trace R09/R13).

### 2. Mapping and Aggregation
- **map_lines** requires **dictionary_attached** and **source_rows** (Traces R09/R15, R09/R16). If **source_rows** is missing, **map_lines** voids the candidate (Trace R09/R15).
- **aggregate** requires **mapped_rows** as a prerequisite (Trace R09/R17). If **mapped_rows** is not present, **aggregate** voids the candidate.

### 3. Dictionary and Indexing
- **load_dictionary** produces **dictionary_attached** and is a prerequisite for **map_lines** (Traces R09/R06, R09/R10). If **dictionary_attached** is in starting_stock, skip this step.
- **index_accounts** requires **account_expanded** (Trace R09/R14). If **account_expanded** is missing, **index_accounts** voids the candidate.

### 4. Deliverable-Specific Rules
- For **store_expanded** deliverable: Execute **expand_store** (Trace R09/R01). No other steps required.
- For **mapped_rows** deliverable: Sequence **load_dictionary** → **map_lines** (Traces R09/R06, R09/R10). If **source_rows** is missing, **map_lines** fails (Trace R09/R15).
- For **store_totals** deliverable: Sequence **load_dictionary** → **map_lines** → **aggregate** (Trace R09/R07). **aggregate** is mandatory (Trace R09/R07).
- For **dictionary_attached** deliverable: Execute **load_dictionary** (Trace R09/R04). No other steps required.

### 5. Terminal Acceptance
- Publication succeeds **only if** all required outputs are in available_outputs (Trace R09/R19). Missing **dictionary_attached** or **mapped_rows** causes failure (Traces R09/R19, R09/R17).
- If **expand_period** fails, check if outermost groups (e.g., **store_expanded**) were expanded first (Trace R09/R11). This dependency is unresolved but observed in failures.

## Key Observations
- **Conflicting dependencies**: Expand_period may require prior expansion of outer groups (Trace R09/R11), but no explicit rule enforces this (Trace R09/R08).
- **Unresolved conditions**: Publication may require **dictionary_attached** even if other outputs are present (Trace R09/R19). No alternative path tested.
- **Prerequisite enforcement**: Operations like **map_lines** and **aggregate** strictly require their prerequisites (Traces R09/R15, R09/R17). Skipping them voids the candidate.
