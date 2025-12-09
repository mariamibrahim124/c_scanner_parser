import re

# ===== Token Classes =====
KEYWORDS = {
    "int","float","double","char","return","if","else","while","for","main"
}

OPERATORS = {
    "+","-","*","/","=","==","!=","<=",">=","<",">"
}

SEPARATORS = {
    "(",")","{","}",";",","
}

# ===== Regex Patterns =====
token_pattern = re.compile(
    r"""
    //.*                     |   # single-line comment
    /\*[\s\S]*?\*/          |   # block comment
    [a-zA-Z_]\w*            |   # identifiers/keywords
    \d+\.\d+                |   # float numbers
    \d+                     |   # integers
    ==|!=|<=|>=             |   # logical operators
    [+\-*/=]                |   # math operators
    [{}();,]                    # separators
    """, re.VERBOSE
)


# ===== Scan File with Line Nos =====

print("=== Scanner Output ===")

with open("test.cpp", "r") as file:
    for lineno, line in enumerate(file, start=1):

        # Find tokens in this line
        matches = token_pattern.findall(line)

        for tok in matches:

            # Classify token
            if tok.startswith("//") or tok.startswith("/*"):
                category = "comment"

            elif tok in KEYWORDS:
                category = "keyword"

            elif tok in OPERATORS:
                category = "operator"

            elif tok in SEPARATORS:
                category = "separator"

            elif re.match(r"^\d+\.\d+$", tok):
                category = "float number"

            elif tok.isdigit():
                category = "integer number"

            elif re.match(r"^[a-zA-Z_]\w*$", tok):
                category = "identifier"

            else:
                category = "unknown"

            # Print with line number
            print(f"Line {lineno:<3} | {tok:<15} --> {category}")
