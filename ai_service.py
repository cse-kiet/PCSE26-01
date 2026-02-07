import google.generativeai as genai
from flask import current_app
import os

class AIService:
    def __init__(self):
        self.api_key = None
        self.model = None

    def configure(self):
        """Configure the Gemini API with the key from app config."""
        self.api_key = current_app.config.get('GEMINI_API_KEY')
        if not self.api_key:
            current_app.logger.warning("GEMINI_API_KEY not found in configuration.")
            return False
        
        try:
            genai.configure(api_key=self.api_key)
            # Use a model that's confirmed to be available
            self.model = genai.GenerativeModel('models/gemini-flash-latest')
            return True
        except Exception as e:
            current_app.logger.error(f"Error configuring Gemini API: {str(e)}")
            return False

    def get_response(self, prompt, context=None):
        """
        Get a response from the AI model.
        
        Args:
            prompt (str): The user's question or prompt.
            context (str, optional): Additional context (e.g., health data) to provide to the model.
            
        Returns:
            str: The AI's response.
        """
        if not self.model:
            if not self.configure():
                return "I'm sorry, but I haven't been configured correctly. Please check the API key."

        try:
            full_prompt = prompt
            if context:
                full_prompt = f"Context: {context}\n\nQuestion: {prompt}"
            
            response = self.model.generate_content(full_prompt)
            return response.text
        except Exception as e:
            current_app.logger.error(f"Error generating AI response: {str(e)}")
            return "I'm sorry, I encountered an error while processing your request. Please try again later."

    def analyze_health_report(self, health_data, glucose_readings):
        """
        Analyze user's health data and provide insights.
        
        Args:
            health_data (HealthData): User's health profile.
            glucose_readings (list): List of recent glucose readings.
            
        Returns:
            str: Analysis and recommendations.
        """
        if not self.model:
            if not self.configure():
                return "AI service not configured."

        try:
            # Format health data for the prompt
            profile_summary = f"""
            Age: {health_data.age}
            Gender: {health_data.gender}
            BMI: {health_data.bmi} ({health_data.bmi_category})
            Hypertension: {'Yes' if health_data.hypertension else 'No'}
            Heart Disease: {'Yes' if health_data.heart_disease else 'No'}
            Smoking Status: {health_data.smoking_status}
            Average Glucose: {health_data.avg_glucose_level}
            """
            
            readings_summary = "Recent Glucose Readings:\n"
            if glucose_readings:
                for r in glucose_readings[:5]:  # Use last 5 readings
                    readings_summary += f"- {r.glucose_level} mg/dL ({r.reading_type}) on {r.timestamp.strftime('%Y-%m-%d')}\n"
            else:
                readings_summary += "No recent readings available.\n"

            prompt = f"""
            You are a helpful medical assistant. Please analyze the following health profile and provide:
            1. A summary of the user's stroke risk factors.
            2. Personalized lifestyle recommendations to reduce stroke risk.
            3. Specific advice based on their glucose levels.
            
            Health Profile:
            {profile_summary}
            
            {readings_summary}
            
            Disclaimer: Always advise the user to consult with a healthcare professional.
            """
            
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            current_app.logger.error(f"Error analyzing health report: {str(e)}")
            return "Unable to generate analysis at this time."

# Singleton instance
ai_service = AIService()
