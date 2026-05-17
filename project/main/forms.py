from django import forms
from .models import Student, Course
from django.core.exceptions import ValidationError


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

        widgets = {
            'first': forms.TextInput(attrs={'class': 'form-control'}),
            'last': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'course': forms.Select(attrs={'class': 'form-control'}),
        }

    def clean_first(self):
        first = self.cleaned_data.get('first')
        if not first.isalpha():
            raise ValidationError('Ism faqat harflardan iborat bolishi kerak!')
        return first

    def clean_last(self):
        last = self.cleaned_data.get('last')
        if not last.isalpha():
            raise ValidationError('Familiya faqat harflardan iborat bolishi kerak!')
        return last

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age < 10 or age > 100:
            raise ValidationError('Yosh 10 dan 100 gacha bolishi kerak!')
        return age


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = '__all__'

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'info': forms.Textarea(attrs={'class': 'form-control'}),
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not name[0].isupper():
            raise ValidationError('Kurs nomi bosh harf bilan boshlanishi kerak!')
        return name