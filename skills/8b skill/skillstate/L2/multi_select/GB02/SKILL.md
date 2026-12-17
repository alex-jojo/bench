# Packing Policy

- **a** — Include if gift_wrap is true. Skip if gift_wrap is false.

- **b** — Always include.

- **c** — Include if birthday is true. Skip if birthday is false.

- **d** — Include if gift_wrap is true. Include if gift_wrap is false and birthday is true. Skip if otherwise. Unresolved — The exact combination of conditions for 'd' remains uncertain due to inconsistent rewards in similar scenarios (e.g., profile-11: gift_wrap true but reward 0). The full dependency structure is not definitively established.

- **e** — Include if gift_wrap is true. Skip if gift_wrap is false.

- **f** — Include if courier. Always skip.

- **x** — Always skip. Unresolved — The inclusion of 'Brand sticker (x)' is not consistently tied to any specific order attribute across the training data. While it appears in some final boxes, it is not rewarded (reward: 0) in those cases, suggesting it may not be required. However, its presence in some episodes without clear attribute correlation leaves the rule ambiguous. No definitive pattern links 'x' to any of the five attributes (birthday, member, first_order, gift_wrap, courier).

- **y** — Always skip.
