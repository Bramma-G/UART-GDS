# Week 1 – UART Transmitter RTL Design

## Objective

To design an 8-bit UART transmitter using Verilog HDL and understand the basic UART communication protocol.

## Work Completed

- Created an 8-bit UART transmitter architecture.
- Implemented UART transmission using a Finite State Machine.
- Designed a shift register for serial data transmission.
- Implemented baud-rate timing using a counter.
- Added synchronous active-low reset.
- Configured project information using info.yaml.

## Design Description

The transmitter accepts 8-bit parallel data and converts it into serial data.

The transmission consists of:

1. Idle State
2. Start Bit
3. Eight Data Bits
4. Stop Bit

The data is transmitted LSB first.

## FSM Description

| State | Function |
|---|---|
| IDLE | Waits for transmission request |
| START | Transmits start bit |
| DATA | Transmits 8 data bits |
| STOP | Transmits stop bit |

## Verification Plan

Cocotb testbench is used to verify:

1. Reset functionality.
2. Start bit generation.
3. Correct transmission of eight data bits.
4. LSB-first transmission order.
5. Stop bit generation.
6. Busy and Done status signals.

## Tools Used

- Verilog HDL
- Python
- Cocotb
- GitHub Actions
- Tiny Tapeout

## Learning Outcomes

- Understood UART communication fundamentals.
- Learned FSM-based RTL design.
- Understood serial data transmission.
- Practiced Verilog coding.
- Learned the basics of RTL verification.

## Future Improvements

- UART receiver implementation.
- Configurable baud rate.
- Parity bit support.
- Full-duplex UART communication.
