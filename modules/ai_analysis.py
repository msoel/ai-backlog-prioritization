import json
import ollama


MODEL_NAME = "qwen2.5:1.5b"


def analyse_requirement(title, description, item_type):

    prompt = f"""
You are an assistant supporting Product Owners
with software backlog analysis.

Analyse the following backlog requirement.

Title: {title}

Description: {description}

Requirement type: {item_type}

Evaluate these attributes:

1. Business value
2. Urgency
3. Customer impact
4. Development effort
5. Requirement classification

Use only these values:
High, Medium, Low, Unknown.

Rules:
- Do not invent missing information.
- If effort cannot be estimated from the description,
  return Unknown.
- Distinguish explicit evidence from assumptions.
- Provide a short explanation for each assessment.
- This is decision support, not an automatic decision.

Return valid JSON using exactly this structure:

{{
    "business_value": "High",
    "urgency": "Medium",
    "customer_impact": "High",
    "development_effort": "Unknown",
    "requirement_type": "Feature",
    "explanation": "Reason for the assessment",
    "missing_information": [
        "Information needed for better assessment"
    ]
}}
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format="json"
    )

    result = json.loads(
        response["message"]["content"]
    )

    return result
