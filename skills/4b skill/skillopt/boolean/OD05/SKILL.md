

Ordered decisions: if a (This is the customer's first order) is true, label 'Double points'; else if d (merchandise subtotal >= CNY 200) is true, label 'CNY 20 off'; else if e (order includes store-brand item) is true, label 'Free shipping'; else label 'No promotion'

Dependencies: a requires prior_completed_orders=0, d requires merchandise_subtotal_cny_before_discounts_excluding_shipping>=200, e requires product_brands='Includes a store-brand item'

State transitions: a=true → 'Double points'; d=true → 'CNY 20 off'; e=true → 'Free shipping'; all false → 'No promotion'

Selection: option 'Double points' is valid when a is true; 'CNY 20 off' when d is true; 'Free shipping' when e is true; else 'No promotion'
