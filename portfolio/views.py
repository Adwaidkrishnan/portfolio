from django.shortcuts import render
from django.views.generic import View
from django.http import JsonResponse

class AboutMeView(View):
    def get(self,request,*args,**kwargs):
        data={
              "name": "Sajay NJ",
              "role": "Python Django Trainer & Full Stack Developer",
              "experience": "3+ Years",
              "email": "sajay@example.com",
              "location": "Kerala, India",
              "summary": "Passionate trainer focused on real-world Django and full-stack development."
              }
        return JsonResponse(data)
    
class SkillsView(View):
    def get(self,request,*args,**kwargs):
        data={
              "name": "Sajay NJ",
              "role": "Python Django Trainer & Full Stack Developer",
              "experience": "3+ Years",
              "email": "sajay@example.com",
              "location": "Kerala, India",
              "summary": "Passionate trainer focused on real-world Django and full-stack development."
            }
        return JsonResponse(data)
    
class EducationView(View):
    def get(self,request,*args,**kwargs):
        data={
              "skills": [
                {"name": "Python", "level": "Advanced"},
                {"name": "Django", "level": "Advanced"},
                {"name": "Django REST Framework", "level": "Advanced"},
                {"name": "React", "level": "Intermediate"},
                {"name": "MySQL", "level": "Advanced"},
                {"name": "PostgreSQL", "level": "Intermediate"}
              ]
            }
        return JsonResponse(data)
    
    
class HobbiesView(View):
    def get(self,request,*args,**kwargs):
        data={
              "hobbies": [
              "Teaching & Mentoring",
              "Building Side Projects",
              "Playing Cricket",
              "Reading Tech Blogs",
              "Content Creation"
                        ]
              }
        return JsonResponse(data)
    
class ProjectsView(View):
    def get(self,request,*args,**kwargs):
        data={
                "projects": [
                  {
                    "title": "Learning Management System",
                    "tech_stack": ["Django", "DRF", "HTML", "Bootstrap"],
                    "description": "Udemy-like platform with instructor and student modules."
                  },
                  {
                    "title": "Real Estate Management App",
                    "tech_stack": ["Django REST Framework", "React"],
                    "description": "CRUD-based property management system with image upload."
                  },
                  {
                    "title": "Social Media Application",
                    "tech_stack": ["Django", "React"],
                    "description": "Post, like, comment features with JWT authentication."
                  }
                          ]
              }
        return JsonResponse(data)



    


