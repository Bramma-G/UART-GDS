# 8-bit UART Transmitter

## Project Overview

This project implements an 8-bit UART (Universal Asynchronous Receiver Transmitter) transmitter using Verilog HDL.

The design converts 8-bit parallel input data into serial data and transmits it using the UART communication protocol.

The transmitter follows the UART 8N1 format:
- 1 Start bit
- 8 Data bits
- 1 Stop bit

The design uses a Finite State Machine (FSM) to control the transmission process.

## Features

- 8-bit parallel data input
- Serial UART transmission
- LSB-first data transmission
- Configurable clock-cycle baud timing
- Busy status indication
- Transmission completion indication
- Synchronous active-low reset

## Architecture

The UART transmitter consists of:

1. Baud Rate Counter
2. Shift Register
3. Finite State Machine
4. Serial TX Output
5. Busy and Done Status Signals

## UART Transmission Format

| Field | Description |
|---|---|
| Start Bit | Logic 0 |
| Data Bits | 8 bits |
| Data Order | LSB first |
| Stop Bit | Logic 1 |
| Baud Rate Target | 115200 |
| Clock Frequency | 10 MHz |

## Pinout

| Pin | Signal | Description |
|---|---|---|
| ui[7:0] | DATA | 8-bit parallel input |
| uio[0] | TX_START | Starts transmission |
| uo[0] | UART_TX | Serial output |
| uo[1] | BUSY | Transmission status |
| uo[2] | DONE | Transmission completion |

## Tools Used

- Verilog HDL
- Cocotb
- Python
- GitHub
- Tiny Tapeout
- SKY130 ASIC Flow

## Applications

- Serial communication systems
- Embedded systems
- Microcontroller interfaces
- Digital communication systems
- VLSI communication blocks
