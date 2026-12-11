# SPDX-FileCopyrightText: 2021 Scott Shawcroft, written for Adafruit Industries
#
# SPDX-License-Identifier: MIT

import array
import time

import board
import rp2pio

import adafruit_pioasm

pulses = """
.program pulses
.side_set 1

    ; Pull OSR (for setting low time) and
    ; drive high for 100 ms  [ ((23+2)*16)/frequency ]
    pull side 1
    set x, 23 side 1 [14]
loop_hi:
    jmp x-- loop_hi side 1 [15]
    ; Drive pin high and then delay for the max 15 cycles
    ; High Pulse Width = 16/freq

    mov x, osr side 0 [15]
loop_lo:
    jmp x-- loop_lo side 0 [15]

"""

assembled = adafruit_pioasm.assemble(pulses)

sm = rp2pio.StateMachine(
    assembled,
    frequency=4000,
    first_set_pin=board.D12,
    first_sideset_pin=board.D12,    
    initial_sideset_pin_state=1,
    initial_sideset_pin_direction=1,
    initial_out_pin_state=1,
    initial_out_pin_direction=1,
    pull_threshold=16,
    auto_pull=True,
)
print("real frequency", sm.frequency)
data = array.array("I", [(49*25)-2]) # stay low for 49 * 100ms
sm.background_write(data)

time.sleep(120)
