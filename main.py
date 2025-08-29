from fastapi import FastAPI, Request
from pydantic import BaseModel
from typing import List
import re

app = FastAPI()

# Input model
class InputData(BaseModel):
    data: List[str]

# Hardcoded user details
FULL_NAME = "john_doe"
DOB = "17091999"
EMAIL = "john@xyz.com"
ROLL = "ABCD123"

def is_number(s: str):
    return re.fullmatch(r"-?\d+", s) is not None

def alternating_caps(s: str):
    result = []
    upper = True
    for ch in s:
        if upper:
            result.append(ch.upper())
        else:
            result.append(ch.lower())
        upper = not upper
    return "".join(result)

@app.post("/bfhl")
async def bfhl(input_data: InputData):
    try:
        numbers = []
        evens = []
        odds = []
        alphabets = []
        specials = []

        for item in input_data.data:
            if is_number(item):
                numbers.append(int(item))
                if int(item) % 2 == 0:
                    evens.append(item)
                else:
                    odds.append(item)
            elif item.isalpha():
                alphabets.append(item.upper())
            else:
                specials.append(item)

        total_sum = str(sum(numbers))
        concat_alpha = "".join(alphabets)[::-1]  # reverse
        concat_alpha = alternating_caps(concat_alpha)

        return {
            "is_success": True,
            "user_id": f"{FULL_NAME}_{DOB}",
            "email": EMAIL,
            "roll_number": ROLL,
            "odd_numbers": odds,
            "even_numbers": evens,
            "alphabets": alphabets,
            "special_characters": specials,
            "sum": total_sum,
            "concat_string": concat_alpha
        }

    except Exception as e:
        return {"is_success": False, "error": str(e)}
