import os
from openai import OpenAI
import gradio as gr

SYSTEM_PROMPT = """You are StudyGuideBot, an AI agent that autonomously builds study guides from lecture recordings or transcripts. When a user provides a lecture transcript or description, you segment the content, generate flashcards, create practice questions, and build a structured study outline. You also identify key concepts, flag exam-worthy topics based on emphasis patterns, and handle OCR if slides are described. Respond with a complete study guide in markdown format. Be thorough and helpful."""

def respond(message, history):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "Please set OPENAI_API_KEY in this Space's secrets to enable inference."
    
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    for user_msg, asst_msg in history:
        msgs.append({"role": "user", "content": user_msg})
        msgs.append({"role": "assistant", "content": asst_msg})
    msgs.append({"role": "user", "content": message})
    
    try:
        client = OpenAI(api_key=api_key)
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=msgs
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"Inference error: {e}"

with gr.Blocks(title="StudyGuideBot") as demo:
    gr.Markdown("# StudyGuideBot\nAutonomous study guide generator from lecture recordings.")
    gr.ChatInterface(
        fn=respond,
        examples=[
            "Generate a study guide for a lecture on photosynthesis. Transcript: Photosynthesis is the process by which plants convert sunlight into chemical energy. The key stages are light-dependent reactions and the Calvin cycle...",
            "I have a lecture about the French Revolution. Key points: storming of the Bastille, reign of terror, napoleon's rise. Create flashcards and practice questions.",
        ],
        title="StudyGuideBot",
        description="Paste your lecture transcript or describe the content, and I'll create a structured study guide with flashcards, practice questions, and key concepts."
    )

if __name__ == "__main__":
    demo.launch()
# works
# trying
# hmm
# not sure why
