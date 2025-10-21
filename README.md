# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers.",
      "The system shall perform subtraction of two floating-point numbers.",
      "The system shall perform multiplication of two floating-point numbers.",
      "The system shall perform division of two floating-point numbers.",
      "The system shall maintain the current calculation result.",
      "The system shall provide functionality to reset the calculator state.",
      "The system shall display a menu with available operations.",
      "The system shall handle user menu selection and number input.",
      "The system shall execute selected operations and display results.",
      "The system shall manage application startup and termination."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second.",
      "Application shall not exceed 50MB of RAM.",
      "Application shall start within 3 seconds.",
      "System shall handle all input errors gracefully without crashing.",
      "Arithmetic operations shall maintain floating-point precision.",
      "System shall continue operation after handling errors.",
      "Menu options shall be clearly labeled and numbered.",
      "System shall provide immediate feedback for all user actions.",
      "Error messages shall be clear and informative.",
      "Users shall be able to return to main menu after each operation.",
      "Application shall follow object-oriented design principles.",
      "Business logic shall be separated from user interface.",
      "Code shall include appropriate comments and documentation."
    ],
    "constraints": [
      "Application limited to basic arithmetic operations.",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float)",
          "subtract(a: float, b: float)",
          "multiply(a: float, b: float)",
          "divide(a: float, b: float)",
          "getResult()",
          "clear()"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start()",
          "showMenu()",
          "getNumberInput(prompt: str)",
          "performCalculation(choice: str)"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "association",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "control"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "start()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "User",
          "message": "showMenu()"
        },
        {
          "order": 3,
          "from": "User",
          "to": "CalculatorUI",
          "message": "selectOption(\"1\") (Addition)"
        },
        {
          "order": 4,
          "from": "CalculatorUI",
          "to": "User",
          "message": "requestNumber(\"Enter first number:\")"
        },
        {
          "order": 5,
          "from": "User",
          "to": "CalculatorUI",
          "message": "inputNumber(10.5)"
        },
        {
          "order": 6,
          "from": "CalculatorUI",
          "to": "User",
          "message": "requestNumber(\"Enter second number:\")"
        },
        {
          "order": 7,
          "from": "User",
          "to": "CalculatorUI",
          "message": "inputNumber(2.3)"
        },
        {
          "order": 8,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(10.5, 2.3)"
        },
        {
          "order": 9,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return result (12.8)"
        },
        {
          "order": 10,
          "from": "CalculatorUI",
          "to": "User",
          "message": "displayResult(\"10.5 + 2.3 = 12.8\")"
        },
        {
          "order": 11,
          "from": "CalculatorUI",
          "to": "User",
          "message": "showMenu()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "User"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC-ADD"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC-SUB"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC-MUL"
          },
          {
            "name": "Perform Division",
            "alias": "UC-DIV"
          },
          {
            "name": "Clear Calculator",
            "alias": "UC-CLR"
          },
          {
            "name": "Exit Application",
            "alias": "UC-EXIT"
          }
        ]
      },
      "associations": [
        {
          "from": "User",
          "to": "UC-ADD"
        },
        {
          "from": "User",
          "to": "UC-SUB"
        },
        {
          "from": "User",
          "to": "UC-MUL"
        },
        {
          "from": "User",
          "to": "UC-DIV"
        },
        {
          "from": "User",
          "to": "UC-CLR"
        },
        {
          "from": "User",
          "to": "UC-EXIT"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-a9b8083e/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-a9b8083e/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
