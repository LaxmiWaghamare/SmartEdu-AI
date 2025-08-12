import os
from typing import List, Dict, Any
import json

# Attempt to import OpenAI; degrade gracefully if unavailable
try:
    import openai  # type: ignore
    _OPENAI_AVAILABLE = True
except Exception:
    openai = None  # type: ignore
    _OPENAI_AVAILABLE = False

class AIService:
    def __init__(self):
        api_key = os.environ.get('OPENAI_API_KEY')
        if _OPENAI_AVAILABLE and api_key:
            try:
                self.client = openai.OpenAI(api_key=api_key)  # type: ignore[attr-defined]
            except Exception:
                self.client = None
        else:
            self.client = None
        self.model = "gpt-3.5-turbo"
        
    def generate_chat_response(self, message: str, context: List[Dict] = None) -> str:
        """Generate chatbot response using OpenAI"""
        if not self.client:
            return "AI service is not configured. Set OPENAI_API_KEY to enable AI features."
        
        try:
            # Prepare system message
            system_message = """You are SmartEdu AI, an intelligent educational assistant for a college/university. 
            You help students, teachers, and administrators with:
            - Academic questions and course information
            - College policies and procedures
            - Student services and resources
            - General educational guidance
            
            Be helpful, friendly, and professional. If you don't know something, say so and suggest where they might find the information."""
            
            messages = [{"role": "system", "content": system_message}]
            
            # Add context if provided
            if context:
                for msg in context[-5:]:  # Last 5 messages for context
                    messages.append({"role": "user" if msg['is_user'] else "assistant", "content": msg['content']})
            
            # Add current message
            messages.append({"role": "user", "content": message})
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=500,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return f"I'm sorry, I'm having trouble processing your request right now. Please try again later. Error: {str(e)}"
    
    def generate_notes(self, content: str, file_type: str = "text") -> str:
        """Generate summarized notes from content"""
        if not self.client:
            return "AI service is not configured. Set OPENAI_API_KEY to enable AI features."
        
        try:
            system_message = """You are an expert educational assistant. Your task is to create well-organized, 
            comprehensive notes from the provided content. Focus on:
            - Key concepts and main ideas
            - Important definitions and terms
            - Clear structure with headings and subheadings
            - Bullet points for easy reading
            - Summary of key takeaways
            
            Make the notes educational, clear, and easy to understand."""
            
            messages = [
                {"role": "system", "content": system_message},
                {"role": "user", "content": f"Please create comprehensive notes from this {file_type} content:\n\n{content}"}
            ]
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=1000,
                temperature=0.3
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return f"Error generating notes: {str(e)}"
    
    def generate_quiz(self, content: str, num_questions: int = 5) -> List[Dict]:
        """Generate quiz questions from content"""
        if not self.client:
            return [{"error": "AI service is not configured. Set OPENAI_API_KEY to enable AI features."}]
        
        try:
            system_message = """You are an expert educator creating quiz questions. Generate multiple choice questions based on the provided content.
            Each question should have:
            - A clear, well-written question
            - 4 answer options (A, B, C, D)
            - One correct answer
            - An explanation of why the answer is correct
            
            Return the questions in JSON format:
            [
                {
                    "question": "Question text here?",
                    "options": {
                        "A": "Option A",
                        "B": "Option B", 
                        "C": "Option C",
                        "D": "Option D"
                    },
                    "correct_answer": "A",
                    "explanation": "Explanation of why this is correct"
                }
            ]"""
            
            messages = [
                {"role": "system", "content": system_message},
                {"role": "user", "content": f"Generate {num_questions} multiple choice questions from this content:\n\n{content}"}
            ]
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=1500,
                temperature=0.3
            )
            
            # Parse JSON response
            try:
                questions = json.loads(response.choices[0].message.content.strip())
                return questions
            except json.JSONDecodeError:
                return [{"error": "Failed to parse quiz questions"}]
            
        except Exception as e:
            return [{"error": f"Error generating quiz: {str(e)}"}]
    
    def academic_qa(self, question: str, subject: str = "general") -> str:
        """Answer academic questions"""
        if not self.client:
            return "AI service is not configured. Set OPENAI_API_KEY to enable AI features."
        
        try:
            system_message = f"""You are an expert {subject} educator. Answer the academic question with:
            - Clear, accurate information
            - Educational explanations
            - Relevant examples when helpful
            - Professional tone
            
            If the question is outside your expertise, suggest where they might find the information."""
            
            messages = [
                {"role": "system", "content": system_message},
                {"role": "user", "content": question}
            ]
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=800,
                temperature=0.3
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return f"Error answering question: {str(e)}"
    
    def summarize_syllabus(self, syllabus_content: str) -> str:
        """Summarize syllabus content"""
        if not self.client:
            return "AI service is not configured. Set OPENAI_API_KEY to enable AI features."
        
        try:
            system_message = """You are an educational expert. Create a concise, well-organized summary of the syllabus that includes:
            - Course overview and objectives
            - Key topics and modules
            - Important dates and deadlines
            - Assessment methods and grading
            - Required materials and resources
            - Key policies and expectations
            
            Make it easy to read and understand."""
            
            messages = [
                {"role": "system", "content": system_message},
                {"role": "user", "content": f"Please summarize this syllabus:\n\n{syllabus_content}"}
            ]
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=1000,
                temperature=0.3
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return f"Error summarizing syllabus: {str(e)}" 