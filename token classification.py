grammar Test;

/* ---------------- PARSER RULES ---------------- */

program : statement* EOF ;

statement
    : assignment SEMI
    | ifStatement
    | whileStatement
    ;

assignment
    : ID ASSIGN expr
    ;

ifStatement
    : IF LPAREN condition RPAREN LBRACE statement* RBRACE
    ;

whileStatement
    : WHILE LPAREN condition RPAREN LBRACE statement* RBRACE
    ;

/* Condition uses relational operator token */
condition
    : expr REL_OP expr
    ;

/* Expression with precedence */
expr
    : expr op=(MUL | DIV) expr
    | expr op=(PLUS | MINUS) expr
    | NUMBER
    | ID
    | LPAREN expr RPAREN
    ;

/* ---------------- LEXER RULES ---------------- */

/* Keywords */
IF      : 'if';
WHILE   : 'while';

/* Operators */
ASSIGN  : '=';
PLUS    : '+';
MINUS   : '-';
MUL     : '*';
DIV     : '/';

/* Relational Operators (Single Token Group) */
REL_OP
    : '<='
    | '>='
    | '=='
    | '!='
    | '<'
    | '>'
    ;

/* Symbols */
LPAREN  : '(';
RPAREN  : ')';
LBRACE  : '{';
RBRACE  : '}';
SEMI    : ';';

/* Identifier */
ID : [a-zA-Z_] [a-zA-Z_0-9]* ;

/* Numbers */
NUMBER : [0-9]+ ('.' [0-9]+)? ;

/* Comments */
LINE_COMMENT : '//' ~[\r\n]* -> skip ;
BLOCK_COMMENT : '/*' .*? '*/' -> skip ;

/* Whitespace */
WS : [ \t\r\n]+ -> skip ;

/* Error Handling */
ERROR_CHAR : . ;
