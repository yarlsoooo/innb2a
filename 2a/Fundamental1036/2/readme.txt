COMP1036 Coursework 2026-2027 - Custom Arithmetic and Stock Control Systems
==========================================================================
Student: <fill in your student ID and name>

Design policy: prefer the standard built-in chips
-------------------------------------------------
Every function that a standard chip already provides is implemented with that
built-in chip.  The two projects together therefore need only 17 .hdl files;
there are no re-implementations of comparators, decoders, multiplexers,
registers, zero tests or masks.
  * comparison (less / equal)          -> built-in ALU (ng / zr flags)
  * sign bit / zero tests              -> built-in ALU (ng / zr)
  * write-address 3-to-8 decoding      -> built-in DMux8Way (in = true)
  * data registers (id, cost, qty)     -> built-in Register (qty zero-extended)
  * valid bits                         -> built-in Bit
  * selecting and output gating        -> built-in Mux16 / Mux8Way16 / Mux4Way16
  * addition, increment, inversion     -> built-in Add16 / Inc16 / Not16
  * constant one                       -> built-in Inc16 applied to constant 0
Hand-written helper chips are kept only where no built-in equivalent exists:
exact 18-bit adder and overflow detector (Add16 discards its carry), 0x7FFF
constant, 16x8 multiplier, restoring divider, priority encoder, narrow muxes,
3-bit register and 16<->8 bit bus converters.

Files in this folder
--------------------
Project 1 (CustomALU.hdl):
    CustomALU.hdl   top-level chip
    Add18.hdl       18-bit exact adder (sign-extended datapath)
    Ovf18.hdl       exact-overflow / saturation-direction detector
    Cmp16.hdl       signed "less" and equality (one built-in ALU + sign rule)
    Const16.hdl     0x7FFF constant for saturation (no built-in constant chip)

Project 2 (StockFlow.hdl):
    StockFlow.hdl   top-level chip
    SfAdd32.hdl     32-bit (two-bus) exact adder
    SfDiv27x16.hdl  27-bit / 16-bit combinational restoring divider
    SfDivStep.hdl   one restoring-division step
    SfInc3.hdl      3-bit modulo-8 increment
    SfLow8.hdl      low 8 bits of a 16-bit bus
    SfMul16x8.hdl   exact 16x8 unsigned multiplier (24-bit product)
    SfMux3.hdl      3-bit 2-to-1 multiplexer
    SfMux8Way1.hdl  1-bit 8-way multiplexer
    SfPriEnc3.hdl   8-input priority encoder (lowest address)
    SfReg3.hdl      3-bit load-enabled register (write pointer)
    SfZext8.hdl     8-bit to 16-bit zero extension

How to run
----------
Use the official nand2tetris Hardware Simulator and open the supplied
CustomALU.tst / StockFlow.tst (keep the .hdl files in this folder):

    HardwareSimulator CustomALU.tst      -> Comparison ended successfully
    HardwareSimulator StockFlow.tst      -> Comparison ended successfully

Implementation summary
----------------------
Project 1: all signed arithmetic is performed on an exact 18-bit
sign-extended datapath (Add18), so a 16-bit result is representable exactly
when bits 17,16,15 of the exact sum are equal. Comparison uses the built-in
ALU's difference with the classic sign rule. Median is sum - min - max;
dynamic clamp is two multiplexer stages; the saturating modes clamp to
0x7FFF / 0x8000 and set overflow if and only if clamping happened. The 32
possible opcodes are decoded by a three-level multiplexer tree.

Project 2: eight record slots are built from the built-in 16-bit Register
(quantity is zero-extended to 16 bits) and built-in Bit (valid state), all
updated on the clock; every read, search and calculation is combinational so
a probe never needs a clock tick. The sequential-write pointer scans the
slots in circular order for the first invalid one. ID search returns the
lowest matching address. Each slot has an exact 16x8->24-bit multiplier; a
32-bit accumulator produces the exact total stock value (overflow = high half
non-zero). One shared 27-step restoring divider (fully unrolled,
combinational) serves both the packaging division and the exact weighted
average with the untruncated numerator.

All required helper chips are included; no external chip and no modification
of a built-in chip is needed.
