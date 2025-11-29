from django.db import models
from django.contrib.auth.models import User



class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    instructors = models.ManyToManyField('Instructor', blank=True)

    def __str__(self):
        return self.title



class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()

    def __str__(self):
        return self.title



class Instructor(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_time = models.BooleanField(default=True)
    total_learners = models.IntegerField(default=0)

    def __str__(self):
        return self.user.username



class Learner(models.Model):
    OCCUPATION_CHOICES = [
        ('student', 'Student'),
        ('developer', 'Developer'),
        ('data_scientist', 'Data Scientist'),
        ('dba', 'Database Admin'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    occupation = models.CharField(max_length=20, choices=OCCUPATION_CHOICES, default='student')
    social_link = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.user.username



class Question(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    content = models.CharField(max_length=200)
    grade = models.IntegerField(default=50)

    def __str__(self):
        return "Питання: " + self.content

    def is_get_score(self, selected_ids):
        """Перевірка чи студент вибрав всі правильні відповіді"""
        all_correct = self.choice_set.filter(is_correct=True).count()
        selected_correct = self.choice_set.filter(is_correct=True, id__in=selected_ids).count()
        return all_correct == selected_correct



class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    content = models.CharField(max_length=200)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f"Вибір: {self.content} ({'Правильний' if self.is_correct else 'Неправильний'})"



class Submission(models.Model):
    exam = models.ForeignKey(Course, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    choices = models.ManyToManyField(Choice)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Submission {self.id} for {self.exam.title} by {self.user.username}"

    def calculate_score(self):
        score = 0
        questions = set(choice.question for choice in self.choices.all())
        for question in questions:
            selected_ids = [c.id for c in self.choices.filter(question=question)]
            if question.is_get_score(selected_ids):
                score += question.grade
        return score
