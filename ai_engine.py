
import os
import time
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv(override=True)

API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini model
MODEL = "gemini-3.5-flash-lite"

# Initialize Gemini client
client = genai.Client(api_key=API_KEY) if API_KEY else None


# =====================================
# MAIN AI RESPONSE FUNCTION
# =====================================

def generate_response(prompt):

    if not client:
        return "ERROR: Gemini API key is missing. Check your .env file."

    for attempt in range(3):

        try:
            print(f"Connecting to Gemini... Attempt {attempt + 1}", flush=True)

            response = client.interactions.create(
                model=MODEL,
                input=prompt
            )

            return response.output_text or "No response generated."

        except Exception as e:

            error = str(e)

            # Retry temporary server errors
            if "503" in error or "UNAVAILABLE" in error:

                if attempt < 2:
                    time.sleep(3 * (attempt + 1))
                    continue

                return (
                    "Gemini is experiencing high demand. "
                    "Please try again after some time."
                )

            return f"Gemini API Error: {error}"

    return "Unable to generate a response."


# =====================================
# 1. CODE EXPLANATION
# =====================================

def explain_code(code, language):

    prompt = f"""
    You are an expert programming instructor.

    Explain the following {language} code.

    Include:
    1. Purpose of the program
    2. Line-by-line explanation
    3. Programming concepts used
    4. Expected output
    5. Real-world applications

    Code:
    {code}
    """

    return generate_response(prompt)


# =====================================
# 2. BUG DETECTION
# =====================================

def detect_bugs(code, language):

    prompt = f"""
    You are an expert {language} debugging assistant.

    Analyze the following code.

    Identify:
    1. Syntax errors
    2. Logical errors
    3. Runtime errors
    4. Potential security issues
    5. Corrected code

    If no obvious errors exist, clearly state that.

    Code:
    {code}
    """

    return generate_response(prompt)


# =====================================
# 3. CODE OPTIMIZATION
# =====================================

def optimize_code(code, language):

    prompt = f"""
    You are a senior software engineer.

    Optimize the following {language} code.

    Provide:
    1. Performance improvements
    2. Time complexity
    3. Space complexity
    4. Readability improvements
    5. Optimized code

    Preserve the original functionality.

    Code:
    {code}
    """

    return generate_response(prompt)


# =====================================
# 4. CODE GENERATION
# =====================================

def generate_code(requirement, language):

    prompt = f"""
    You are an expert {language} programmer.

    Generate a complete program based on this requirement:

    {requirement}

    Include:
    1. Clean and readable code
    2. Comments
    3. Explanation
    4. Sample input and output

    Return the complete solution.
    """

    return generate_response(prompt)


# =====================================
# CONNECTION STATUS
# =====================================

def check_connection():

    if not client:
        return False, "API key missing"

    try:
        response = client.interactions.create(
            model=MODEL,
            input="Reply only: Connected"
        )

        return True, response.output_text

    except Exception as e:
        return False, str(e)
