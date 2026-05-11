import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv(override=True)

def get_llm():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        try:
            import streamlit as st
            api_key = st.secrets["GEMINI_API_KEY"]
        except Exception:
            pass
            
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables or Streamlit secrets.")
    # Use gemini-2.5-flash.
    return ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=api_key, temperature=0.7)

def generate_prd(idea, industry, audience, problem):
    llm = get_llm()
    prompt = PromptTemplate(
        input_variables=["idea", "industry", "audience", "problem"],
        template="""You are an expert Product Manager. Generate a comprehensive Product Requirements Document (PRD) for the following product idea.
        
        Product Idea: {idea}
        Industry: {industry}
        Target Audience: {audience}
        Problem Statement: {problem}
        
        Include the following sections:
        1. Problem Statement
        2. Solution Overview
        3. Target Audience
        4. Key Objectives & Goals
        
        Format the output in clean Markdown."""
    )
    chain = prompt | llm
    return chain.invoke({"idea": idea, "industry": industry, "audience": audience, "problem": problem}).content

def generate_personas(idea, audience):
    llm = get_llm()
    prompt = PromptTemplate(
        input_variables=["idea", "audience"],
        template="""Based on the product idea '{idea}' and the target audience '{audience}', generate 3 detailed user personas.
        
        For each persona, include:
        - Name and Role
        - Age and Demographics
        - Goals
        - Frustrations
        - Behaviors
        
        Format as Markdown."""
    )
    chain = prompt | llm
    return chain.invoke({"idea": idea, "audience": audience}).content

def generate_mvp_features(idea, problem):
    llm = get_llm()
    prompt = PromptTemplate(
        input_variables=["idea", "problem"],
        template="""For the product idea '{idea}' addressing the problem '{problem}', list the core MVP (Minimum Viable Product) features.
        Provide a short description for each feature and explain why it is essential for the MVP.
        Format as Markdown."""
    )
    chain = prompt | llm
    return chain.invoke({"idea": idea, "problem": problem}).content

def generate_prioritization(features):
    llm = get_llm()
    prompt = PromptTemplate(
        input_variables=["features"],
        template="""Given the following list of features, prioritize them using the MoSCoW method (Must have, Should have, Could have, Won't have).
        
        Features:
        {features}
        
        Provide the prioritization in a clear Markdown format."""
    )
    chain = prompt | llm
    return chain.invoke({"features": features}).content

def generate_competitors(idea):
    llm = get_llm()
    prompt = PromptTemplate(
        input_variables=["idea"],
        template="""Identify 3 to 5 real-world competitors or similar products for the following product idea: '{idea}'.
        If there are no direct competitors, list indirect competitors or alternative solutions users currently use.
        For each competitor, provide:
        - Name
        - Key Strengths
        - Key Weaknesses
        - How our product can differentiate
        
        Format as a Markdown table or clearly structured list."""
    )
    chain = prompt | llm
    return chain.invoke({"idea": idea}).content

def generate_sprint_plan(features):
    llm = get_llm()
    prompt = PromptTemplate(
        input_variables=["features"],
        template="""Based on these features:
        {features}
        
        Create a 3-sprint plan to build the MVP.
        For each sprint (Sprint 1, Sprint 2, Sprint 3), list the tasks.
        Also, provide 3-5 Agile User Stories based on these features.
        Format as Markdown."""
    )
    chain = prompt | llm
    return chain.invoke({"features": features}).content
