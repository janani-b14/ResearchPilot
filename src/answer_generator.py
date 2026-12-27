
def generate_answer(query, evidence, client):
    """Generate an evidence-grounded answer using Groq."""

    if not evidence:
        return "I couldn't find relevant evidence in the uploaded papers."

    context = ""

    for item in evidence:
        context += (
            f"\nSource: {item['paper']}\n"
            f"Page: {item['page']}\n"
            f"Passage: {item['passage']}\n"
        )

    prompt = f"""
You are ResearchPilot, an academic research assistant.

Answer the user's question using ONLY the evidence provided.

Rules:
1. Do not invent facts or information.
2. If the evidence is insufficient, clearly say so.
3. Cite the source and page number for factual claims.
4. Use clear, concise academic language.
5. Distinguish evidence from interpretation.

Research evidence:
{context}

User question:
{query}

Provide your answer with citations.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a careful, evidence-grounded research assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content
