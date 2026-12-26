

**Ordered Decision Rules**
1. If `prior_completed_orders == 0 AND order_placement == "app"` (a AND c) → Label: "Double points"
2. If `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 AND product_brands contains store-brand` (d AND e) → Label: "Free shipping"
3. If `membership_status == "Member" AND order_day in ["Saturday", "Sunday"]` (b AND f) → Label: "CNY 20 off"
Default: "No promotion" if none apply

Alternative condition order:
1. If `prior_completed_orders == 0 AND membership_status == "Member"` (a AND b) → Label: "Double points"
2. If `product_brands contains store-brand AND order_day in ["Saturday", "Sunday"]` (e AND f) → Label: "CNY 20 off"
3. If `order_placement == "app" AND merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` (c AND d) → Label: "Free shipping"
Default: "No promotion" if none apply
