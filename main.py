import os

NAME = "Vhalgorath, Devourer of the Last Dawn"

def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output), exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(NAME + "\n")

if __name__ == "__main__":
    main()
