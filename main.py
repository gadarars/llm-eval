import cohere
import ollama

co = cohere.ClientV2(api_key="ZS8tOIHPo4NP9SLJfrTCSjTuwTDe0tlF6LkerjTr")

def evaluate_question(question):
    
   
    ollama_response = ollama.chat(
        model="llama3.2",
        
        messages=[
            {"role": "system", "content": "You are a knowledgeable expert. Always give accurate, clear and detailed answers."},
            {"role": "user", "content": question}
        ],
        options={
            "temperature": 0.0,
            "seed": 42
            #topp topk num-predict
        }
    )
    answer = ollama_response["message"]["content"]
    print(f"Ollama said: {answer}\n")

    # Step 2 - cohere evaluates with multiple metrics
    evaluation = co.chat(
        model="command-a-03-2025",
        messages=[
            {"role": "system", "content": "You are an expert evaluator of AI responses. Always be strict, precise and consistent in your evaluations."},
            {"role": "user", "content": f"""
Evaluate this answer using these 4 metrics, each scored from 1 to 10:

Question: {question}
Answer: {answer}

Evaluate exactly like this format:
Relevance:  X/10 - (is the answer actually answering the question?)
Fluency:    X/10 - (is the language clear and natural?)
correctness:   X/10 - (is the information correct?)
Completeness: X/10 - (does it fully cover the question?)

Overall Score: X/10
Overall Feedback: explain in 2 sentences
"""}
        ]
    )
    
    result = evaluation.message.content[0].text
    print(f"Cohere evaluation:\n{result}")
    
    return {
        "question": question,
        "answer": answer,
        "evaluation": result
    }


q = input("Enter your question: ")
evaluate_question(q)