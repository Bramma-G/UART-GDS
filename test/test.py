import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer


@cocotb.test()
async def uart_transmitter_test(dut):

    # Clock: 10 MHz
    clock = Clock(dut.clk, 100, unit="ns")
    cocotb.start_soon(clock.start())

    # Reset
    dut.rst_n.value = 0
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0

    for _ in range(5):
        await RisingEdge(dut.clk)

    dut.rst_n.value = 1

    for _ in range(2):
        await RisingEdge(dut.clk)

    # Transmit ASCII 'A' = 0x41
    data = 0x41

    dut.ui_in.value = data
    dut.uio_in.value = 1

    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")

    # Start bit check
    assert int(dut.uo_out.value) & 1 == 0, "Start bit failed"

    # Release start signal
    dut.uio_in.value = 0

    # Check 8 data bits
    for i in range(8):

        for _ in range(87):
            await RisingEdge(dut.clk)

        await Timer(1, unit="ns")

        tx_bit = (int(dut.uo_out.value) & 1)

        expected = (data >> i) & 1

        assert tx_bit == expected, \
            f"Data bit {i} failed: expected {expected}, got {tx_bit}"

    # Check stop bit
    for _ in range(87):
        await RisingEdge(dut.clk)

    await Timer(1, unit="ns")

    assert (int(dut.uo_out.value) & 1) == 1, "Stop bit failed"

    dut._log.info("UART transmission test completed!")
