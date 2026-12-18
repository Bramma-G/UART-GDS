import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, FallingEdge, Timer


@cocotb.test()
async def uart_transmitter_test(dut):

    # 10 MHz clock
    clock = Clock(dut.clk, 100, unit="ns")
    cocotb.start_soon(clock.start())

    # Initial values
    dut.rst_n.value = 0
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0

    # Apply reset
    for _ in range(5):
        await RisingEdge(dut.clk)

    # Release reset away from rising edge
    await FallingEdge(dut.clk)
    dut.rst_n.value = 1

    # Wait for reset release
    for _ in range(2):
        await RisingEdge(dut.clk)

    # Transmit ASCII 'A' = 0x41
    data = 0x41

    await FallingEdge(dut.clk)
    dut.ui_in.value = data
    dut.uio_in.value = 1

    # DUT accepts start request
    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")

    # Debug information
    dut._log.info(f"Reset (rst_n): {dut.rst_n.value}")
    dut._log.info(f"Enable (ena): {dut.ena.value}")
    dut._log.info(f"Start request: {dut.uio_in.value}")
    dut._log.info(f"Data input: {dut.ui_in.value}")
    dut._log.info(f"UART output: {dut.uo_out.value}")
    dut._log.info(f"Busy bit: {(int(dut.uo_out.value) >> 1) & 1}")
    # Check start bit
    assert (int(dut.uo_out.value) & 1) == 0, \
        "Start bit failed"

    assert (int(dut.uo_out.value) & 2) != 0, \
        "Busy signal failed"

    # Release start request
    await FallingEdge(dut.clk)
    dut.uio_in.value = 0

    # Check 8 data bits
    for i in range(8):

        for _ in range(87):
            await RisingEdge(dut.clk)

        await Timer(1, unit="ns")

        tx_bit = int(dut.uo_out.value) & 1
        expected = (data >> i) & 1

        assert tx_bit == expected, \
            f"Data bit {i} failed: expected {expected}, got {tx_bit}"

    # Check stop bit
    for _ in range(87):
        await RisingEdge(dut.clk)

    await Timer(1, unit="ns")

    assert (int(dut.uo_out.value) & 1) == 1, \
        "Stop bit failed"

    dut._log.info("UART transmission test completed successfully!")
