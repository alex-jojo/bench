---
name: structured-tool-sequence-for-output-materialization
description: |
  A high-level pattern for sequentially applying tools to resolve grouping constraints, attach dictionaries, and generate deliverables through systematic workflow composition.
---

# Structured Tool Sequence for Output Materialization  

## Purpose  
A framework for composing lower-level skills by applying tools in a defined sequence to resolve grouping constraints, attach dictionaries, map lines, aggregate data, and publish deliverables.  

## When to Use  
When a work order requires materializing outputs like account_expanded, store_expanded, period_expanded, dictionary_attached, mapped_rows, or store_totals through systematic tool application.  

## Inputs / Expected Context  
- A worksheet with initial data and available outputs  
- Required deliverables (outputs) to be materialized  
- Grouping constraints (account, store, period)  
- Dictionary attachment requirements  

## Workflow  
1. **Group Expansion**: Apply `expand_account`, `expand_store`, or `expand_period` to expose required grouping hierarchies.  
2. **Dictionary Attachment**: Use `load_dictionary` to attach account dictionaries when needed.  
3. **Mapping**: Execute `map_lines` to assign reporting lines to source accounts after dictionary attachment.  
4. **Aggregation**: Use `aggregate` to generate totals for requested grouping keys when needed.  
5. **Publication**: Submit the worksheet for delivery once all required outputs are materialized.  

## Verification  
Confirm the worksheet contains all required outputs (account_expanded, store_expanded, period_expanded, dictionary_attached, mapped_rows, store_totals) and meets deliverable criteria.  

## Constraints / Guardrails  
- Tools must be applied in the correct sequence to ensure dependencies are met.  
- Missing prerequisites (e.g., unexpanded groups, unattached dictionaries) void the candidate.  
- Single-use processing operations permanently void existing candidates if applied incorrectly.  
- "Fewest calls" constraint requires minimal tool application for deliverables.  

## Output  
A materialized worksheet with outputs (account_expanded, store_expanded, period_expanded, dictionary_attached, mapped_rows, store_totals) that meet the requested deliverable criteria.
