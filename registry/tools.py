# Fake smell detector
def detect_code_smells(code: str):
    smells = code.count("TODO") + code.count("print(")
    return {"issues": smells}
