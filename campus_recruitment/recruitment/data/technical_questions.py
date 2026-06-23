"""Technical MCQ questions — adapted from Oracle/SQL placement papers."""

questions = [
    {
        "q": "Which SQL command is used to see the current user name?",
        "options": ["SHOW USER", "SELECT USER", "WHOAMI", "CURRENT_USER"],
        "answer": "SHOW USER",
    },
    {
        "q": "Which pseudocolumn returns the unique address of a row in Oracle?",
        "options": ["ROWNUM", "ROWID", "UID", "NEXTVAL"],
        "answer": "ROWID",
    },
    {
        "q": "Which function returns 1, 0 or -1 depending on the value's sign?",
        "options": ["ABS", "SIGN", "MOD", "NVL"],
        "answer": "SIGN",
    },
    {
        "q": "Which date function returns a numeric value in Oracle?",
        "options": ["SYSDATE", "ADD_MONTHS", "MONTHS_BETWEEN", "LAST_DAY"],
        "answer": "MONTHS_BETWEEN",
    },
    {
        "q": "What is the maximum number of triggers that can be applied to a single table in Oracle?",
        "options": ["8", "10", "12", "16"],
        "answer": "12",
    },
    {
        "q": "Which of the following is NOT a valid PL/SQL exception?",
        "options": ["NO_DATA_FOUND", "TOO_MANY_ROWS", "ZERO_DIVIDE", "ARRAY_INDEX_OUT_OF_BOUNDS"],
        "answer": "ARRAY_INDEX_OUT_OF_BOUNDS",
    },
    {
        "q": "Which cursor attribute returns TRUE if a cursor is currently open?",
        "options": ["%FOUND", "%NOTFOUND", "%ISOPEN", "%ROWCOUNT"],
        "answer": "%ISOPEN",
    },
    {
        "q": "Which command is used to remove duplicate rows from a query result?",
        "options": ["UNIQUE", "DISTINCT", "REMOVE", "FILTER"],
        "answer": "DISTINCT",
    },
    {
        "q": "Which join returns all rows when there is a match in either left or right table?",
        "options": ["INNER JOIN", "LEFT JOIN", "FULL OUTER JOIN", "CROSS JOIN"],
        "answer": "FULL OUTER JOIN",
    },
    {
        "q": "What is the default isolation level in most SQL databases?",
        "options": ["READ UNCOMMITTED", "READ COMMITTED", "REPEATABLE READ", "SERIALIZABLE"],
        "answer": "READ COMMITTED",
    },
    {
        "q": "Which clause is used to filter groups in a SELECT with GROUP BY?",
        "options": ["WHERE", "HAVING", "FILTER", "GROUP"],
        "answer": "HAVING",
    },
    {
        "q": "Which data structure uses LIFO (Last In First Out)?",
        "options": ["Queue", "Stack", "Linked List", "Tree"],
        "answer": "Stack",
    },
    {
        "q": "The time complexity of binary search on a sorted array of n elements is:",
        "options": ["O(n)", "O(n log n)", "O(log n)", "O(1)"],
        "answer": "O(log n)",
    },
    {
        "q": "Which of the following is NOT an OOP principle?",
        "options": ["Encapsulation", "Inheritance", "Polymorphism", "Compilation"],
        "answer": "Compilation",
    },
    {
        "q": "Which normal form removes transitive dependencies from a relation?",
        "options": ["1NF", "2NF", "3NF", "BCNF"],
        "answer": "3NF",
    },
]
