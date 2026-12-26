import csv

all_match = True

with open("practice-data.csv", newline="") as f:
    reader = csv.DictReader(f)
    print(f"{'ID':<4} {'RST':<4} {'EN':<4} {'A':<3} {'B':<3} {'EXP':<4} {'CHK':<4} {'MATCH'}")
    print("-" * 38)
    for row in reader:
        r = int(row["reset"])
        e = int(row["enable"])
        a = int(row["input_a"])
        b = int(row["input_b"])
        expected = int(row["expected_output"])
        
        check = 1 if (r == 0 and e == 1 and a == 1 and b == 1) else 0
        match = (expected == check)
        if not match:
            all_match = False
            
        print(f"{row['case_id']:<4} {r:<4} {e:<4} {a:<3} {b:<3} {expected:<4} {check:<4} {match}")

print("-" * 38)
print("All 16 rows match:", all_match)