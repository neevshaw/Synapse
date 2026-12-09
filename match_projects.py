import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

from google import genai
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import json
import re
import time

interests_weight = 0.40
courses_weight = 0.45
projects_weight = 0.15

interests_semantic = 0.6
interests_exact = 0.4

project_score_min = 0.5
project_score_max_number = 3


tech_courses = [
    "Basic AI and Chatbot Development",
    "Mobile App Development for Beginners in Flutter",
    "Data Analysis with Excel and Python",
    "Social Media Automation Tools",
    "Introduction to APIs and HTTP Requests",
    "Introduction to HTML, CSS, and JavaScript",
    "E-commerce and Online Shopping",
    "Advanced Data Collection Techniques",
    "Introduction to Cloud Services (AWS/GCP)",
    "Workflow Automation in Repetitive Business Tasks"
]

interests = [
    "AI and Machine Learning",
    "Creating Mobile Apps",
    "Turning Data into Insights",
    "Growing Online Presence Efficiently",
    "Connecting Different Platforms Together",
    "Building Interactive Websites",
    "Launching Online Stores",
    "Collecting Data Autonomously",
    "Running Projects in the Cloud",
    "Saving Time on Repetitive Tasks",
]



class GoogleEmbedder:
    def __init__(self, api_key):
        self.client = genai.Client(api_key=api_key)

    def get_embedding(self, text):
        if not text.strip():
            return np.zeros((768,))
        response = self.client.models.embed_content(
            model="text-embedding-004",
            contents=text
        )
        return np.array(response.embeddings[0].values)



class ProjectAnalyzer:

    def __init__(self, api_key):
        self.model = genai.Client(api_key=api_key)

    def analyze_project(self, title, short_desc, long_desc, additional_info):
        prompt = f"""Analyze this tech project and extract:
1. Interests a person may need to have from this list: {interests}

Details:
Project Title: {title}
Short Description: {short_desc}
Long Description: {long_desc}
Additional Info: {additional_info}

Return ONLY a JSON object like this:
{{
    "interests": ["interest1", "interest2"]
}}"""

        while True:
            try:
                response = self.model.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )
                text = response.text.strip()
                text = re.sub(r'```json\s*|\s*```', '', text)
                result = json.loads(text)
                result["courses"] = [tech_courses[i] for i in range(len(interests)) if interests[i] in result['interests']]
                return result
            except Exception as e:
                print(f"Error analyzing project: {e}")
                time.sleep(3)


class StudentProjectMatcher:
    def __init__(self, api_key):
        self.embedder = GoogleEmbedder(api_key)
        self.project_analyzer = ProjectAnalyzer(api_key)

    def match_students_to_project(self, project, students, top_n = 5):
        project_analysis = self.project_analyzer.analyze_project(
            project['title'],
            project['short_description'],
            project['long_description'],
            project['additional_info']
        )

        print(f"\nProject: {project['title']}")
        print(f"Description: {project['long_description']}")
        print(f"Required courses: {project_analysis['courses']}")
        print(f"Interests: {project_analysis['interests']}")

        scores = []
        for student in students:
            score = self._calculate_match_score(student, project, project_analysis)
            scores.append((student, score))

        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:top_n]

    def _calculate_match_score(self, student, project, project_analysis):
        interest_score = self._calculate_interest_alignment(student['interests'], project, project_analysis)
        skill_score = self._calculate_skill_match(student['completed_courses'], project_analysis['courses'])
        experience_score = self._calculate_experience_score(student['projects_completed'])

        total_score = (
            interests_weight * interest_score +
            courses_weight * skill_score +
            projects_weight * experience_score
        )
        return total_score

    def _calculate_interest_alignment(self, interests, project, project_analysis):
        interest_text = " ".join(interests)
        project_text = f"{project['title']} {project['short_description']}"

        emb_interest = self.embedder.get_embedding(interest_text).reshape(1, -1)
        emb_project = self.embedder.get_embedding(project_text).reshape(1, -1)

        similarity = cosine_similarity(emb_interest, emb_project)[0][0]

        s_interest = [c.lower() for c in interests]
        p_interest = [c.lower() for c in project_analysis['interests']]
        exact_matches = sum(1 for req in p_interest if req in s_interest) / len(p_interest) if p_interest else 0

        return interests_semantic * ((similarity + 1) / 2) + interests_exact * exact_matches

    def _calculate_skill_match(self, completed_courses, required_courses):
        if not required_courses:
            return 0.5
        completed_lower = [c.lower() for c in completed_courses]
        required_lower = [c.lower() for c in required_courses]
        exact_matches = sum(1 for req in required_lower if req in completed_lower)
        return min(exact_matches / len(required_courses), 1.0)

    def _calculate_experience_score(self, projects_completed):
        if projects_completed == 0:
            return project_score_min
        score = np.log(projects_completed + 1) / np.log(project_score_max_number + 1)
        return project_score_min + ((1 - project_score_min) * min(score, 1.0))



def match(API_KEY, project, students):
    matcher = StudentProjectMatcher(API_KEY)


    matches = matcher.match_students_to_project(project, students, top_n=3)
    output = ""
    output += "TOP STUDENT MATCHES\n"
    for i, (student, score) in enumerate(matches, 1):
        output += (f"\n{i}. {student['name']} - {student['email']}\n")
        output += (f"   Interests: {', '.join(student['interests'])[:50]}...\n")
        output += (f"   Courses: {', '.join(student['completed_courses'])[:50]}...\n")
        output += (f"   Projects Completed: {student['projects_completed']}\n")
    return output