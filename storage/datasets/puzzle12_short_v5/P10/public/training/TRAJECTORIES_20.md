# P10 training histories

Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1. Observe the full board after each click. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g3] B[g1] C[g3] D[g1] E[g2] F[g2] G[g2] H[g1] I[g3]

## H01

Start 111011111. Goal 100001010. Budget 8.

- 111011111 click I gives 111011100.
- 111011100 click E gives 111001100.
- 111001100 click G gives 111001010.
- 111001010 click C gives 100001010.

Terminal reward 1.

## H02

Start 111011111. Goal 100001010. Budget 8.

- 111011111 click I gives 111011100.
- 111011100 click H gives 111011110.
- 111011110 click E gives 111001110.
- 111001110 click C gives 100001110.
- 100001110 click G gives 100001010.

Terminal reward 1.

## H03

Start 111011111. Goal 100001010. Budget 8.

- 111011111 click I gives 111011100.
- 111011100 click E gives 111001100.
- 111001100 click G gives 111001010.
- 111001010 click H gives 111001000.
- 111001000 click C gives 100001000.
- 100001000 click H gives 100001010.

Terminal reward 1.

## H04

Start 111011111. Goal 100001010. Budget 8.

- 111011111 click G gives 111011011.
- 111011011 click H gives 111011001.
- 111011001 click C gives 100011001.
- 100011001 click E gives 100001001.
- 100001001 click I gives 100001000.
- 100001000 click H gives 100001010.

Terminal reward 1.

## H05

Start 111011111. Goal 100001010. Budget 8.

- 111011111 click B gives 101011111.
- 101011111 click D gives 101111111.
- 101111111 click F gives 101110111.
- 101110111 click I gives 101110100.
- 101110100 click E gives 101101100.
- 101101100 click D gives 101001100.
- 101001100 click G gives 101001010.
- 101001010 click C gives 100001010.

Terminal reward 1.

## H06

Start 111011111. Goal 100001010. Budget 8.

- 111011111 click I gives 111011100.
- 111011100 click C gives 100011100.
- 100011100 click G gives 100011010.
- 100011010 click E gives 100001010.

Terminal reward 1.

## H07

Start 111011111. Goal 100001010. Budget 8.

- 111011111 click B gives 101011111.
- 101011111 click I gives 101011100.
- 101011100 click C gives 100011100.
- 100011100 click G gives 100011010.
- 100011010 click E gives 100001010.

Terminal reward 1.

## H08

Start 111011111. Goal 100001010. Budget 8.

- 111011111 click D gives 111111111.
- 111111111 click I gives 111111100.
- 111111100 click D gives 111011100.
- 111011100 click C gives 100011100.
- 100011100 click G gives 100011010.
- 100011010 click E gives 100001010.

Terminal reward 1.

## H09

Start 111011111. Goal 100001010. Budget 8.

- 111011111 click B gives 101011111.
- 101011111 click I gives 101011100.
- 101011100 click E gives 101001100.
- 101001100 click G gives 101001010.
- 101001010 click B gives 111001010.
- 111001010 click C gives 100001010.

Terminal reward 1.

## H10

Start 111011111. Goal 100001010. Budget 8.

- 111011111 click G gives 111011011.
- 111011011 click C gives 100011011.
- 100011011 click I gives 100011000.
- 100011000 click H gives 100011010.
- 100011010 click B gives 110011010.
- 110011010 click E gives 110001010.
- 110001010 click C gives 111001010.
- 111001010 click C gives 100001010.

Terminal reward 1.

## H11

Start 111011111. Goal 100001010. Budget 4.

- 111011111 click G gives 111011011.
- 111011011 click I gives 111011000.
- 111011000 click D gives 111111000.
- 111111000 click I gives 111111011.

Terminal reward 0.

## H12

Start 111011111. Goal 100001010. Budget 5.

- 111011111 click G gives 111011011.
- 111011011 click I gives 111011000.
- 111011000 click C gives 100011000.
- 100011000 click G gives 100011100.
- 100011100 click H gives 100011110.

Terminal reward 0.

## H13

Start 111011111. Goal 100001010. Budget 6.

- 111011111 click I gives 111011100.
- 111011100 click C gives 100011100.
- 100011100 click A gives 000011100.
- 000011100 click E gives 000001100.
- 000001100 click G gives 000001010.
- 000001010 click C gives 011001010.

Terminal reward 0.

## H14

Start 111011111. Goal 100001010. Budget 7.

- 111011111 click G gives 111011011.
- 111011011 click I gives 111011000.
- 111011000 click B gives 101011000.
- 101011000 click C gives 100011000.
- 100011000 click G gives 100011100.
- 100011100 click G gives 100011010.
- 100011010 click D gives 100111010.

Terminal reward 0.

## H15

Start 111011111. Goal 100001010. Budget 8.

- 111011111 click B gives 101011111.
- 101011111 click I gives 101011100.
- 101011100 click E gives 101001100.
- 101001100 click E gives 101010100.
- 101010100 click G gives 101010010.
- 101010010 click B gives 111010010.
- 111010010 click E gives 111001010.
- 111001010 click B gives 101001010.

Terminal reward 0.

## H16

Start 111011111. Goal 100001010. Budget 4.

- 111011111 click I gives 111011100.
- 111011100 click D gives 111111100.
- 111111100 click I gives 111111111.
- 111111111 click C gives 100111111.

Terminal reward 0.

## H17

Start 111011111. Goal 100001010. Budget 5.

- 111011111 click D gives 111111111.
- 111111111 click C gives 100111111.
- 100111111 click A gives 000111111.
- 000111111 click C gives 011111111.
- 011111111 click B gives 001111111.

Terminal reward 0.

## H18

Start 111011111. Goal 100001010. Budget 6.

- 111011111 click D gives 111111111.
- 111111111 click A gives 011111111.
- 011111111 click C gives 000111111.
- 000111111 click G gives 000111011.
- 000111011 click H gives 000111001.
- 000111001 click F gives 000110001.

Terminal reward 0.

## H19

Start 111011111. Goal 100001010. Budget 7.

- 111011111 click I gives 111011100.
- 111011100 click E gives 111001100.
- 111001100 click H gives 111001110.
- 111001110 click F gives 111000110.
- 111000110 click C gives 100000110.
- 100000110 click G gives 100000010.
- 100000010 click C gives 111000010.

Terminal reward 0.

## H20

Start 111011111. Goal 100001010. Budget 8.

- 111011111 click B gives 101011111.
- 101011111 click D gives 101111111.
- 101111111 click C gives 100111111.
- 100111111 click C gives 111111111.
- 111111111 click F gives 111110111.
- 111110111 click C gives 100110111.
- 100110111 click E gives 100101111.
- 100101111 click F gives 100100111.

Terminal reward 0.
