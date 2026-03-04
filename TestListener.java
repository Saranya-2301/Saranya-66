// Generated from Test.g4 by ANTLR 4.13.2
import org.antlr.v4.runtime.tree.ParseTreeListener;

/**
 * This interface defines a complete listener for a parse tree produced by
 * {@link TestParser}.
 */
public interface TestListener extends ParseTreeListener {
	/**
	 * Enter a parse tree produced by {@link TestParser#program}.
	 * @param ctx the parse tree
	 */
	void enterProgram(TestParser.ProgramContext ctx);
	/**
	 * Exit a parse tree produced by {@link TestParser#program}.
	 * @param ctx the parse tree
	 */
	void exitProgram(TestParser.ProgramContext ctx);
	/**
	 * Enter a parse tree produced by {@link TestParser#statement}.
	 * @param ctx the parse tree
	 */
	void enterStatement(TestParser.StatementContext ctx);
	/**
	 * Exit a parse tree produced by {@link TestParser#statement}.
	 * @param ctx the parse tree
	 */
	void exitStatement(TestParser.StatementContext ctx);
	/**
	 * Enter a parse tree produced by {@link TestParser#assignment}.
	 * @param ctx the parse tree
	 */
	void enterAssignment(TestParser.AssignmentContext ctx);
	/**
	 * Exit a parse tree produced by {@link TestParser#assignment}.
	 * @param ctx the parse tree
	 */
	void exitAssignment(TestParser.AssignmentContext ctx);
	/**
	 * Enter a parse tree produced by {@link TestParser#ifStatement}.
	 * @param ctx the parse tree
	 */
	void enterIfStatement(TestParser.IfStatementContext ctx);
	/**
	 * Exit a parse tree produced by {@link TestParser#ifStatement}.
	 * @param ctx the parse tree
	 */
	void exitIfStatement(TestParser.IfStatementContext ctx);
	/**
	 * Enter a parse tree produced by {@link TestParser#whileStatement}.
	 * @param ctx the parse tree
	 */
	void enterWhileStatement(TestParser.WhileStatementContext ctx);
	/**
	 * Exit a parse tree produced by {@link TestParser#whileStatement}.
	 * @param ctx the parse tree
	 */
	void exitWhileStatement(TestParser.WhileStatementContext ctx);
	/**
	 * Enter a parse tree produced by {@link TestParser#condition}.
	 * @param ctx the parse tree
	 */
	void enterCondition(TestParser.ConditionContext ctx);
	/**
	 * Exit a parse tree produced by {@link TestParser#condition}.
	 * @param ctx the parse tree
	 */
	void exitCondition(TestParser.ConditionContext ctx);
	/**
	 * Enter a parse tree produced by {@link TestParser#expr}.
	 * @param ctx the parse tree
	 */
	void enterExpr(TestParser.ExprContext ctx);
	/**
	 * Exit a parse tree produced by {@link TestParser#expr}.
	 * @param ctx the parse tree
	 */
	void exitExpr(TestParser.ExprContext ctx);
}