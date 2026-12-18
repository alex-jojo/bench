---
name: product-delivery-schema
description: |
  High-level workflow for sequential processing leading to product delivery
---

### Product Delivery Workflow Schema  
**Purpose**  
Define a generalized decomposition pattern for product delivery tasks involving sequential processing steps that culminate in delivery acceptance.  

**When to Use**  
Apply this schema to work orders requiring a structured sequence of operations to produce deliverable outputs, regardless of specific tool order or prerequisite details.  

**Inputs / Expected Context**  
- A workpiece with pre-existing materials or outputs (e.g., core, joint, or calibration components).  
- A target acceptance rule requiring sequential processing steps ending in delivery.  

**Workflow**  
1. **Core and Joint Preparation**: Execute tools to prepare foundational components (e.g., forming, treating, activating, or shaping).  
2. **Assembly**: Combine prepared components into an intermediate unit (e.g., assembly station).  
3. **Calibration and Tuning**: Refine the intermediate unit through calibration and tuning steps.  
4. **Packaging**: Package the refined unit into a deliverable product.  
5. **Delivery**: Submit the packaged product for final acceptance using the delivery tool.  

**Verification**  
Confirm all intermediate outputs are available before proceeding to the next step. Validate delivery success by ensuring all required outputs meet the acceptance rule.  

**Constraints / Guardrails**  
- Steps must follow the defined sequence; skipping or reordering may invalidate the workflow.  
- Pre-existing outputs in starting_stock may reduce required processing steps.  
- Single-use processing rules apply: reprocessing existing outputs voids the workpiece.  

**Output**  
A deliverable product meeting the acceptance rule, ready for submission via the delivery tool.
