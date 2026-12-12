import os

opening = "Yesterday I held your whole paycheck."
loan_detail = "Today your brother has the $400 you lent 'till Friday,'"
boat_detail = "his boat has a name,"
closing_receipt_detail = "and I have the receipt for the champagne he launched it with."

entry = f"{opening} {loan_detail} {boat_detail} {closing_receipt_detail}"


def output_path():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target:
        if target.endswith(".txt"):
            return target
        return os.path.join(target, "entry.txt")
    return "/output/entry.txt"


def main():
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
