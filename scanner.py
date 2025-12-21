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

# ===== Regex Pattern =====
token_pattern = re.compile(
    r"""
    //.*                    |   # single-line comment
    /\*[\s\S]*?\*/          |   # block comment
    ==|!=|<=|>=             |   # logical operators
    [+\-*/=]                |   # math operators
    [a-zA-Z_]\w*            |   # identifiers / keywords
    \d+\.\d+                |   # float numbers
    \d+                     |   # integers
    [{}();,]                    # separators
    """,
    re.VERBOSE
)

print("=== Scanner Output ===")

with open("test.cpp", "r") as file:
    code = file.read()

for match in token_pattern.finditer(code):
    tok = match.group()
    start_pos = match.start()

    # ===== Line number only =====
    line_no = code.count("\n", 0, start_pos) + 1

    # ===== Classify token =====
    if tok.startswith("//"):
        category = "comment"
    elif tok.startswith("/*"):
        category = "Block comment"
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

    print(f"Line {line_no:<3} | {tok:<25} --> {category}")
