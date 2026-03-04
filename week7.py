from antlr4 import *
from antlr4.Token import Token
from antlr4.tree.Tree import TerminalNode
from TestLexer import TestLexer
from TestParser import TestParser
from TestVisitor import TestVisitor
from antlr4.error.ErrorListener import ErrorListener


# ---------------- ERROR LISTENER ----------------

class MyErrorListener(ErrorListener):
    def __init__(self):
        self.errors = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        error = f"Line {line}:{column} {msg}"
        self.errors.append(error)
        print("Syntax Error ->", error)


# ---------------- AST NODES ----------------

class ProgramNode:
    def __init__(self, statements):
        self.statements = statements


class AssignNode:
    def __init__(self, var, expr):
        self.var = var
        self.expr = expr


class BinOpNode:
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right


class NumberNode:
    def __init__(self, value):
        self.value = value


class IdNode:
    def __init__(self, name):
        self.name = name


# ---------------- AST BUILDER ----------------

class ASTBuilder(TestVisitor):

    def visitProgram(self, ctx):
        nodes = []
        for child in ctx.getChildren():
            result = self.visit(child)
            if result:
                nodes.append(result)
        return ProgramNode(nodes)


    def visitStatement(self, ctx):
        return self.visitChildren(ctx)


    def visitAssignment(self, ctx):
        return AssignNode(
            ctx.IDENTIFIER().getText(),
            self.visit(ctx.expression())
        )


    def visitExpression(self, ctx):
        return self.visit(ctx.assignmentExpression())


    def visitAssignmentExpression(self, ctx):
        if ctx.ASSIGN():
            return AssignNode(
                ctx.IDENTIFIER().getText(),
                self.visit(ctx.assignmentExpression())
            )
        return self.visit(ctx.logicalOrExpression())


    def visitLogicalOrExpression(self, ctx):
        return self._build_left_assoc(ctx)


    def visitLogicalAndExpression(self, ctx):
        return self._build_left_assoc(ctx)


    def visitEqualityExpression(self, ctx):
        return self._build_left_assoc(ctx)


    def visitRelationalExpression(self, ctx):
        return self._build_left_assoc(ctx)


    def visitAdditiveExpression(self, ctx):
        return self._build_left_assoc(ctx)


    def visitMultiplicativeExpression(self, ctx):
        return self._build_left_assoc(ctx)


    def visitUnaryExpression(self, ctx):
        if ctx.primaryExpression():
            return self.visit(ctx.primaryExpression())
        return self.visit(ctx.unaryExpression())


    def visitPrimaryExpression(self, ctx):
        if ctx.IDENTIFIER():
            return IdNode(ctx.IDENTIFIER().getText())

        if ctx.literal():
            return self.visit(ctx.literal())

        return self.visit(ctx.expression())


    def visitLiteral(self, ctx):
        if ctx.INTEGER_LITERAL():
            return NumberNode(ctx.INTEGER_LITERAL().getText())

        if ctx.FLOATING_LITERAL():
            return NumberNode(ctx.FLOATING_LITERAL().getText())

        if ctx.STRING_LITERAL():
            return NumberNode(ctx.STRING_LITERAL().getText())

        return NumberNode("0")


    # Generic Binary Expression Builder
    def _build_left_assoc(self, ctx):

        nodes = []
        for child in ctx.getChildren():
            if isinstance(child, TerminalNode):
                nodes.append(child.getText())
            else:
                nodes.append(self.visit(child))

        if len(nodes) == 1:
            return nodes[0]

        left = nodes[0]
        i = 1
        while i < len(nodes):
            op = nodes[i]
            right = nodes[i + 1]
            left = BinOpNode(left, op, right)
            i += 2

        return left


# ---------------- SIMPLE TREE FOR ASCII ----------------

class SimpleTreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = str(value)
        self.left = left
        self.right = right


def ast_to_simple(node):

    if node is None:
        return SimpleTreeNode("NULL")

    if isinstance(node, ProgramNode):
        if node.statements:
            root = ast_to_simple(node.statements[0])
            current = root
            for stmt in node.statements[1:]:
                current = SimpleTreeNode("SEQ", current, ast_to_simple(stmt))
            return current
        return SimpleTreeNode("EMPTY")

    if isinstance(node, AssignNode):
        return SimpleTreeNode("=", SimpleTreeNode(node.var), ast_to_simple(node.expr))

    if isinstance(node, BinOpNode):
        return SimpleTreeNode(node.op, ast_to_simple(node.left), ast_to_simple(node.right))

    if isinstance(node, NumberNode):
        return SimpleTreeNode(node.value)

    if isinstance(node, IdNode):
        return SimpleTreeNode(node.name)

    return SimpleTreeNode("UNK")


# ---------------- ASCII TREE PRINT ----------------

def print_ascii_tree(root):
    lines, *_ = display_aux(root)
    for line in lines:
        print(line)


def display_aux(node):

    if node.left is None and node.right is None:
        line = node.value
        return [line], len(line), 1, len(line) // 2

    if node.right is None:
        lines, n, p, x = display_aux(node.left)
        s = node.value
        u = len(s)

        first_line = (x + 1) * " " + (n - x - 1) * "_" + s
        second_line = x * " " + "/" + (n - x - 1 + u) * " "

        shifted = [line + u * " " for line in lines]
        return [first_line, second_line] + shifted, n + u, p + 2, n + u // 2

    if node.left is None:
        lines, n, p, x = display_aux(node.right)
        s = node.value
        u = len(s)

        first_line = s + x * "_" + (n - x) * " "
        second_line = (u + x) * " " + "\\" + (n - x - 1) * " "

        shifted = [u * " " + line for line in lines]
        return [first_line, second_line] + shifted, n + u, p + 2, u // 2

    left, n, p, x = display_aux(node.left)
    right, m, q, y = display_aux(node.right)

    s = node.value
    u = len(s)

    first_line = (x + 1) * " " + (n - x - 1) * "_" + s + y * "_" + (m - y) * " "
    second_line = x * " " + "/" + (n - x - 1 + u + y) * " " + "\\" + (m - y - 1) * " "

    if p < q:
        left += [" " * n] * (q - p)
    if q < p:
        right += [" " * m] * (p - q)

    lines = [a + u * " " + b for a, b in zip(left, right)]

    return [first_line, second_line] + lines, n + m + u, max(p, q) + 2, n + u // 2


# ---------------- MAIN ----------------

# ---------------- MAIN ----------------

if __name__ == "__main__":

    input_stream = FileStream("ip.txt")
    lexer = TestLexer(input_stream)

    tokens = CommonTokenStream(lexer)
    tokens.fill()

    print("\nTOKENS:\n")

    for token in tokens.tokens:
        if token.type != Token.EOF:
            token_name = lexer.symbolicNames[token.type]

            print(f"[@{token.tokenIndex},{token.start}:{token.stop}='{token.text}',<{token_name}>,{token.line}:{token.column}]")

    parser = TestParser(tokens)

    listener = MyErrorListener()
    parser.removeErrorListeners()
    parser.addErrorListener(listener)

    tree = parser.program()

    builder = ASTBuilder()
    ast = builder.visit(tree)

    print("\nASCII AST TREE:\n")
    simple = ast_to_simple(ast)
    print_ascii_tree(simple)

    print("\nERROR REPORT:")
    if listener.errors:
        for e in listener.errors:
            print(e)
    else:
        print("No syntax errors")
