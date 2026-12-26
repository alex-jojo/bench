workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Direct Expansion/Indexing**: Use expand_account/expand_store/expand_period when required_output matches their direct results. Verify prerequisites via inspect before expansion.
2. **Dictionary & Mapping**: Load dictionary (load_dictionary) before mapping lines (map_lines) to produce mapped_rows. Ensure source_rows exist before mapping.
3. **Dependency Validation**: Check available_outputs via inspect before applying operations that depend on mapped_rows, account_index, or dictionary_attached.
4. **Avoid Redundancy**: Skip expansions/indexing if required outputs already exist in starting_stock or previous operations.
5. **Order Enforcement**: Aggregate only after mapped_rows is available. Publish only when worksheet meets deliverable requirements.

### Guardrails
- Never expand/store/period without first verifying mapped_rows or account_index via inspect
- Always call load_dictionary before map_lines or any dictionary-dependent operation
- Never re-apply index_accounts if account_expanded is already present
- Never aggregate without confirming mapped_rows exists
- Never publish without final inspection of deliverable completeness