# Packing Policy

- **a** — Include a (Tea) as it is required in all successful packing scenarios. Supporting buckets: GB12-004, R02, R05, R06, R08, R13, R14, R15, R17, R18, R19.

- **b** — Always include.

- **c** — When birthday is true, Include 'c' (Birthday card) with observed reward 1. When birthday is false, Skip 'c' (Birthday card) with observed reward 0.

- **d** — Include if first_order: true or gift_wrap: true. Always skip.

- **e** — When gift_wrap is true, Include 'e' (Decorative ribbon). When gift_wrap is false, Skip 'e' (Decorative ribbon).

- **f** — When courier is true, Include 'f' (Extra cushioning pad), observed reward 1 for valid first pack.

- **x** — Always skip. When unresolved, No cases found where 'x' was required; all instances of packing 'x' resulted in zero reward, indicating it is never required.

- **y** — Always skip.
