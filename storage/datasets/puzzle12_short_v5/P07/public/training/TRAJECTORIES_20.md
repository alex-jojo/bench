# P07 training histories

Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1. Observe the full board after each click. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g2] B[g3] C[g1] D[g3] E[g3] F[g2] G[g1] H[g2] I[g1]

## H01

Start 110101000. Goal 100001000. Budget 8.

- 110101000 click I gives 110101001.
- 110101001 click D gives 110001001.
- 110001001 click B gives 100001001.
- 100001001 click I gives 100001000.

Terminal reward 1.

## H02

Start 110101000. Goal 100001000. Budget 8.

- 110101000 click C gives 111101000.
- 111101000 click D gives 111001000.
- 111001000 click A gives 001001000.
- 001001000 click C gives 000001000.
- 000001000 click A gives 100001000.

Terminal reward 1.

## H03

Start 110101000. Goal 100001000. Budget 8.

- 110101000 click C gives 111101000.
- 111101000 click H gives 111101010.
- 111101010 click D gives 111001010.
- 111001010 click B gives 101001010.
- 101001010 click C gives 100001010.
- 100001010 click H gives 100001000.

Terminal reward 1.

## H04

Start 110101000. Goal 100001000. Budget 8.

- 110101000 click F gives 110100000.
- 110100000 click I gives 110100001.
- 110100001 click F gives 110101001.
- 110101001 click D gives 110001001.
- 110001001 click H gives 110001010.
- 110001010 click B gives 100001010.
- 100001010 click H gives 100001000.

Terminal reward 1.

## H05

Start 110101000. Goal 100001000. Budget 8.

- 110101000 click C gives 111101000.
- 111101000 click E gives 111111000.
- 111111000 click D gives 111011000.
- 111011000 click A gives 001011000.
- 001011000 click E gives 001101000.
- 001101000 click D gives 001001000.
- 001001000 click C gives 000001000.
- 000001000 click A gives 100001000.

Terminal reward 1.

## H06

Start 110101000. Goal 100001000. Budget 8.

- 110101000 click F gives 110100000.
- 110100000 click D gives 110000000.
- 110000000 click B gives 100000000.
- 100000000 click F gives 100001000.

Terminal reward 1.

## H07

Start 110101000. Goal 100001000. Budget 8.

- 110101000 click I gives 110101001.
- 110101001 click D gives 110001001.
- 110001001 click A gives 000001001.
- 000001001 click A gives 100001001.
- 100001001 click I gives 100001000.

Terminal reward 1.

## H08

Start 110101000. Goal 100001000. Budget 8.

- 110101000 click C gives 111101000.
- 111101000 click A gives 001101000.
- 001101000 click D gives 001001000.
- 001001000 click C gives 000001000.
- 000001000 click A gives 100001000.

Terminal reward 1.

## H09

Start 110101000. Goal 100001000. Budget 8.

- 110101000 click I gives 110101001.
- 110101001 click G gives 110101101.
- 110101101 click B gives 100101101.
- 100101101 click H gives 100101110.
- 100101110 click D gives 100001110.
- 100001110 click G gives 100001010.
- 100001010 click H gives 100001000.

Terminal reward 1.

## H10

Start 110101000. Goal 100001000. Budget 8.

- 110101000 click C gives 111101000.
- 111101000 click D gives 111001000.
- 111001000 click E gives 111111000.
- 111111000 click A gives 001111000.
- 001111000 click E gives 001101000.
- 001101000 click D gives 001001000.
- 001001000 click C gives 000001000.
- 000001000 click A gives 100001000.

Terminal reward 1.

## H11

Start 110101000. Goal 100001000. Budget 4.

- 110101000 click F gives 110100000.
- 110100000 click B gives 100100000.
- 100100000 click A gives 000100000.
- 000100000 click H gives 000100010.

Terminal reward 0.

## H12

Start 110101000. Goal 100001000. Budget 5.

- 110101000 click C gives 111101000.
- 111101000 click B gives 101101000.
- 101101000 click E gives 101111000.
- 101111000 click H gives 101111010.
- 101111010 click C gives 100111010.

Terminal reward 0.

## H13

Start 110101000. Goal 100001000. Budget 6.

- 110101000 click C gives 111101000.
- 111101000 click D gives 111001000.
- 111001000 click H gives 111001010.
- 111001010 click C gives 110001010.
- 110001010 click G gives 110001110.
- 110001110 click C gives 111001110.

Terminal reward 0.

## H14

Start 110101000. Goal 100001000. Budget 7.

- 110101000 click C gives 111101000.
- 111101000 click E gives 111111000.
- 111111000 click G gives 111111100.
- 111111100 click D gives 111011100.
- 111011100 click H gives 111011110.
- 111011110 click I gives 111011111.
- 111011111 click B gives 101011111.

Terminal reward 0.

## H15

Start 110101000. Goal 100001000. Budget 8.

- 110101000 click I gives 110101001.
- 110101001 click G gives 110101101.
- 110101101 click B gives 100101101.
- 100101101 click C gives 101101101.
- 101101101 click A gives 001101101.
- 001101101 click E gives 001111101.
- 001111101 click A gives 101111101.
- 101111101 click I gives 101111100.

Terminal reward 0.

## H16

Start 110101000. Goal 100001000. Budget 4.

- 110101000 click C gives 111101000.
- 111101000 click B gives 101101000.
- 101101000 click E gives 101111000.
- 101111000 click G gives 101111100.

Terminal reward 0.

## H17

Start 110101000. Goal 100001000. Budget 5.

- 110101000 click I gives 110101001.
- 110101001 click G gives 110101101.
- 110101101 click A gives 000101101.
- 000101101 click E gives 000111101.
- 000111101 click G gives 000111001.

Terminal reward 0.

## H18

Start 110101000. Goal 100001000. Budget 6.

- 110101000 click I gives 110101001.
- 110101001 click D gives 110001001.
- 110001001 click H gives 110001010.
- 110001010 click G gives 110001110.
- 110001110 click A gives 000001110.
- 000001110 click G gives 000001010.

Terminal reward 0.

## H19

Start 110101000. Goal 100001000. Budget 7.

- 110101000 click F gives 110100000.
- 110100000 click C gives 111100000.
- 111100000 click B gives 101100000.
- 101100000 click C gives 100100000.
- 100100000 click D gives 100000000.
- 100000000 click C gives 101000000.
- 101000000 click I gives 101000001.

Terminal reward 0.

## H20

Start 110101000. Goal 100001000. Budget 8.

- 110101000 click I gives 110101001.
- 110101001 click A gives 000101001.
- 000101001 click G gives 000101101.
- 000101101 click E gives 000111101.
- 000111101 click B gives 110111101.
- 110111101 click F gives 110110101.
- 110110101 click E gives 110100101.
- 110100101 click B gives 100100101.

Terminal reward 0.
