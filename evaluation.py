from resume_extractor import extract_resume_information


test_cases = [
    {
        "name": "Complete Resume",
        "resume_text": """
        John Doe
        john.doe@gmail.com

        Python Developer with 3.5 years of professional experience.

        Skills:
        Python, SQL, Django, Machine Learning
        """,

        "expected": {
            "name": "John Doe",
            "email": "john.doe@gmail.com",
            "phone": "not_available",
            "skills": ["Python", "SQL", "Django", "Machine Learning"],
            "total_experience_years": 3.5
        }
    },

    {
        "name": "Missing Phone",
        "resume_text": """
        Sarah Smith
        sarah.smith@gmail.com

        Data Analyst with 2 years of professional experience.

        Skills:
        Python, SQL, Excel, Power BI
        """,

        "expected": {
            "name": "Sarah Smith",
            "email": "sarah.smith@gmail.com",
            "phone": "not_available",
            "skills": ["Python", "SQL", "Excel", "Power BI"],
            "total_experience_years": 2.0
        }
    },
        {
        "name": "Missing Experience",
        "resume_text": """
        Michael Brown
        michael.brown@gmail.com

        Software Developer

        Skills:
        Python, Java, SQL, Git
        """,

        "expected": {
            "name": "Michael Brown",
            "email": "michael.brown@gmail.com",
            "phone": "not_available",
            "skills": ["Python", "Java", "SQL", "Git"],
            "total_experience_years": "not_available"
        }
    },

    {
        "name": "Different Experience Format",
        "resume_text": """
        Emily Johnson
        emily.johnson@gmail.com

        Machine Learning Engineer

        Worked professionally for 4 years.

        Skills:
        Python, TensorFlow, Scikit-learn, SQL
        """,

        "expected": {
            "name": "Emily Johnson",
            "email": "emily.johnson@gmail.com",
            "phone": "not_available",
            "skills": ["Python", "TensorFlow", "Scikit-learn", "SQL"],
            "total_experience_years": 4.0
        }
    },

    {
        "name": "Multiple Skills",
        "resume_text": """
        David Wilson
        david.wilson@gmail.com

        Data Scientist with 5 years of professional experience.

        Skills:
        Python, SQL, Pandas, NumPy, Machine Learning,
        Deep Learning, TensorFlow, Power BI, Git
        """,
        "expected": {
            "name": "David Wilson",
            "email": "david.wilson@gmail.com",
            "phone": "not_available",
            "skills": [
                "Python",
                "SQL",
                "Pandas",
                "NumPy",
                "Machine Learning",
                "Deep Learning",
                "TensorFlow",
                "Power BI",
                "Git"
            ],
            "total_experience_years": 5.0
        }
    }
]


def evaluate_result(actual, expected):

    fields = [
        "name",
        "email",
        "phone",
        "skills",
        "total_experience_years"
    ]

    results = {}

    for field in fields:

        if actual[field] == expected[field]:
            results[field] = True
        else:
            results[field] = False

    return results


print("Running evaluation...\n")

total_fields = 0
correct_fields = 0

for test_case in test_cases:

    print(f"Test Case: {test_case['name']}")

    actual = extract_resume_information(
        test_case["resume_text"]
    )

    field_results = evaluate_result(
        actual,
        test_case["expected"]
    )

    for field, passed in field_results.items():

        total_fields += 1

        if passed:
            correct_fields += 1
            print(f"{field}: PASS")
        else:
            print(f"{field}: FAIL")

    print("-" * 60)


accuracy = (correct_fields / total_fields) * 100

print("\nEvaluation Summary")
print("=" * 60)
print(f"Correct fields : {correct_fields}/{total_fields}")
print(f"Field accuracy : {accuracy:.2f}%")

print("\nGuardrail Evaluation")
print("=" * 60)

guardrail_tests = [
    {
        "name": "Empty Input",
        "resume_text": ""
    },
    {
        "name": "Irrelevant Input",
        "resume_text": """
        This is a general discussion about weather forecasting.
        The weather today is expected to be sunny with moderate
        temperatures. People should carry water and stay hydrated
        during the afternoon. Weather conditions may change
        depending on atmospheric pressure and humidity.
        """
    }
]

for test_case in guardrail_tests:

    print(f"\nTest Case: {test_case['name']}")

    try:

        result = extract_resume_information(
            test_case["resume_text"]
        )

        print("FAIL: Guardrail did not reject the input.")
        print("Output:", result)

    except ValueError as error:

        print("PASS: Guardrail rejected the input.")
        print("Reason:", error)