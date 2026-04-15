import os

def generate_docs(folder_path):
    docs = ""

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith(".py"):
                docs += f"\n## File: {file}\n"
                file_path = os.path.join(root, file)

                with open(file_path, "r", encoding="utf-8") as f:
                    lines = f.readlines()

                for line in lines:
                    if line.strip().startswith("def "):
                        docs += f"- Function: {line.strip()}\n"

    return docs


if __name__ == "__main__":
    output = generate_docs("./neural_lam")
    with open("DOCUMENTATION.md", "w") as f:
        f.write(output)

    print("Documentation generated!")
