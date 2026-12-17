# Packing Policy

- **a** — Always include.

- **b** — Include if gift_wrap is true or first_order is true. Always skip. Unresolved — Conflicting evidence in case R09 (gift_wrap: false, first_order: false, birthday: true) where 'b' was included despite none of the conditions being met.

- **c** — Include if birthday and gift_wrap. Always skip.

- **d** — Include if member. Always skip.

- **e** — Include if gift_wrap. Always skip.

- **f** — Include if courier. Always skip.

- **x** — Always skip.

- **y** — Always include.
