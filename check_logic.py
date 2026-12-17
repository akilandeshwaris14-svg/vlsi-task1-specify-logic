"""Spec: expected_output = (NOT reset) AND enable AND input_a AND input_b
Reads input/practice-data.csv, builds output/truth_table.csv, runs validation cases,
writes output/validation.csv and output/test_log.txt. Synthetic data only."""
import csv, io, contextlib

def model(reset, enable, a, b):
    for name, v in (("reset", reset), ("enable", enable), ("input_a", a), ("input_b", b)):
        if v not in ("0", "1"):
            return "REJECTED(" + name + "=" + repr(v) + ")"
    return str(int(reset == "0" and enable == "1" and a == "1" and b == "1"))

rows = list(csv.DictReader(open("input/practice-data.csv", newline="")))
log = []
with open("output/truth_table.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["case_id", "reset", "enable", "input_a", "input_b", "expected_output", "model_output", "match"])
    mism = 0
    for r in rows:
        m = model(r["reset"], r["enable"], r["input_a"], r["input_b"])
        ok = m == r["expected_output"]
        mism += not ok
        w.writerow([r["case_id"], r["reset"], r["enable"], r["input_a"], r["input_b"], r["expected_output"], m, "PASS" if ok else "FAIL"])
log.append(f"Practice data: {len(rows)} rows, mismatches vs model: {mism}")

def get(cid): return next(r for r in rows if r["case_id"] == cid)
t08, t16 = get("T08"), get("T16")
tests = []
# T01 normal
o = model(t08["reset"], t08["enable"], t08["input_a"], t08["input_b"])
tests.append(("T01", "Normal input", "Row T08 (reset=0,enable=1,a=1,b=1) -> 1", "1", o, "Row T08 in practice-data.csv; model_output column in truth_table.csv"))
# T02 missing
o = model("0", "1", "1", "")
tests.append(("T02", "Missing or empty input", "input_b empty -> flagged, not silently filled", "REJECTED(input_b='')", o, "Synthetic row reset=0,enable=1,a=1,b=<empty>; see test_log.txt"))
# T03 constraint
o = model("0", "1", "2", "1")
tests.append(("T03", "Constraint violation", "input_a=2 (not 0/1) -> rejected", "REJECTED(input_a='2')", o, "Synthetic row reset=0,enable=1,a=2,b=1; see test_log.txt"))
# T04 extra: reset priority
o = model(t16["reset"], t16["enable"], t16["input_a"], t16["input_b"])
tests.append(("T04", "Reset overrides all inputs", "Row T16 (reset=1,enable=1,a=1,b=1) -> 0", "0", o, "Row T16 in practice-data.csv"))
with open("output/validation.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
    for tid, name, desc, exp, obs, ev in tests:
        pf = "PASS" if exp == obs else "FAIL"
        w.writerow([tid, name + " - " + desc, exp, obs, pf, ev])
        log.append(f"{tid} {name}: expected={exp} observed={obs} -> {pf}")
open("output/test_log.txt", "w").write("\n".join(log) + "\n")
print("\n".join(log))
