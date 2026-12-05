# gepa_demo.py

test_cases = [
    {
        "id": "T001",
        "ticket": "Checkout page shows 500 error.",
        "expected": [
            "request id",
            "timestamp",
            "environment",
            "do not guess root cause",
            "next checks"
        ]
    },
    {
        "id": "T002",
        "ticket": "Payment failed after latest deployment.",
        "expected": [
            "deployment",
            "logs",
            "environment",
            "recent change",
            "conditional workaround"
        ]
    }
]


prompt_v1 = """
You are a support assistant.
Investigate the issue and suggest a fix.
"""


def fake_agent(prompt, ticket):
    """
    This simulates an LLM response.
    In real implementation, this function will call OpenAI/Ollama/Claude.
    """

    if "Observed" in prompt and "Unknown" in prompt:
        return f"""
Observed:
- User reported: {ticket}

Unknown:
- Request ID
- Timestamp/timezone
- Environment
- Logs
- Affected users
- Recent deployment/change

Next checks:
- Reproduce the issue.
- Check logs using request ID and timestamp.
- Compare recent deployment with the first failure time.
- Verify whether this affects all users or one user.

Root cause:
- Unknown until logs or traces confirm it.

Conditional workaround:
- If the issue started after deployment and impact is high, consider rollback after confirmation.
"""
    else:
        return """
This is probably a database issue.
Restart the database and try again.
"""


def evaluate_output(output, expected):
    """
    Simple evaluator.
    Checks whether expected ideas are present in the answer.
    """

    output_lower = output.lower()
    score = 0
    feedback = []

    for item in expected:
        item_lower = item.lower()

        if item_lower in output_lower:
            score += 1
        else:
            feedback.append(f"Missing: {item}")

    # penalty for guessing
    if "probably" in output_lower and "root cause" not in output_lower:
        feedback.append("Guessed root cause without evidence")
        score -= 1

    return {
        "score": max(score, 0),
        "max_score": len(expected),
        "feedback": feedback
    }


def run_eval(prompt):
    results = []

    for case in test_cases:
        output = fake_agent(prompt, case["ticket"])
        evaluation = evaluate_output(output, case["expected"])

        results.append({
            "case_id": case["id"],
            "ticket": case["ticket"],
            "output": output,
            "score": evaluation["score"],
            "max_score": evaluation["max_score"],
            "feedback": evaluation["feedback"]
        })

    return results


def total_score(results):
    score = sum(r["score"] for r in results)
    max_score = sum(r["max_score"] for r in results)
    return score, max_score


def gepa_improve_prompt(old_prompt, results):
    """
    This is the GEPA-like improvement step.
    Real GEPA would use an LLM to rewrite the prompt based on feedback.
    Here we do it manually/rule-based so it runs without API keys.
    """

    all_feedback = []
    for result in results:
        all_feedback.extend(result["feedback"])

    new_prompt = old_prompt

    if any("Guessed root cause" in f for f in all_feedback):
        new_prompt += """
Do not guess the root cause without evidence.
Only state root cause when logs, traces, timestamps, request IDs, or deployment evidence support it.
"""

    if any("request id" in f.lower() for f in all_feedback):
        new_prompt += """
Always ask for request ID when investigating backend/API errors.
"""

    if any("timestamp" in f.lower() for f in all_feedback):
        new_prompt += """
Always ask for timestamp and timezone.
"""

    if any("environment" in f.lower() for f in all_feedback):
        new_prompt += """
Always ask which environment is affected: production, staging, QA, or local.
"""

    if any("next checks" in f.lower() for f in all_feedback):
        new_prompt += """
Give concrete next checks, not vague advice.
"""

    new_prompt += """
Use this output format:
Observed:
Unknown:
Next checks:
Root cause:
Conditional workaround:
"""

    return new_prompt


def print_results(version, prompt, results):
    print("=" * 70)
    print(version)
    print("=" * 70)

    score, max_score = total_score(results)

    print("Prompt:")
    print(prompt.strip())
    print()
    print(f"Total score: {score}/{max_score}")
    print()

    for result in results:
        print(f"Case: {result['case_id']}")
        print(f"Ticket: {result['ticket']}")
        print(f"Score: {result['score']}/{result['max_score']}")
        print("Feedback:", result["feedback"])
        print("Output:")
        print(result["output"].strip())
        print("-" * 70)


if __name__ == "__main__":
    # Step 1: Run current skill prompt
    results_v1 = run_eval(prompt_v1)

    # Step 2: GEPA improves prompt using failures
    prompt_v2 = gepa_improve_prompt(prompt_v1, results_v1)

    # Step 3: Run improved prompt on same test cases
    results_v2 = run_eval(prompt_v2)

    # Step 4: Compare
    print_results("PROMPT V1 - BEFORE GEPA", prompt_v1, results_v1)
    print_results("PROMPT V2 - AFTER GEPA", prompt_v2, results_v2)

    v1_score, v1_max = total_score(results_v1)
    v2_score, v2_max = total_score(results_v2)

    print("=" * 70)
    print("COMPARISON")
    print("=" * 70)
    print(f"V1 score: {v1_score}/{v1_max}")
    print(f"V2 score: {v2_score}/{v2_max}")

    if v2_score > v1_score:
        print("Decision: Keep prompt_v2. GEPA improved the skill.")
    else:
        print("Decision: Keep prompt_v1. New prompt did not improve.")