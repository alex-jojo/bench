---
name: use-specific-tool-for-required-output
description: |
  A high-level skill that abstracts the common pattern of using a specific tool to generate a required output that satisfies a deliverable, enabling successful publication.
---

# Use Specific Tool for Required Output

## Purpose  
This skill encapsulates the pattern of applying a single tool to produce a required output that satisfies a deliverable, enabling successful publication.  

## When to Use  
When a task requires a specific tool to generate a precise output (e.g., `account_expanded`, `store_expanded`, `mapped_rows`) that is critical for completing the deliverable and triggering publication.  

## Inputs / Expected Context  
- A **required output** (e.g., `account_expanded`, `store_expanded`, `mapped_rows`)  
- A **specific tool** (e.g., `expand_account`, `map_lines`, `aggregate`) that produces the required output  
- The **deliverable** (e.g., "Store handoff", "Reporting-line detail")  

## Workflow  
1. **Identify the required output** for the deliverable.  
2. **Apply the specific tool** that directly produces the required output (e.g., `expand_account` for `account_expanded`).  
3. **Verify the output** is available in `available_outputs`.  
4. **Publish** the worksheet once the required output is present, as publication depends on its fulfillment.  

## Verification  
- The **required output** is present in `available_outputs`.  
- **Publication** is accepted (`task_success: true`, `correct_submission: true`).  

## Constraints / Guardrails  
- The **tool must directly produce the required output** (no indirect or alternative methods).  
- **Publication is only valid** when the required output is explicitly generated.  
- **Single-use processing** applies: reapplying a tool after it has been used voids the candidate.  

## Output  
A **completed deliverable** achieved by applying the correct tool to generate the required output, ensuring successful publication.
