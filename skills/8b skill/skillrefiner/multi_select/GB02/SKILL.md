---
name: gb02-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence to determine required items.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- **When gift_wrap is true**, pack **e** (Decorative ribbon) and **f** (Extra cushioning pad) for courier delivery. 
- **When courier is true**, pack **f** (Extra cushioning pad). 
- **When first_order is true**, pack **a** (Tea), **b** (Cookies), and **x** (Brand sticker). 
- **When birthday is true**, pack **c** (Birthday card). 
- **Exclude d** (Tasting sample) when birthday and gift_wrap are both true. 
- **Exclude y** (Coaster) unless gift_wrap is true (unresolved condition). 
- **Exclude e** (Decorative ribbon) when gift_wrap is false (confirmed by R14). 

## Unresolved conditions
- **Item d** (Tasting sample): Required only when first_order is true (R04) but excluded in R03 when birthday and gift_wrap are true. 
- **Item y** (Coaster): No confirmed inclusion conditions; packed in R02 but excluded in R04. 
- **Item x** (Brand sticker): Required only when first_order is true (R15), but packed in R01 with first_order false (unrewarded). 

## Conflicts resolved
- **Birthday card (c)**: Required when birthday is true (R08, R11), but excluded in R20 when birthday is true and gift_wrap is true. This suggests gift_wrap may override birthday requirements, but no conclusive evidence exists. 
- **Extra cushioning pad (f)**: Required for courier (R05, R14) and gift_wrap (R02, R17). 

## Actions
Use `pack(item)` for required items and `seal()` when the box contains exactly one unit of every required item and no others.
