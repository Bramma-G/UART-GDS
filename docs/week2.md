# Week 2 – UART Transmitter: Synthesis, Place and Route

## 1. Project Overview

This project implements an 8-bit UART transmitter using Verilog HDL and the SKY130 PDK.

The design transmits 8-bit parallel input data serially using the UART communication protocol.

### UART Configuration
- Clock Frequency: 10 MHz
- Baud Rate: Approximately 114943 bps
- Data Bits: 8
- Stop Bits: 1
- Parity: None
- Transmission Order: LSB First

## 2. RTL Simulation

RTL simulation was performed using Icarus Verilog and Cocotb.

The testbench verifies:
- Reset operation
- Start request
- UART start bit
- Transmission of 8 data bits
- Stop bit
- Busy and done status

**Result: PASS**

## 3. Gate-Level Simulation

Gate-level simulation was performed to verify the synthesized design.

The UART transmission test completed successfully.

**Result: PASS**

## 4. Synthesis

Synthesis converts the RTL Verilog description into a gate-level netlist using standard cells from the SKY130 library.

The synthesis process includes:
- RTL elaboration
- Logic optimization
- Technology mapping
- Netlist generation

## 5. Floorplanning

Floorplanning defines the physical boundaries and initial arrangement of the design.

It includes:
- Die and core area definition
- Placement region
- Pin arrangement
- Initial physical constraints

## 6. Power Planning

Power planning establishes the power distribution network.

Power and ground connections are created to distribute supply voltage across the design.

## 7. Placement

Placement positions standard cells inside the core area.

The placement process aims to reduce wire length and improve timing.

## 8. Clock Tree Synthesis (CTS)

CTS distributes the clock signal to sequential elements using a clock distribution network.

It helps control clock skew and clock transition.

## 9. Routing

Routing establishes physical connections between standard cells using metal interconnect layers.

The SKY130 layout uses multiple metal layers and vias to connect different routing levels.

## 10. Physical Design Results

| Parameter | Result |
|---|---:|
| Utilisation | 9.581% |
| Wire Length | 2925 µm |
| Standard Cell Usage | 176 |
| Filler Cells | 3993 |
| Tap Cells | 225 |

## 11. Physical Verification

The Tiny Tapeout precheck completed all 19 checks successfully.

Verification included:
- Magic DRC
- KLayout checks
- Pin checks
- Boundary checks
- Power pin checks
- Layer checks
- Verilog syntax check

**Precheck Result: 19/19 PASS**

## 12. GDS Layout Screenshots

### Figure 1 – Overall GDS Layout

![Overall GDS Layout](../01_Overall_GDS_Layout.png)

### Figure 2 – Standard Cell Placement and Routing

![Standard Cell Placement and Routing](../02_UART_Cell_Placement_Routing.png)

### Figure 3 – Metal Routing Layers

![Metal Routing Layers](../03_UART_Metal_Routing_Layers.png)

## 13. Linter Warnings

Four lint warnings were reported.

- Three WIDTHEXPAND warnings occurred because of a width mismatch between the 7-bit baud counter and the 32-bit integer parameter.
- One UNUSEDSIGNAL warning occurred because only `uio_in[0]` is used as the UART start input.

These warnings did not cause functional test failures.

## 14. Final Results

| Verification Stage | Status |
|---|---|
| RTL Simulation | PASS |
| Gate-Level Simulation | PASS |
| GDS Generation | PASS |
| Physical Precheck | 19/19 PASS |
| GitHub Pages Viewer | Deployed |

## 15. Conclusion

The 8-bit UART transmitter was successfully synthesized and implemented through the RTL-to-GDS flow using the SKY130 PDK.

RTL simulation, gate-level simulation and physical verification completed successfully. The generated GDS layout was also deployed to the Tiny Tapeout viewer.
