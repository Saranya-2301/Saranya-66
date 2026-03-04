import sys
from antlr4 import *

# ===== C =====
from CLexer import CLexer
from CParser import CParser
from CASTVisitor import CASTVisitor

# ===== C++ =====
from CPPLexer import CPPLexer
from CPPParser import CPPParser
from CPPASTVisitor import CPPASTVisitor

# ===== Java =====
from JavaLexer import JavaLexer
from JavaParser import JavaParser
from JavaASTVisitor import JavaASTVisitor

from print_ast import visual_tree


def detect_language(filename):
    if filename.endswith(".c"):
        return "c"
    elif filename.endswith(".cpp"):
        return "cpp"
    elif filename.endswith(".java"):
        return "java"
    else:
        raise Exception("Unsupported file type")


def main():
    if len(sys.argv) < 2:
        print("Usage: python implement.py <file>")
        return

    filename = sys.argv[1]
    language = detect_language(filename)

    input_stream = FileStream(filename, encoding="utf-8")

    if language == "c":
        lexer = CLexer(input_stream)
        token_stream = CommonTokenStream(lexer)
        parser = CParser(token_stream)
        visitor = CASTVisitor()

    elif language == "cpp":
        lexer = CPPLexer(input_stream)
        token_stream = CommonTokenStream(lexer)
        parser = CPPParser(token_stream)
        visitor = CPPASTVisitor()

    elif language == "java":
        lexer = JavaLexer(input_stream)
        token_stream = CommonTokenStream(lexer)
        parser = JavaParser(token_stream)
        visitor = JavaASTVisitor()

    tree = parser.program()

    ast = visitor.visit(tree)

    print("\n=========== AST VISUAL TREE ===========\n")
    visual_tree(ast)


if __name__ == "__main__":
    main()
