---
name: gift-box-packing-profile-02
description: |
  Gift Box Packing Rules for Profile-02 with Attribute-Driven Inclusion
---

### Purpose
Apply conditional item inclusion logic to a specific profile, leveraging a shared attribute-to-item mapping for core rules and adding profile-specific adjustments.

### When to Use
When packing gift boxes for orders with `birthday`: false, `member`: true, `first_order`: false, `gift_wrap`: false, `courier`: false.

### Inputs / Expected Context
- Order attributes: `gift_wrap`, `first_order`, `birthday`, `member`, `courier`
- Shelf item IDs: `a`, `b`, `c`, `d`, `e`, `f`, `x`, `y`

### Workflow
1. **Check order attributes**: Confirm `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`.  
2. [reuse skill: attribute-to-item-mapping | when: attributes are checked | provides: items based on attributes]  
3. **Profile-specific adjustment**: If `member` is true, pack `x` (Brand sticker) in addition to items from the shared mapping.  
4. **Seal the box**: Ensure the box contains exactly the required items (no extras, no omissions).  

### Verification
- Confirm items from the shared mapping are included as per attribute-to-item-mapping.  
- Verify `x` is added when `member` is true.  
- Ensure no unneeded items are included.  

### Constraints / Guardrails
- Items are required based on at most two attributes.  
- `y` is never required for `gift_wrap` = false (confirmed in R01).  
- `f` is always required for `courier` = true (confirmed in R03).  

### Output
A list of items packed based on evaluated attributes, with no extras or omissions, including profile-specific additions like `x` when `member` is true.
