import sys
from language_detector import detect_language
from lexer_runner      import run_lexer
from parser_runner     import run_parser
from ast_runner        import run_ast       

def main():
    if len(sys.argv) != 2:
        print("Usage: py m.py <source_file>")
        return

    file_path = sys.argv[1]
    language  = detect_language(file_path)

    if not language:
        print("Unsupported file type")
        return

    print("Detected Language:", language)

    run_lexer(language, file_path)
    run_parser(language, file_path)
    run_ast(language, file_path)           

if __name__ == "__main__":
    main()