"""
Main Application for AI Career Co-Pilot
This is the entry point for the Streamlit-based multi-agent career guidance system.
"""

import streamlit as st
import os
import sys
from typing import Dict, Any

# Add the current directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents import ResumeReviewAgent, JobMatchingAgent, InterviewSimulatorAgent
from a2a_protocol import send_a2a_message, receive_a2a_messages
from memory import create_user_session, get_session_data, update_session_data, store_user_profile
from observability import log_interaction, increment_metric, get_system_metrics

# Initialize session state
if 'session_id' not in st.session_state:
    st.session_state.session_id = create_user_session("user")

# Use a mock API key for simulation
st.session_state.api_key = "MOCK_API_KEY"

if 'resume_text' not in st.session_state:
    st.session_state.resume_text = ""

if 'job_matches' not in st.session_state:
    st.session_state.job_matches = []

if 'interview_questions' not in st.session_state:
    st.session_state.interview_questions = []

if 'current_question_index' not in st.session_state:
    st.session_state.current_question_index = 0

if 'interview_answers' not in st.session_state:
    st.session_state.interview_answers = {}

# Page configuration
st.set_page_config(
    page_title="AI Career Co-Pilot",
    page_icon="✈️",
    layout="wide"
)

# Title and description
st.title("✈️ AI Career Co-Pilot")
st.markdown("""
Welcome to your personal AI-powered career assistant! This multi-agent system will help you:
- Review and optimize your resume
- Find matching job opportunities
- Practice interview questions
""")

# Sidebar
with st.sidebar:
    st.header("AI Career Co-Pilot")
    st.success("System ready for use!")
    
    # Display session info
    st.divider()
    st.subheader("Session Info")
    st.write(f"Session ID: {st.session_state.session_id}")
    st.caption("Powered by Multi-Agent System")

# Main tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "📄 Resume Review", 
    "💼 Job Matching", 
    "🎤 Interview Practice", 
    "📊 Analytics"
])

# Tab 1: Resume Review
with tab1:
    st.header("📄 Resume Review")
    
    # Initialize agents
    resume_agent = ResumeReviewAgent()
    resume_agent.configure_model(st.session_state.api_key)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Upload or Paste Your Resume")
        resume_text = st.text_area(
            "Paste your resume text here:",
            height=300,
            value=st.session_state.resume_text,
            placeholder="Paste your resume content here..."
        )
        
        st.session_state.resume_text = resume_text
        
        uploaded_file = st.file_uploader("Or upload a text file", type=["txt"])
        if uploaded_file is not None:
            resume_text = uploaded_file.read().decode("utf-8")
            st.session_state.resume_text = resume_text
            
        if st.button("Analyze Resume", type="primary"):
            if resume_text.strip():
                with st.spinner("Analyzing your resume..."):
                    # Log interaction
                    log_interaction("ResumeReviewAgent", "resume_analysis", 
                                  {"resume_length": len(resume_text)})
                    increment_metric("resume_analyses")
                    
                    # Analyze resume
                    feedback = resume_agent.review_resume(resume_text)
                    
                    if "error" in feedback:
                        st.error(f"Error analyzing resume: {feedback['error']}")
                    else:
                        st.session_state.resume_feedback = feedback
                        st.success("Analysis complete!")
            else:
                st.warning("Please provide your resume text first")
                
    with col2:
        st.subheader("Feedback")
        if "resume_feedback" in st.session_state:
            feedback = st.session_state.resume_feedback
            
            # Overall Score
            st.metric("Overall Score", f"{feedback['overall_score']}/100")
            
            # Strengths
            st.subheader("Strengths")
            for strength in feedback["strengths"]:
                st.markdown(f"✅ {strength}")
                
            # Weaknesses
            st.subheader("Areas for Improvement")
            for weakness in feedback["weaknesses"]:
                st.markdown(f"⚠️ {weakness}")
                
            # Suggestions
            st.subheader("Suggestions")
            for suggestion in feedback["suggestions"]:
                st.markdown(f"💡 {suggestion}")
                
            # ATS Compatibility
            st.subheader("ATS Compatibility")
            st.progress(feedback["ats_compatibility"]/100)
            st.caption(f"Score: {feedback['ats_compatibility']}/100")
        else:
            st.info("Submit your resume for detailed feedback")

# Tab 2: Job Matching
with tab2:
    st.header("💼 Job Matching")
    
    # Initialize agents
    job_agent = JobMatchingAgent()
    job_agent.configure_model(st.session_state.api_key)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Job Search")
        job_keywords = st.text_input("Job keywords", placeholder="e.g., python developer, data scientist")
        job_location = st.text_input("Location", placeholder="e.g., New York, remote")
        
        if st.button("Search Jobs", type="primary"):
            if job_keywords:
                with st.spinner("Searching for jobs..."):
                    # Log interaction
                    log_interaction("JobMatchingAgent", "job_search", 
                                  {"keywords": job_keywords, "location": job_location})
                    increment_metric("job_searches")
                    
                    # Search jobs
                    matches = job_agent.search_jobs(job_keywords, job_location)
                    st.session_state.job_matches = matches
                    st.success(f"Found {len(matches)} job matches!")
            else:
                st.warning("Please enter job keywords")
                
    with col2:
        st.subheader("Job Matches")
        if st.session_state.job_matches:
            for i, job in enumerate(st.session_state.job_matches):
                with st.expander(f"**{job['title']}** at {job['company']}"):
                    st.markdown(f"📍 **Location:** {job['location']}")
                    st.markdown(f"💰 **Salary:** {job['salary']}")
                    st.markdown(f"📝 **Description:** {job['description']}")
                    st.link_button("Apply Now", job["url"])
        else:
            st.info("Search for jobs to see matches")

# Tab 3: Interview Practice
with tab3:
    st.header("🎤 Interview Practice")
    
    # Initialize agents
    interview_agent = InterviewSimulatorAgent()
    interview_agent.configure_model(st.session_state.api_key)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Generate Questions")
        job_desc = st.text_area("Paste job description:", height=200,
                              placeholder="Paste the job description to generate relevant interview questions...")
        
        num_questions = st.slider("Number of questions", 3, 10, 5)
        
        if st.button("Generate Interview Questions", type="primary"):
            if job_desc:
                with st.spinner("Generating interview questions..."):
                    # Log interaction
                    log_interaction("InterviewSimulatorAgent", "question_generation", 
                                  {"desc_length": len(job_desc), "num_questions": num_questions})
                    increment_metric("interview_sessions")
                    
                    # Generate questions
                    questions = interview_agent.generate_questions(job_desc, num_questions)
                    st.session_state.interview_questions = questions
                    st.session_state.current_question_index = 0
                    st.session_state.interview_answers = {}
                    st.success(f"Generated {len(questions)} questions!")
            else:
                st.warning("Please provide a job description")
                
    with col2:
        st.subheader("Practice Interview")
        if st.session_state.interview_questions:
            # Navigation
            col_nav1, col_nav2, col_nav3 = st.columns([1, 2, 1])
            with col_nav1:
                if st.button("◀ Previous") and st.session_state.current_question_index > 0:
                    st.session_state.current_question_index -= 1
                    
            with col_nav2:
                st.markdown(f"**Question {st.session_state.current_question_index + 1} of {len(st.session_state.interview_questions)}**")
                
            with col_nav3:
                if st.button("Next ▶") and st.session_state.current_question_index < len(st.session_state.interview_questions) - 1:
                    st.session_state.current_question_index += 1
            
            # Current question
            current_q_idx = st.session_state.current_question_index
            current_question = st.session_state.interview_questions[current_q_idx]
            st.markdown(f"### {current_question}")
            
            # Answer area
            answer_key = f"answer_{current_q_idx}"
            answer = st.text_area("Your answer:", 
                                value=st.session_state.interview_answers.get(answer_key, ""),
                                height=150,
                                key=answer_key)
            
            # Save answer
            st.session_state.interview_answers[answer_key] = answer
            
            # Evaluate answer
            if st.button("Evaluate Answer"):
                if answer:
                    with st.spinner("Evaluating your answer..."):
                        # Log interaction
                        log_interaction("InterviewSimulatorAgent", "answer_evaluation", 
                                      {"question_idx": current_q_idx})
                        
                        # Evaluate answer
                        evaluation = interview_agent.evaluate_answer(current_question, answer)
                        
                        # Store evaluation
                        eval_key = f"eval_{current_q_idx}"
                        st.session_state.interview_answers[eval_key] = evaluation
                        
                        st.success("Evaluation complete!")
                else:
                    st.warning("Please provide your answer first")
            
            # Show evaluation if available
            eval_key = f"eval_{current_q_idx}"
            if eval_key in st.session_state.interview_answers:
                evaluation = st.session_state.interview_answers[eval_key]
                st.divider()
                st.markdown("### Evaluation")
                st.metric("Score", f"{evaluation['score']}/10")
                
                col_eval1, col_eval2 = st.columns(2)
                with col_eval1:
                    st.subheader("Strengths")
                    for strength in evaluation["strengths"]:
                        st.markdown(f"✅ {strength}")
                        
                with col_eval2:
                    st.subheader("Areas for Improvement")
                    for area in evaluation["areas_for_improvement"]:
                        st.markdown(f"⚠️ {area}")
                        
                st.subheader("Suggestions")
                for suggestion in evaluation["suggestions"]:
                    st.markdown(f"💡 {suggestion}")
        else:
            st.info("Generate interview questions to begin practice")

# Tab 4: Analytics
with tab4:
    st.header("📊 System Analytics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Metrics")
        metrics = get_system_metrics()
        if metrics:
            for name, metric in metrics.items():
                if metric["type"] == "counter":
                    st.metric(name.replace("_", " ").title(), metric["value"])
                elif metric["type"] == "gauge":
                    st.metric(name.replace("_", " ").title(), metric["value"])
        else:
            st.info("No metrics collected yet")
            
    with col2:
        st.subheader("Session Data")
        session_data = get_session_data(st.session_state.session_id)
        if session_data:
            st.json(session_data)
        else:
            st.info("No session data available")

# Footer
st.divider()
st.caption("AI Career Co-Pilot - Powered by Google Gemini & Multi-Agent System")