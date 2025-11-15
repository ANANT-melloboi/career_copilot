"""
Multi-Agent System for AI Career Co-Pilot
This module defines the various agents used in the career guidance system.
"""

import google.generativeai as genai
from typing import Dict, List, Any
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class BaseAgent:
    """Base class for all agents in the system."""
    
    def __init__(self, name: str, model_name: str = "gemini-pro"):
        self.name = name
        self.model_name = model_name
        self.model = None
        self.history = []
        
    def configure_model(self, api_key: str):
        """Configure the generative AI model."""
        try:
            # For simulation, we don't actually configure the model
            # but we'll set a flag to indicate it's configured
            self.model = "SIMULATED_MODEL"
            logger.info(f"{self.name} configured with simulated model {self.model_name}")
        except Exception as e:
            logger.error(f"Error configuring model for {self.name}: {str(e)}")
            raise
    
    def add_to_history(self, role: str, content: str):
        """Add interaction to conversation history."""
        self.history.append({"role": role, "content": content})
        
    def get_history(self) -> List[Dict[str, str]]:
        """Get conversation history."""
        return self.history
    
    def clear_history(self):
        """Clear conversation history."""
        self.history = []

class ResumeReviewAgent(BaseAgent):
    """Agent responsible for reviewing resumes and providing feedback."""
    
    def __init__(self):
        super().__init__("Resume Review Agent")
        
    def review_resume(self, resume_text: str) -> Dict[str, Any]:
        """Review a resume and provide feedback."""
        # In simulation mode, we don't need a real model
        
        try:
            self.add_to_history("user", resume_text)
            # Simulate API response
            response_text = "Simulated response"
            self.add_to_history("assistant", response_text)
            
            # Return sample feedback
            return {
                "overall_score": 85,
                "strengths": ["Clear format", "Relevant experience"],
                "weaknesses": ["Missing some keywords", "Could use more quantifiable achievements"],
                "suggestions": ["Add more metrics to experience section", "Include relevant certifications"],
                "ats_compatibility": 78
            }
        except Exception as e:
            logger.error(f"Error in resume review: {str(e)}")
            return {
                "error": f"Failed to review resume: {str(e)}"
            }

class JobMatchingAgent(BaseAgent):
    """Agent responsible for matching candidates with jobs."""
    
    def __init__(self):
        super().__init__("Job Matching Agent")
        
    def search_jobs(self, keywords: str, location: str = "remote") -> List[Dict[str, Any]]:
        """Search for jobs based on keywords and location."""
        # In a real implementation, this would connect to job APIs
        # For now, we'll return sample data
        return [
            {
                "title": "Senior Python Developer",
                "company": "Tech Corp",
                "location": "San Francisco, CA",
                "description": "Looking for experienced Python developer with Django experience",
                "salary": "$120,000 - $150,000",
                "url": "https://example.com/job1"
            },
            {
                "title": "Data Scientist",
                "company": "Data Insights Inc",
                "location": "New York, NY",
                "description": "Seeking data scientist with machine learning expertise",
                "salary": "$110,000 - $140,000",
                "url": "https://example.com/job2"
            },
            {
                "title": "Machine Learning Engineer",
                "company": "AI Solutions",
                "location": "remote",
                "description": "ML engineer with TensorFlow/PyTorch experience needed",
                "salary": "$130,000 - $160,000",
                "url": "https://example.com/job3"
            }
        ]
        
    def match_candidate(self, candidate_profile: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Match a candidate profile with relevant jobs."""
        # In simulation mode, we don't need a real model
        
        try:
            self.add_to_history("user", str(candidate_profile))
            # Simulate API response
            response_text = "Simulated response"
            self.add_to_history("assistant", response_text)
            
            # Return sample data for now
            return self.search_jobs("python developer")
        except Exception as e:
            logger.error(f"Error in job matching: {str(e)}")
            return []

class InterviewSimulatorAgent(BaseAgent):
    """Agent responsible for conducting interview simulations."""
    
    def __init__(self):
        super().__init__("Interview Simulator Agent", "gemini-pro")
        
    def generate_questions(self, job_description: str, num_questions: int = 5) -> List[str]:
        """Generate interview questions based on job description."""
        # In simulation mode, we don't need a real model
        
        try:
            self.add_to_history("user", job_description)
            # Simulate API response
            response_text = "Simulated response"
            self.add_to_history("assistant", response_text)
            
            # Return sample questions
            questions = [
                "Tell me about a time you had to solve a difficult technical problem.",
                "What interests you most about this role and our company?",
                "How do you handle working under pressure or tight deadlines?",
                "Explain a technical concept related to this position.",
                "Describe a situation where you had to work with a difficult team member."
            ]
            return questions
        except Exception as e:
            logger.error(f"Error generating interview questions: {str(e)}")
            return [
                "Can you tell me about yourself?",
                "Why do you want to work here?",
                "What are your strengths and weaknesses?",
                "Where do you see yourself in 5 years?",
                "Do you have any questions for us?"
            ]
            
    def evaluate_answer(self, question: str, answer: str) -> Dict[str, Any]:
        """Evaluate a candidate's answer to an interview question."""
        # In simulation mode, we don't need a real model
        
        try:
            self.add_to_history("user", f"Question: {question}\nAnswer: {answer}")
            # Simulate API response
            response_text = "Simulated response"
            self.add_to_history("assistant", response_text)
            
            # Return sample evaluation for now
            return {
                "score": 8,
                "strengths": ["Good structure", "Relevant examples"],
                "areas_for_improvement": ["Could be more specific", "Add metrics where possible"],
                "suggestions": ["Use the STAR method more explicitly", "Include quantifiable results"]
            }
        except Exception as e:
            logger.error(f"Error evaluating interview answer: {str(e)}")
            return {
                "score": 5,
                "strengths": ["Basic response provided"],
                "areas_for_improvement": ["Needs more detail and structure"],
                "suggestions": ["Practice using the STAR method for behavioral questions"]
            }