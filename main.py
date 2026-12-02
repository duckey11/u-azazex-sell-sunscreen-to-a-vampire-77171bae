import os

ENTRY = "Vampire, your day shift starts Monday at 8 a.m.: buy this sunscreen, it's cheaper than explaining the fangs in the Monday standup."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
