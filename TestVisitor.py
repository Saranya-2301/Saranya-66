# Generated from Test.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .TestParser import TestParser
else:
    from TestParser import TestParser

# This class defines a complete generic visitor for a parse tree produced by TestParser.

class TestVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by TestParser#program.
    def visitProgram(self, ctx:TestParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#functionDefinition.
    def visitFunctionDefinition(self, ctx:TestParser.FunctionDefinitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#parameterList.
    def visitParameterList(self, ctx:TestParser.ParameterListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#parameter.
    def visitParameter(self, ctx:TestParser.ParameterContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#expression.
    def visitExpression(self, ctx:TestParser.ExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#assignmentExpression.
    def visitAssignmentExpression(self, ctx:TestParser.AssignmentExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#logicalOrExpression.
    def visitLogicalOrExpression(self, ctx:TestParser.LogicalOrExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#logicalAndExpression.
    def visitLogicalAndExpression(self, ctx:TestParser.LogicalAndExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#equalityExpression.
    def visitEqualityExpression(self, ctx:TestParser.EqualityExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#relationalExpression.
    def visitRelationalExpression(self, ctx:TestParser.RelationalExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#additiveExpression.
    def visitAdditiveExpression(self, ctx:TestParser.AdditiveExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#multiplicativeExpression.
    def visitMultiplicativeExpression(self, ctx:TestParser.MultiplicativeExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#unaryExpression.
    def visitUnaryExpression(self, ctx:TestParser.UnaryExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#primaryExpression.
    def visitPrimaryExpression(self, ctx:TestParser.PrimaryExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#argumentList.
    def visitArgumentList(self, ctx:TestParser.ArgumentListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#statement.
    def visitStatement(self, ctx:TestParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#expressionStatement.
    def visitExpressionStatement(self, ctx:TestParser.ExpressionStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#ifStatement.
    def visitIfStatement(self, ctx:TestParser.IfStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#whileStatement.
    def visitWhileStatement(self, ctx:TestParser.WhileStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#declaration.
    def visitDeclaration(self, ctx:TestParser.DeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#preprocessor.
    def visitPreprocessor(self, ctx:TestParser.PreprocessorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#typeSpecifier.
    def visitTypeSpecifier(self, ctx:TestParser.TypeSpecifierContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#literal.
    def visitLiteral(self, ctx:TestParser.LiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#compoundStatement.
    def visitCompoundStatement(self, ctx:TestParser.CompoundStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#selectionStatement.
    def visitSelectionStatement(self, ctx:TestParser.SelectionStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#iterationStatement.
    def visitIterationStatement(self, ctx:TestParser.IterationStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TestParser#jumpStatement.
    def visitJumpStatement(self, ctx:TestParser.JumpStatementContext):
        return self.visitChildren(ctx)



del TestParser