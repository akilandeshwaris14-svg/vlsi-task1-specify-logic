# Task 1 – Specify Logic (Digital Controller, simulated)

All data is **synthetic** (fictional practice case). No credentials or personal data.

## Deliverable: Truth table

| reset | enable | input_a | input_b | output |
|---|---|---|---|---|
| 0 | 0 | x | x | 0 |
| 0 | 1 | 0 | x | 0 |
| 0 | 1 | x | 0 | 0 |
| 0 | 1 | 1 | 1 | **1** |
| 1 | x | x | x | 0 |

Equation: `output = (NOT reset) AND enable AND input_a AND input_b`
Full 16-row table: `output/truth_table.csv` (x = don't care in the compact form above).

## Clock / reset assumptions
1. The practice data has no clock column, so the supplied table is treated as the **combinational** (steady-state) behaviour.
2. If implemented as a register, the output is sampled on the **rising clock edge**; the table gives the value that would be captured.
3. **Reset is active-high and has priority** over every other input (confirmed by row T16: reset=1 with all inputs 1 gives 0).
4. Reset is assumed **synchronous**. Asynchronous reset is out of scope.
5. All inputs are single bits: only `0` or `1` are valid. Anything else (empty, 2, text) is rejected, never silently replaced.
6. Inputs are assumed stable around the clock edge (no setup/hold or glitch modelling).

## Workflow (original -> output)
`input/practice-data.csv` (original, unchanged) -> `check_logic.py` (model of the equation) -> `output/truth_table.csv` -> `output/validation.csv` + `output/test_log.txt`

Reproduce: `python3 check_logic.py` (Python 3, standard library only).

## Validation (from `output/validation.csv`)
| ID | Case | Expected | Observed | Result |
|---|---|---|---|---|
| T01 | Normal (row T08) | 1 | 1 | PASS |
| T02 | Missing input_b | rejected | rejected | PASS |
| T03 | Constraint violation input_a=2 | rejected | rejected | PASS |
| T04 | Reset override (row T16) | 0 | 0 | PASS |

All 16 practice rows match the model (0 mismatches).

## Changes to the original data
None. Original files are copied unchanged into `input/`. Extra columns `model_output` and `match` were added only in the output file. T02 and T03 use clearly labelled synthetic rows created inside the script.

## Limitations
- No timing, clock-period, setup/hold or reset-recovery analysis.
- Checked by software simulation of the equation, not a Verilog/HDL simulator.
- Only the 16 supplied combinations plus 2 invalid synthetic cases were tested.
