---
name: OD-od06-h16
description: |
  The order was placed on Saturday (fact f), and the customer is a member (fact b). The three conditions must use all six facts. The first condition that evaluates to true is **Saturday (f)**, which triggers the \"Free shipping\" promotion. The user submitted \"Double points\" but it was incorrect, indicating that the correct promotion is not tied to membership or store-brand items.
---

The order was placed on Saturday (fact f), and the customer is a member (fact b). The three conditions must use all six facts. The first condition that evaluates to true is **Saturday (f)**, which triggers the "Free shipping" promotion. The user submitted "Double points" but it was incorrect, indicating that the correct promotion is not tied to membership or store-brand items. 

**Skill**: If the order is placed on Saturday (f), apply "Free shipping".  
**Unresolved Alternative**: If the promotion for Saturday is "CNY 20 off" instead, the correct label would differ.  
**Instance Guidance**: Prior orders (a) and app channel (c) are irrelevant here. The key is Saturday (f) and store-brand item (e) may overlap with other conditions, but only Saturday triggers "Free shipping" in this case.
