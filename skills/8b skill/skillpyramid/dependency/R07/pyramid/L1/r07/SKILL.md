---
name: dependency-r07-r07
description: |
  Delivers store_totals using prerequisite group expansions and account indexing
---

### Store Totals Delivery

**Purpose**  
Produces `store_totals` by leveraging foundational group expansions and account indexing as prerequisites for mapping and aggregation.

**When to Use**  
When workflows require generating store-level totals from source data, after ensuring period, account, and store groups are expanded and accounts are indexed.

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- Starting_stock containing `source_rows` and any pre-attached dictionaries  
- No pre-existing expanded groups or indexes  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: expanding groups and indexing accounts | provides: period_expanded, account_expanded, store_expanded, account_index]  
2. Map lines (`map_lines`) to generate `mapped_rows`  
3. Aggregate (`aggregate`) to produce `store_totals`  
4. Publish (`publish`) the final worksheet  

**Verification**  
Confirm `store_totals` is present in `available_outputs` and all prerequisite outputs (`period_expanded`, `account_expanded`, `store_expanded`, `account_index`) are available before aggregation.  

**Constraints / Guardrails**  
- Must execute group expansion/indexing prerequisite first (single-use processing)  
- Cannot be reused once applied (irreversible processing)  
- Requires sufficient work units (minimum 4 calls)  
- Failure to complete prerequisite steps voids the candidate  

**Output**  
Provides the `store_totals` deliverable through a standardized workflow that reuses foundational operations for consistency and efficiency.
