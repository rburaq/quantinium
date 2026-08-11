#!/bin/bash

# In a typical local environment, we would activate the virtual environment here:
# source venv/bin/activate

# Execute the test suite using pytest
# We use the same flags required for the Colab environment (headless Chrome)
pytest test_visualizer.py --webdriver=Chrome --headless

# Capture the exit code of the pytest command
RESULT=$?

# Check if tests passed
if [ $RESULT -eq 0 ]; then
  echo "Tests passed successfully!"
  exit 0
else
  echo "Tests failed with exit code $RESULT"
  exit 1
fi
