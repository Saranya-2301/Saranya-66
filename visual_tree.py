from ast_nodes import *


# ==========================================================
# BUILD TREE STRUCTURE (TUPLE FORMAT)
# ==========================================================

def build_tree(node):

    if node is None:
        return None

    # ---------------- PROGRAM ----------------

    if isinstance(node, Program):
        return ("PROGRAM",) + tuple(build_tree(e) for e in node.elements)

    # ---------------- PREPROCESSOR ----------------

    if isinstance(node, Include):
        return ("INCLUDE", node.path)

    if isinstance(node, Define):
        return ("DEFINE", node.name,
                build_tree(node.value) if node.value else None)

    # ---------------- PACKAGE / IMPORT ----------------

    if isinstance(node, PackageDecl):
        return ("PACKAGE", build_tree(node.name))

    if isinstance(node, ImportDecl):
        return ("IMPORT",
                build_tree(node.name),
                "WILDCARD" if node.wildcard else None)

    # ---------------- NAMESPACE ----------------

    if isinstance(node, NamespaceDecl):
        return ("NAMESPACE", node.name) + \
               tuple(build_tree(b) for b in node.body)

    # ---------------- TYPES ----------------

    if isinstance(node, ClassDecl):
        parts = [("CLASS", node.name)]

        if node.modifiers:
            parts.append(("MODIFIERS", *node.modifiers))

        if node.extends:
            parts.append(("EXTENDS", build_tree(node.extends)))

        if node.implements:
            parts.append(("IMPLEMENTS",) +
                         tuple(build_tree(i) for i in node.implements))

        parts.extend(build_tree(m) for m in node.members)

        return tuple(item for part in parts for item in (part if isinstance(part, tuple) else (part,)))

    if isinstance(node, InterfaceDecl):
        return ("INTERFACE", node.name) + \
               tuple(build_tree(m) for m in node.members)

    if isinstance(node, EnumDecl):
        return ("ENUM", node.name) + tuple(node.values)

    if isinstance(node, RecordDecl):
        return ("RECORD", node.name) + \
               tuple(build_tree(p) for p in node.parameters) + \
               tuple(build_tree(m) for m in node.members)

    # ---------------- FUNCTION ----------------

    if isinstance(node, FunctionDef):
        return ("FUNCTION", node.name,
                build_tree(node.return_type)) + \
               tuple(build_tree(p) for p in node.parameters) + \
               (build_tree(node.body),)

    if isinstance(node, ConstructorDecl):
        return ("CONSTRUCTOR", node.name) + \
               tuple(build_tree(p) for p in node.parameters) + \
               (build_tree(node.body),)

    if isinstance(node, MethodDecl):
        return ("METHOD", node.name,
                build_tree(node.return_type)) + \
               tuple(build_tree(p) for p in node.parameters) + \
               (build_tree(node.body),)

    # ---------------- DECLARATION ----------------

    if isinstance(node, VarDeclaration):
        return ("VAR_DECL",
                build_tree(node.type_node)) + \
               tuple(build_tree(v) for v in node.declarators)

    if isinstance(node, VariableDeclarator):
        return ("VAR",
                node.name,
                build_tree(node.initializer) if node.initializer else None)

    if isinstance(node, FieldDecl):
        return ("FIELD",
                build_tree(node.type_node),
                node.name,
                build_tree(node.value) if node.value else None)

    # ---------------- PARAMETERS ----------------

    if isinstance(node, Parameter):
        return ("PARAM",
                build_tree(node.type_node),
                node.name)

    # ---------------- STATEMENTS ----------------

    if isinstance(node, Block):
        return ("BLOCK",) + \
               tuple(build_tree(s) for s in node.statements)

    if isinstance(node, ExpressionStmt):
        return ("EXPR_STMT", build_tree(node.expression))

    if isinstance(node, If):
        return ("IF",
                build_tree(node.condition),
                build_tree(node.then_branch),
                build_tree(node.else_branch) if node.else_branch else None)

    if isinstance(node, While):
        return ("WHILE",
                build_tree(node.condition),
                build_tree(node.body))

    if isinstance(node, DoWhile):
        return ("DO_WHILE",
                build_tree(node.body),
                build_tree(node.condition))

    if isinstance(node, For):
        return ("FOR",
                build_tree(node.init),
                build_tree(node.condition),
                build_tree(node.update),
                build_tree(node.body))

    if isinstance(node, Switch):
        return ("SWITCH",
                build_tree(node.expression)) + \
               tuple(build_tree(c) for c in node.cases)

    if isinstance(node, Case):
        return ("CASE",
                build_tree(node.label)) + \
               tuple(build_tree(s) for s in node.statements)

    if isinstance(node, Try):
        return ("TRY",
                build_tree(node.try_block)) + \
               tuple(build_tree(c) for c in node.catches) + \
               (build_tree(node.finally_block),)

    if isinstance(node, Catch):
        return ("CATCH",
                build_tree(node.type_node),
                node.name,
                build_tree(node.block))

    if isinstance(node, Return):
        return ("RETURN",
                build_tree(node.expression))

    if isinstance(node, Break):
        return ("BREAK",)

    if isinstance(node, Continue):
        return ("CONTINUE",)

    # ---------------- EXPRESSIONS ----------------

    if isinstance(node, Assignment):
        return ("ASSIGN",
                build_tree(node.target),
                build_tree(node.value))

    if isinstance(node, BinaryOp):
        return (str(node.op),
                build_tree(node.left),
                build_tree(node.right))

    if isinstance(node, UnaryOp):
        return (str(node.op),
                build_tree(node.operand))

    if isinstance(node, TernaryOp):
        return ("TERNARY",
                build_tree(node.condition),
                build_tree(node.true_expr),
                build_tree(node.false_expr))

    if isinstance(node, CallExpr):
        return ("CALL",
                build_tree(node.function)) + \
               tuple(build_tree(a) for a in node.arguments)

    if isinstance(node, MemberAccess):
        return ("MEMBER",
                build_tree(node.object_expr),
                node.member)

    if isinstance(node, NewExpr):
        return ("NEW",
                build_tree(node.class_name)) + \
               tuple(build_tree(a) for a in node.arguments)

    if isinstance(node, ArrayAccess):
        return ("ARRAY_ACCESS",
                build_tree(node.array),
                build_tree(node.index))

    # ---------------- TYPES ----------------

    if isinstance(node, QualifiedName):
        return ("QUALIFIED_NAME", ".".join(node.parts))

    if isinstance(node, Type):
        return ("TYPE", str(node.name))

    # ---------------- LEAF NODES ----------------

    if isinstance(node, Variable):
        return node.name

    if isinstance(node, Literal):
        return node.value

    return "UNKNOWN_NODE"


# ==========================================================
# VISUAL TREE PRINTER
# ==========================================================

def print_visual(node, indent="", last=True):

    if isinstance(node, tuple):

        label = node[0]
        print(indent + ("└── " if last else "├── ") + str(label))

        indent += "    " if last else "│   "

        children = [c for c in node[1:] if c is not None]

        for i, child in enumerate(children):
            print_visual(child, indent, i == len(children) - 1)

    else:
        print(indent + ("└── " if last else "├── ") + str(node))


def print_visual_ast(ast_root):
    tree = build_tree(ast_root)
    print_visual(tree)
