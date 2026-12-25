from modules.ai_analysis import analyse_requirement


result = analyse_requirement(
    title="Password Reset Functionality",
    description=(
        "Users cannot reset their passwords "
        "when they forget them. They need a "
        "secure password recovery option."
    ),
    item_type="Feature"
)

print("\nAI ANALYSIS RESULT")
print("------------------")

for key, value in result.items():
    print(f"{key}: {value}")
