from django.db import models


class Programme(models.Model):
    # copilot suggested these fields based on what a typical school would need
    name = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.CharField(max_length=100)  # e.g. "6 months", "1 year"
    level = models.CharField(max_length=50)       # e.g. "Beginner", "Intermediate"
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # this makes it easier to see the object name in admin
        return self.name

    class Meta:
        ordering = ['name']  # sort programmes alphabetically


class TeamMember(models.Model):
    name = models.CharField(max_length=200)
    role = models.CharField(max_length=100)
    bio = models.TextField()
    # copilot suggested using a simple emoji/icon instead of image files for now
    avatar_emoji = models.CharField(max_length=10, default='👤')

    def __str__(self):
        return f"{self.name} - {self.role}"
