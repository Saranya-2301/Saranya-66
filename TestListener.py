# Generated from Test.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .TestParser import TestParser
else:
    from TestParser import TestParser

# This class defines a complete listener for a parse tree produced by TestParser.
class TestListener(ParseTreeListener):

    # Enter a parse tree produced by TestParser#program.
    def enterProgram(self, ctx:TestParser.ProgramContext):
        pass

    # Exit a parse tree produced by TestParser#program.
    def exitProgram(self, ctx:TestParser.ProgramContext):
        pass


    # Enter a parse tree produced by TestParser#functionDefinition.
    def enterFunctionDefinition(self, ctx:TestParser.FunctionDefinitionContext):
        pass

    # Exit a parse tree produced by TestParser#functionDefinition.
    def exitFunctionDefinition(self, ctx:TestParser.FunctionDefinitionContext):
        pass


    # Enter a parse tree produced by TestParser#parameterList.
    def enterParameterList(self, ctx:TestParser.ParameterListContext):
        pass

    # Exit a parse tree produced by TestParser#parameterList.
    def exitParameterList(self, ctx:TestParser.ParameterListContext):
        pass


    # Enter a parse tree produced by TestParser#parameter.
    def enterParameter(self, ctx:TestParser.ParameterContext):
        pass

    # Exit a parse tree produced by TestParser#parameter.
    def exitParameter(self, ctx:TestParser.ParameterContext):
        pass


    # Enter a parse tree produced by TestParser#expression.
    def enterExpression(self, ctx:TestParser.ExpressionContext):
        pass

    # Exit a parse tree produced by TestParser#expression.
    def exitExpression(self, ctx:TestParser.ExpressionContext):
        pass


    # Enter a parse tree produced by TestParser#assignmentExpression.
    def enterAssignmentExpression(self, ctx:TestParser.AssignmentExpressionContext):
        pass

    # Exit a parse tree produced by TestParser#assignmentExpression.
    def exitAssignmentExpression(self, ctx:TestParser.AssignmentExpressionContext):
        pass


    # Enter a parse tree produced by TestParser#logicalOrExpression.
    def enterLogicalOrExpression(self, ctx:TestParser.LogicalOrExpressionContext):
        pass

    # Exit a parse tree produced by TestParser#logicalOrExpression.
    def exitLogicalOrExpression(self, ctx:TestParser.LogicalOrExpressionContext):
        pass


    # Enter a parse tree produced by TestParser#logicalAndExpression.
    def enterLogicalAndExpression(self, ctx:TestParser.LogicalAndExpressionContext):
        pass

    # Exit a parse tree produced by TestParser#logicalAndExpression.
    def exitLogicalAndExpression(self, ctx:TestParser.LogicalAndExpressionContext):
        pass


    # Enter a parse tree produced by TestParser#equalityExpression.
    def enterEqualityExpression(self, ctx:TestParser.EqualityExpressionContext):
        pass

    # Exit a parse tree produced by TestParser#equalityExpression.
    def exitEqualityExpression(self, ctx:TestParser.EqualityExpressionContext):
        pass


    # Enter a parse tree produced by TestParser#relationalExpression.
    def enterRelationalExpression(self, ctx:TestParser.RelationalExpressionContext):
        pass

    # Exit a parse tree produced by TestParser#relationalExpression.
    def exitRelationalExpression(self, ctx:TestParser.RelationalExpressionContext):
        pass


    # Enter a parse tree produced by TestParser#additiveExpression.
    def enterAdditiveExpression(self, ctx:TestParser.AdditiveExpressionContext):
        pass

    # Exit a parse tree produced by TestParser#additiveExpression.
    def exitAdditiveExpression(self, ctx:TestParser.AdditiveExpressionContext):
        pass


    # Enter a parse tree produced by TestParser#multiplicativeExpression.
    def enterMultiplicativeExpression(self, ctx:TestParser.MultiplicativeExpressionContext):
        pass

    # Exit a parse tree produced by TestParser#multiplicativeExpression.
    def exitMultiplicativeExpression(self, ctx:TestParser.MultiplicativeExpressionContext):
        pass


    # Enter a parse tree produced by TestParser#unaryExpression.
    def enterUnaryExpression(self, ctx:TestParser.UnaryExpressionContext):
        pass

    # Exit a parse tree produced by TestParser#unaryExpression.
    def exitUnaryExpression(self, ctx:TestParser.UnaryExpressionContext):
        pass


    # Enter a parse tree produced by TestParser#primaryExpression.
    def enterPrimaryExpression(self, ctx:TestParser.PrimaryExpressionContext):
        pass

    # Exit a parse tree produced by TestParser#primaryExpression.
    def exitPrimaryExpression(self, ctx:TestParser.PrimaryExpressionContext):
        pass


    # Enter a parse tree produced by TestParser#argumentList.
    def enterArgumentList(self, ctx:TestParser.ArgumentListContext):
        pass

    # Exit a parse tree produced by TestParser#argumentList.
    def exitArgumentList(self, ctx:TestParser.ArgumentListContext):
        pass


    # Enter a parse tree produced by TestParser#statement.
    def enterStatement(self, ctx:TestParser.StatementContext):
        pass

    # Exit a parse tree produced by TestParser#statement.
    def exitStatement(self, ctx:TestParser.StatementContext):
        pass


    # Enter a parse tree produced by TestParser#expressionStatement.
    def enterExpressionStatement(self, ctx:TestParser.ExpressionStatementContext):
        pass

    # Exit a parse tree produced by TestParser#expressionStatement.
    def exitExpressionStatement(self, ctx:TestParser.ExpressionStatementContext):
        pass


    # Enter a parse tree produced by TestParser#ifStatement.
    def enterIfStatement(self, ctx:TestParser.IfStatementContext):
        pass

    # Exit a parse tree produced by TestParser#ifStatement.
    def exitIfStatement(self, ctx:TestParser.IfStatementContext):
        pass


    # Enter a parse tree produced by TestParser#whileStatement.
    def enterWhileStatement(self, ctx:TestParser.WhileStatementContext):
        pass

    # Exit a parse tree produced by TestParser#whileStatement.
    def exitWhileStatement(self, ctx:TestParser.WhileStatementContext):
        pass


    # Enter a parse tree produced by TestParser#declaration.
    def enterDeclaration(self, ctx:TestParser.DeclarationContext):
        pass

    # Exit a parse tree produced by TestParser#declaration.
    def exitDeclaration(self, ctx:TestParser.DeclarationContext):
        pass


    # Enter a parse tree produced by TestParser#preprocessor.
    def enterPreprocessor(self, ctx:TestParser.PreprocessorContext):
        pass

    # Exit a parse tree produced by TestParser#preprocessor.
    def exitPreprocessor(self, ctx:TestParser.PreprocessorContext):
        pass


    # Enter a parse tree produced by TestParser#typeSpecifier.
    def enterTypeSpecifier(self, ctx:TestParser.TypeSpecifierContext):
        pass

    # Exit a parse tree produced by TestParser#typeSpecifier.
    def exitTypeSpecifier(self, ctx:TestParser.TypeSpecifierContext):
        pass


    # Enter a parse tree produced by TestParser#literal.
    def enterLiteral(self, ctx:TestParser.LiteralContext):
        pass

    # Exit a parse tree produced by TestParser#literal.
    def exitLiteral(self, ctx:TestParser.LiteralContext):
        pass


    # Enter a parse tree produced by TestParser#compoundStatement.
    def enterCompoundStatement(self, ctx:TestParser.CompoundStatementContext):
        pass

    # Exit a parse tree produced by TestParser#compoundStatement.
    def exitCompoundStatement(self, ctx:TestParser.CompoundStatementContext):
        pass


    # Enter a parse tree produced by TestParser#selectionStatement.
    def enterSelectionStatement(self, ctx:TestParser.SelectionStatementContext):
        pass

    # Exit a parse tree produced by TestParser#selectionStatement.
    def exitSelectionStatement(self, ctx:TestParser.SelectionStatementContext):
        pass


    # Enter a parse tree produced by TestParser#iterationStatement.
    def enterIterationStatement(self, ctx:TestParser.IterationStatementContext):
        pass

    # Exit a parse tree produced by TestParser#iterationStatement.
    def exitIterationStatement(self, ctx:TestParser.IterationStatementContext):
        pass


    # Enter a parse tree produced by TestParser#jumpStatement.
    def enterJumpStatement(self, ctx:TestParser.JumpStatementContext):
        pass

    # Exit a parse tree produced by TestParser#jumpStatement.
    def exitJumpStatement(self, ctx:TestParser.JumpStatementContext):
        pass



del TestParser