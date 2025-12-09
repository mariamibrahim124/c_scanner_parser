import re

# Patterns
var_decl_pattern = re.compile(r'\bint\s+([a-zA-Z_]\w*)\s*(=\s*[^;]+)?;')
float_assign_pattern = re.compile(r'[a-zA-Z_]\w*\s*=\s*\d+\.\d*;')
identifier_pattern = re.compile(r'\b[a-zA-Z_]\w*\b')
if_pattern = re.compile(r'\bif\s*\((.*?)\)')
else_pattern = re.compile(r'\belse\b')

# Comment patterns
comment_single = re.compile(r'//.*')
comment_block_start = re.compile(r'/\*')
comment_block_end = re.compile(r'\*/')

keywords = {"int", "return", "if", "else"}

# Load file
with open("test.cpp", "r") as f:
    lines = f.readlines()

declared_vars = set()
braces_stack = []
found_main = False
previous_was_if = False
inside_block_comment = False
errors = []

for line_no, line in enumerate(lines, start=1):
    stripped = line.strip()

    # ===== COMMENT DETECTION (no printing) =====
    if inside_block_comment:
        if comment_block_end.search(stripped):
            inside_block_comment = False
        continue

    if comment_block_start.search(stripped):
        inside_block_comment = True
        if comment_block_end.search(stripped):  # same line block
            inside_block_comment = False
        continue

    if comment_single.search(stripped):
        continue
    # ==========================================

    # Detect main
    if "main(" in stripped:
        found_main = True

    # Braces check
    for ch in line:
        if ch == "{":
            braces_stack.append("{")
        elif ch == "}":
            if not braces_stack:
                errors.append(f"Line {line_no}: Extra closing brace '}}'")
            else:
                braces_stack.pop()

    # Variable declaration
    match_decl = var_decl_pattern.search(stripped)
    if match_decl:
        var_name = match_decl.group(1)
        if var_name in declared_vars:
            errors.append(f"Line {line_no}: Variable '{var_name}' redeclared")
        declared_vars.add(var_name)

    # Use-before-declare check
    tokens = identifier_pattern.findall(stripped)
    for tok in tokens:
        if tok not in keywords:
            if tok not in declared_vars and "=" not in stripped and "int " not in stripped:
                errors.append(f"Line {line_no}: Variable '{tok}' used before declaration")

    # Missing semicolon
    if (
        stripped
        and not stripped.endswith(";")
        and not stripped.endswith("{")
        and not stripped.endswith("}")
        and not stripped.startswith("if")
        and not stripped.startswith("else")
    ):
        errors.append(f"Line {line_no}: Missing semicolon")

    # If condition check
    if_match = if_pattern.search(stripped)
    if if_match:
        condition = if_match.group(1).strip()
        if condition == "":
            errors.append(f"Line {line_no}: Empty condition in if()")
        previous_was_if = True
        continue

    # Else check
    if else_pattern.search(stripped):
        if not previous_was_if:
            errors.append(f"Line {line_no}: 'else' without matching 'if'")
        previous_was_if = False

    # Float assigned to int (simple)
    if float_assign_pattern.search(stripped):
        errors.append(f"Line {line_no}: Assigning float to int variable")


# Final checks
if not found_main:
    errors.append("No main() function found")

if braces_stack:
    errors.append("Missing closing brace '}'")

# =======================
# FINAL OUTPUT
# =======================
if errors:
    print("Syntax Error")
    for e in errors:
        print("-", e)
else:
    print("Syntax OK")
