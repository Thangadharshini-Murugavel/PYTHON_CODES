'''P8 – Student Marks Analyzer
Intermediate–Hard
Create a function analyze_marks().

Requirements:
1. Accept a list of integer marks.
2. Return a dictionary containing:
   - "total" – sum of marks.
   - "average" – average marks.
   - "highest" – highest mark.
3. Use type hints for the parameter and return type.
4. Display the returned dictionary.'''

def analyze_marks(marks: list[int]) -> dict:
    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)

    return {
        "total": total,
        "average": average,
        "highest": highest
    }

result = analyze_marks([55,65,78,88,99])

print(result)