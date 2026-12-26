# Packing Policy

- **a** — Include if (birthday || first_order). Skip if !(birthday || first_order).

- **b** — Always include.

- **c** — Include if order.birthday = true. Skip if order.birthday = false.

- **d** — When gift_wrap is true, Include d, observed reward 1 for first use in cases where gift_wrap is true (e.g., GB05-010, R08, R09, R13). When gift_wrap is false, Skip d, observed 0 reward in cases where gift_wrap is false (e.g., GB05-002, R01, R04, R14, R15).

- **e** — Include if gift_wrap: true. Skip if gift_wrap: false.

- **f** — When gift_wrap is true, Include 'f' (Extra cushioning pad). When gift_wrap is false, Skip 'f' (Extra cushioning pad).

- **x** — Always skip.

- **y** — Always skip.
