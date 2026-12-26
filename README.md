# Digital Controller — Logic Specification (SWYNEX VLSI Task 01)

## About This Project
This repository contains my work for **Task 01: Specify Logic** of the **SWYNEX VLSI Design Internship**. Before writing Verilog RTL or running waveform simulations in later tasks, the first step in digital design is defining a clear specification—understanding every signal, mapping out the complete truth table, and documenting clock and reset assumptions.

All input data comes from the synthetic dataset `practice-data.csv` (16 rows, `T01`–`T16`) and `data-dictionary.csv`. No personal data is involved.

---

## 1. Signal Definitions & Data Dictionary

| Signal | Direction | Width | Description |
| --- | --- | --- | --- |
| `case_id` | Metadata | Text | Synthetic test case ID (`T01` to `T16`) |
| `reset` | Input | 1-bit | Active-high master reset. Forces output to `0` whenever it is `1`. |
| `enable` | Input | 1-bit | Active-high enable. Lets the controller evaluate inputs when `1`; keeps output `0` when `0`. |
| `input_a` | Input | 1-bit | First binary data input |
| `input_b` | Input | 1-bit | Second binary data input |
| `expected_output` | Output | 1-bit | Controller output (`1` only when `reset=0`, `enable=1`, `input_a=1`, `input_b=1`) |

---

## 2. Boolean Equation
Looking through all 16 combinations in `practice-data.csv`, the output is `1` in only **one row (`T08`)**. That means the controller acts as a **gated 2-input AND with an active-high reset override**:

$$Y = \overline{\text{reset}} \cdot \text{enable} \cdot \text{input\_a} \cdot \text{input\_b}$$

The output turns ON (`1`) only when `reset` is OFF (`0`), `enable` is ON (`1`), and both `input_a` and `input_b` are ON (`1`).


---

## 3. Complete Truth Table (`practice-data.csv`)

| case_id | reset | enable | input_a | input_b | expected_output | Behavior |
| :---: | :---: | :---: | :---: | :---: | :---: | --- |
| T01 | 0 | 0 | 0 | 0 | 0 | Controller disabled |
| T02 | 0 | 0 | 0 | 1 | 0 | Controller disabled |
| T03 | 0 | 0 | 1 | 0 | 0 | Controller disabled |
| T04 | 0 | 0 | 1 | 1 | 0 | Controller disabled (`enable=0` gates output) |
| T05 | 0 | 1 | 0 | 0 | 0 | Enabled, AND result is 0 |
| T06 | 0 | 1 | 0 | 1 | 0 | Enabled, AND result is 0 |
| T07 | 0 | 1 | 1 | 0 | 0 | Enabled, AND result is 0 |
| **T08** | **0** | **1** | **1** | **1** | **1** | **Enabled, both inputs high (only active state)** |
| T09 | 1 | 0 | 0 | 0 | 0 | Reset active |
| T10 | 1 | 0 | 0 | 1 | 0 | Reset active |
| T11 | 1 | 0 | 1 | 0 | 0 | Reset active |
| T12 | 1 | 0 | 1 | 1 | 0 | Reset active |
| T13 | 1 | 1 | 0 | 0 | 0 | Reset overrides enable |
| T14 | 1 | 1 | 0 | 1 | 0 | Reset overrides enable |
| T15 | 1 | 1 | 1 | 0 | 0 | Reset overrides enable |
| T16 | 1 | 1 | 1 | 1 | 0 | Reset overrides enable and both inputs |

---

## 4. Clock & Reset Assumptions
Since `practice-data.csv` only lists input/output bit combinations, the truth table itself is combinational. To prepare this design for sequential RTL coding, I am using these assumptions:

- **Clock (`clk`):** Rising-edge triggered (`posedge clk`), single-clock domain, nominal simulation frequency of **10 MHz** (100 ns period, 50% duty cycle).
- **Reset (`reset`):** **Active-high (`1`)**, highest priority, **synchronous** (checked on `posedge clk` in Verilog). Holding `reset = 1` for 1–2 clock cycles at startup ensures the output starts cleanly at `0`.
- **Enable (`enable`):** **Active-high (`1`)** gating signal. When `enable = 0`, the output stays `0` regardless of `input_a` and `input_b`.
- **Signal Levels:** Strict 1-bit binary (`0` or `1`). Missing or non-binary values are treated as invalid and forced to a safe `0` during validation.

---

## 5. Original-to-Output Workflow
1. Opened `practice-data.csv` and `data-dictionary.csv` in VS Code to inspect every signal.
2. Checked all $2^4 = 16$ rows and confirmed, only row `T08` outputs gives `1`.
3. Derived the Boolean equation `Y = (~reset) & enable & input_a & input_b` and verified all 16 rows automatically using `verify_logic.py`.
4. Wrote out the clock and reset assumptions for future RTL simulation.
5. Documented 4 validation cases in `validation-results.csv` based on `validation-template.csv`.

---

## 6. Validation Summary (`validation-results.csv`)

| test_id | test_case | expected | observed | pass_fail | evidence |
| :---: | --- | :---: | :---: | :---: | --- |
| T01 | Normal input (`reset=0, enable=1, input_a=1, input_b=1`) | 1 | 1 | PASS | Matches `practice-data.csv` row `T08` and `verify_logic.py` |
| T02 | Missing/empty input (synthetic: `input_a=blank`) | INVALID / safe `0` | INVALID / safe `0` | PASS | Flagged as non-binary; fail-safe defaults output to `0` |
| T03 | Reset override (`reset=1, enable=1, input_a=1, input_b=1`) | 0 | 0 | PASS | Active-high reset overrides all inputs (`T16`) |
| T04 | Disabled controller (`reset=0, enable=0, input_a=1, input_b=1`) | 0 | 0 | PASS | `enable=0` gates output to `0` (`T04`) |

---

## 7. Tools, Reproducibility & Limitations
- **Tools Used:** VS Code, Python (built-in `csv` module—no external packages required), Markdown, and CSV.
- **How to Reproduce:** Place `practice-data.csv` and `verify_logic.py` in the same folder and run:
  ```bash
  python verify_logic.py
  ```
  It checks every row against `(~reset) & enable & input_a & input_b` and prints `All 16 rows match: True`.
- **Limitations:** Timing parameters (propagation delay, setup/hold slack, clock skew) and multi-bit buses are not modeled in the Task.