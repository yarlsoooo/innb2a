load StockFlow.hdl,
output-file sf.out,
output-list itemID%D1.12.1 unitCost%D1.12.1 quantity%D1.12.1 address%D1.12.1 load%D1.12.1 probe%D1.12.1 sequential%D1.12.1 reset%D1.12.1 op%D1.12.1 packSize%D1.12.1 outID%D1.12.1 outCost%D1.12.1 outQuantity%D1.12.1 outAddress%D1.12.1 result%D1.12.1 quotient%D1.12.1 remainder%D1.12.1 found%D1.12.1 overflow%D1.12.1 divZero%D1.12.1;

// step1 reset then probe addr0
set itemID 0, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 0, set sequential 0, set reset 1, set op 0, set packSize 0, tick, tock;
set reset 0, set probe 1, eval, output;

// step2 direct load slot0 id1 cost257 qty255
set load 1, set sequential 0, set address 0, set itemID 1, set unitCost 257, set quantity 255, tick, tock;
// total value op101: 65535 no overflow
set load 0, set probe 1, set op 5, eval, output;

// step3 load slot1 id2 cost1 qty1 -> total 65536
set load 1, set address 1, set itemID 2, set unitCost 1, set quantity 1, tick, tock;
set load 0, set op 5, eval, output;
// weighted average op110: N=65536 D=256 -> q=256 r=0
set op 6, eval, output;

// step5 op010 packSize=0 on slot0 (qty255)
set address 0, set op 2, set packSize 0, eval, output;
// packSize=3
set packSize 3, eval, output;
// packSize=2
set packSize 2, eval, output;

// reset then fill 8 slots sequentially, ids 10..17 qty 1..8
set probe 0, set load 0, set reset 1, tick, tock;
set reset 0, set load 1, set sequential 1, set unitCost 1, set packSize 0, set op 0,
set itemID 10, set quantity 1, tick, tock;
set itemID 11, set quantity 2, tick, tock;
set itemID 12, set quantity 3, tick, tock;
set itemID 13, set quantity 4, tick, tock;
set itemID 14, set quantity 5, tick, tock;
set itemID 15, set quantity 6, tick, tock;
set itemID 16, set quantity 7, tick, tock;
set itemID 17, set quantity 8, tick, tock;
// direct probe slot7
set load 0, set probe 1, set sequential 0, set address 7, eval, output;

// 9th sequential load -> all full, overwrite pointer slot0; id99
set probe 0, set load 1, set sequential 1, set itemID 99, set unitCost 2, set quantity 9, tick, tock;
// direct probe slot0 (expect id99) and slot1 (expect id11)
set load 0, set probe 1, set sequential 0, set address 0, eval, output;
set address 1, eval, output;

// sequential search itemID 11 -> addr1
set probe 1, set sequential 1, set op 0, set itemID 11, eval, output;

// direct loads slot3 id50, slot6 id50
set probe 0, set load 1, set sequential 0, set address 3, set itemID 50, set unitCost 1, set quantity 1, tick, tock;
set address 6, tick, tock;
// search id50 -> lowest addr 3
set load 0, set probe 1, set sequential 1, eval, output;

// next sequential load goes to slot1 (pointer=1, all full)
set probe 0, set load 1, set sequential 1, set itemID 77, tick, tock;
set load 0, set probe 1, set sequential 0, set address 1, eval, output;
// next sequential load goes to slot2
set load 1, set probe 0, set sequential 1, set itemID 88, tick, tock;
set load 0, set probe 1, set address 2, eval, output;

// op111 reserved
set op 7, eval, output;
// probe=0 all zero
set probe 0, eval, output;
