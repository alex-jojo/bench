---
name: dependency-r04-r12
description: |
  Ensure dictionary is attached before expanding a group for publication
---

### Dependency R04 R12: Dictionary Attachment Prerequisite  
**Purpose**  
Guarantee the dictionary is attached before expanding a group to prevent candidate voiding during expansion operations.  

**When to Use**  
- When expanding a group (`store`, `account`, or `period`) requires a prerequisite dictionary attachment.  
- When the `load_dictionary` tool must precede expansion operations to avoid irreversible failures.  

**Inputs / Expected Context**  
- A worksheet with base data and required outputs (`base_worksheet`).  
- The dictionary must be supplied in `starting_stock` or explicitly attached via `load_dictionary`.  

**Workflow**  
1. **Attach the dictionary** using `load_dictionary` to ensure it is available for subsequent operations.  
2. [reuse skill: expand-group | when: expand group | provides: expand group]  
3. **Publish** the worksheet if the expanded group output meets the deliverable criteria.  

**Verification**  
- Confirm `dictionary_attached` is present in `available_outputs` before invoking `expand-group`.  
- Validate that the expanded group output (e.g., `store_expanded`) is available for publication.  

**Constraints / Guardrails**  
- **Prerequisite dependency**: `load_dictionary` must succeed before invoking `expand-group`.  
- **Irreversible failure**: Missing dictionary voids the candidate, making recovery impossible.  
- **Single-step requirement**: This skill enforces the dictionary attachment as a prerequisite for group expansion.  

**Output**  
- A worksheet with the dictionary attached and the expanded group output ready for publication.
