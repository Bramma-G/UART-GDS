// Project: 8-bit UART Transmitter
// Author : Bramma G
// Protocol: 115200 baud, 8N1
// Clock   : 10 MHz

module tt_um_bramma_g_uart_tx (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,

    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,

    input  wire ena,
    input  wire clk,
    input  wire rst_n
);

    // UART baud-rate configuration
    localparam integer CLKS_PER_BIT = 87;

    // FSM states
    localparam IDLE  = 2'b00;
    localparam START = 2'b01;
    localparam DATA  = 2'b10;
    localparam STOP  = 2'b11;

    reg [1:0] state;
    reg [6:0] baud_count;
    reg [2:0] bit_index;

    reg [7:0] shift_reg;

    reg tx;
    reg busy;
    reg done;

    // UART output mapping
    assign uo_out[0] = tx;
    assign uo_out[1] = busy;
    assign uo_out[2] = done;
    assign uo_out[7:3] = 5'b00000;

    // Bidirectional pins unused
    assign uio_out = 8'b00000000;
    assign uio_oe  = 8'b00000000;

    // UART transmitter FSM
    always @(posedge clk) begin

        // Synchronous active-low reset
        if (!rst_n) begin
            state      <= IDLE;
            baud_count <= 0;
            bit_index  <= 0;
            shift_reg  <= 0;

            tx   <= 1'b1;
            busy <= 1'b0;
            done <= 1'b0;
        end

        else begin

            // Default: done is a one-cycle pulse
            done <= 1'b0;

            case (state)

                // IDLE STATE
                IDLE: begin
                    tx         <= 1'b1;
                    busy       <= 1'b0;
                    baud_count <= 0;
                    bit_index  <= 0;

                    if (ena && uio_in[0]) begin
                        shift_reg <= ui_in;
                        state     <= START;
                        busy      <= 1'b1;
                        tx        <= 1'b0;
                    end
                end

                // START BIT
                START: begin
                    if (baud_count == CLKS_PER_BIT - 1) begin
                        baud_count <= 0;
                        bit_index  <= 0;

                        tx         <= shift_reg[0];
                        shift_reg  <= shift_reg >> 1;

                        state      <= DATA;
                    end
                    else begin
                        baud_count <= baud_count + 1'b1;
                    end
                end

                // DATA BITS (LSB FIRST)
                DATA: begin
                    if (baud_count == CLKS_PER_BIT - 1) begin
                        baud_count <= 0;

                        if (bit_index == 7) begin
                            tx    <= 1'b1;
                            state <= STOP;
                        end
                        else begin
                            bit_index <= bit_index + 1'b1;
                            tx        <= shift_reg[0];
                            shift_reg <= shift_reg >> 1;
                        end
                    end
                    else begin
                        baud_count <= baud_count + 1'b1;
                    end
                end

                // STOP BIT
                STOP: begin
                    tx <= 1'b1;

                    if (baud_count == CLKS_PER_BIT - 1) begin
                        baud_count <= 0;
                        state      <= IDLE;
                        busy       <= 1'b0;
                        done       <= 1'b1;
                    end
                    else begin
                        baud_count <= baud_count + 1'b1;
                    end
                end

                default: begin
                    state <= IDLE;
                    tx    <= 1'b1;
                end

            endcase
        end
    end

endmodule
