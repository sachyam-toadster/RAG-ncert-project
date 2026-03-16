import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

MODEL_NAME = "microsoft/Phi-3-mini-4k-instruct"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float16,
    device_map="auto"
)

generator = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer
)


def generate_questions(context):

    prompt = f"""
You are a CBSE exam paper setter.

Using the NCERT content below, generate questions in the following format.

1. 3 MCQ questions with 4 options each.
2. 2 short answer questions (2 marks).
3. 1 long answer question (5 marks).

Context:
{context}

Format your output like this:

MCQ:
1.
A)
B)
C)
D)

2.

Short Answer (2 Marks):

Long Answer (5 Marks):
"""

    result = generator(
        prompt,
        max_new_tokens=500,
        temperature=0.7,
        do_sample=True
    )

    return result[0]["generated_text"]