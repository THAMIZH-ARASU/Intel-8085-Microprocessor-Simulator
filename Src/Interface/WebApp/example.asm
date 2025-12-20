; Example 8085 Assembly Program
; This program adds two numbers and stores the result

        ORG 8000H       ; Start at address 8000H
        
START:  MVI A, 25H      ; Load 25H into accumulator
        MVI B, 15H      ; Load 15H into B register
        ADD B           ; Add B to A
        STA 9000H       ; Store result at address 9000H
        HLT             ; Halt program

        END START 