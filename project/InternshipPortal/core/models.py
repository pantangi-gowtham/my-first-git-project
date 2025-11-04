from django.db import models
from django.contrib.auth.models import AbstractUser
class User(AbstractUser):
    ROLE_CHOICES = (
        ("admin", "Admin"),
        ("supervisor", "Supervisor"),
        ("student", "Student"),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="student")
    full_name = models.CharField(max_length=100, blank=True)
class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    supervisor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="projects")
    max_interns = models.IntegerField(default=1)
    def __str__(self):
        return self.title
class InternshipApplication(models.Model):
    STATUS_CHOICES = [
        ("applied", "Applied"),
        ("accepted", "Accepted"),
        ("rejected", "Rejected"),
        ("completed", "Completed"),
    ]
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name="applications")
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="applications")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="applied")
    applied_on = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.student.username} → {self.project.title}"

