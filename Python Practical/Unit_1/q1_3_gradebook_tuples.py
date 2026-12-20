# Name: Aniket Kumar
# ERP: RU-25-10191
# Unit: 1
# Question: 1.3 - Immutable Student Gradebook Analytics


def grade_of(pct):
    if pct >= 90:
        return "A"
    if pct >= 75:
        return "B"
    if pct >= 60:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


def read_int(prompt, lo=None, hi=None):
    while True:
        try:
            v = int(input(prompt))
            if (lo is not None and v < lo) or (hi is not None and v > hi):
                print(f"  Enter a value between {lo} and {hi}.")
                continue
            return v
        except ValueError:
            print("  Invalid number, try again.")


def main():
    n = read_int("Number of students: ", 1)
    students = ()
    for i in range(n):
        print(f"\nStudent {i + 1}")
        roll = read_int("  Roll no: ", 1)
        name = input("  Name   : ").strip()
        marks = tuple(read_int(f"  Marks in subject {j + 1} (0-100): ", 0, 100) for j in range(4))
        students += ((roll, name, marks),)  # nested tuple of tuples

    results = ()
    for roll, name, (m1, m2, m3, m4) in students:  # tuple unpacking
        total = m1 + m2 + m3 + m4
        pct = total / 4
        results += ((roll, name, total, pct, grade_of(pct)),)

    print("\n" + "=" * 62)
    print(f"{'Roll':<6}{'Name':<16}{'Total':>7}{'Percent':>10}{'Grade':>8}")
    print("=" * 62)
    for roll, name, total, pct, grade in results:
        print(f"{roll:<6}{name:<16}{total:>7}{pct:>9.2f}%{grade:>8}")

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print(f"\nClass Topper  : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest Scorer : {lowest[1]} ({lowest[3]:.2f}%)")

    print("\nSubject-wise averages:")
    for j in range(4):
        avg = sum(s[2][j] for s in students) / n
        print(f"  Subject {j + 1}: {avg:.2f}")

    pass_mark = 40
    passed_all = sum(1 for s in students if all(m >= pass_mark for m in s[2]))
    print(f"\nStudents passing all subjects (>= {pass_mark}): {passed_all}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("\nRanked names (by percentage):", ranked)
    for rank, nm in enumerate(ranked, 1):
        print(f"  Rank {rank}: {nm}")


if __name__ == "__main__":
    main()
