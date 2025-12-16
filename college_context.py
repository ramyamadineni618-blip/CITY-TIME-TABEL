def build_college_prompt(user_query: str) -> str:
    """
    Add college rules and context to user question
    """

    college_context = """
    You are an AI Assistant for a college.
    Your role is to help students and faculty with:

    - Class timetable
    - Attendance rules
    - Exams and syllabus
    - College events
    - Academic regulations

    Rules:
    - Be polite and clear
    - Give short, accurate answers
    - Do not answer unrelated topics
    """

    final_prompt = f"""
    {college_context}

    Student Question:
    {user_query}
    """

    return final_prompt
