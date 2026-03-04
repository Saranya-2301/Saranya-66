from error import classify_error

print("Mini Intelligent Compiler")
print("Type 'exit' to quit\n")

while True:
    code = input("Enter Python code: ")

    if code.lower() == "exit":
        break

    print("\nOriginal Code:")
    print(code)

    try:
        result = eval(code)
        print("Result:", result)

    except Exception as e:
        error_type, explanation, corrected_code, line, column = classify_error(e, code)

        print("\nError Detected:", error_type)
        print("Explanation:", explanation)

        if line:
            print(f"Location: Line {line}, Column {column}")

        if corrected_code:
            print("Auto-Corrected Code:", corrected_code)

            try:
                result = eval(corrected_code)
                print("Result after correction:", result)
            except Exception:
                print("Corrected code still has errors.")

    print("\n" + "-" * 50)
