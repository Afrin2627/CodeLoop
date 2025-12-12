from registry.tools import detect_code_smells


def extract_functions(state):
    code = state["code"]
    funcs = code.count("def ")
    return {"functions": funcs}


def check_complexity(state):
    code = state["code"]
    complexity = code.count("for ") + code.count("while ")
    return {"complexity": complexity}


def detect_issues_node(state):
    return detect_code_smells(state["code"])


def suggest_improvements(state):
    score = 10 - (state["issues"] + state["complexity"])
    state["quality_score"] = score

    threshold = state.get("threshold", 7)

    if score >= threshold:
        return {"done": True}

    # Fake improvement: remove print statements
    state["code"] = state["code"].replace("print(", "# removed print(")
    return {"done": False}
