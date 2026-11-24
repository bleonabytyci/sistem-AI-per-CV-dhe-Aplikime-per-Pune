import uuid

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.db import transaction

from .models import CV, CandidateProfile, Company, Job


class RegistrationBaseForm(forms.Form):
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Shkruaj email-in'
        })
    )

    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Shkruaj password-in'
        })
    )

    password2 = forms.CharField(
        label='Konfirmo password-in',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Perserite password-in'
        })
    )

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'Ky email eshte perdorur tashme.'
            )

        return email

    def clean(self):
        cleaned_data = super().clean()

        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')
        email = cleaned_data.get('email')

        if password1 and password2 and password1 != password2:
            self.add_error(
                'password2',
                'Password-at nuk perputhen.'
            )

        if password1:
            user = User(
                username='new-user',
                email=email or ''
            )

            try:
                validate_password(password1, user=user)
            except ValidationError as error:
                self.add_error('password1', error)

        return cleaned_data

    def create_user(self):
        return User.objects.create_user(
            username=f'careerai_{uuid.uuid4().hex}',
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password1']
        )


class CandidateRegistrationForm(RegistrationBaseForm):
    full_name = forms.CharField(
        label='Emri dhe mbiemri',
        max_length=255
    )

    profession = forms.CharField(
        label='Profesioni',
        max_length=255
    )

    experience_years = forms.IntegerField(
        label='Vitet e pervojes',
        min_value=0,
        initial=0
    )

    education = forms.CharField(
        label='Edukimi',
        max_length=255,
        required=False
    )

    @transaction.atomic
    def save(self):
        user = self.create_user()

        CandidateProfile.objects.create(
            user=user,
            full_name=self.cleaned_data['full_name'],
            profession=self.cleaned_data['profession'],
            skills='',
            experience_years=self.cleaned_data['experience_years'],
            education=self.cleaned_data['education']
        )

        return user


class CompanyRegistrationForm(RegistrationBaseForm):
    company_name = forms.CharField(
        label='Emri i kompanise',
        max_length=255
    )

    location = forms.CharField(
        label='Lokacioni',
        max_length=255
    )

    description = forms.CharField(
        label='Pershkrimi i kompanise',
        required=False,
        widget=forms.Textarea(attrs={
            'rows': 4
        })
    )

    @transaction.atomic
    def save(self):
        user = self.create_user()

        Company.objects.create(
            user=user,
            company_name=self.cleaned_data['company_name'],
            location=self.cleaned_data['location'],
            description=self.cleaned_data['description']
        )

        return user


class CVUploadForm(forms.ModelForm):
    class Meta:
        model = CV
        fields = ['file']
        labels = {
            'file': 'Ngarko CV-ne'
        }
        widgets = {
            'file': forms.FileInput(
                attrs={
                    'accept': '.pdf,.docx'
                }
            )
        }

    def clean_file(self):
        file = self.cleaned_data.get('file')

        if file:
            allowed_extensions = ['pdf', 'docx']
            extension = file.name.rsplit('.', 1)[-1].lower()

            if extension not in allowed_extensions:
                raise forms.ValidationError(
                    'Lejohen vetem skedaret PDF dhe DOCX.'
                )

            if file.size > 5 * 1024 * 1024:
                raise forms.ValidationError(
                    'CV-ja nuk mund te jete me e madhe se 5 MB.'
                )

        return file


class EmailLoginForm(forms.Form):
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Shkruaj email-in'
        })
    )

    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Shkruaj password-in'
        })
    )


class JobCreateForm(forms.ModelForm):
    required_skills = forms.CharField(
        label='Aftesite e kerkuara',
        widget=forms.Textarea(attrs={
            'rows': 4,
            'placeholder': 'Shembull: Python, Django, React, Git',
            'class': 'form-control'
        }),
        help_text='Shkruaji aftesite te ndara me presje.'
    )

    class Meta:
        model = Job
        fields = [
            'title',
            'description',
            'location',
            'employment_type'
        ]

    def clean_required_skills(self):
        raw_skills = self.cleaned_data['required_skills']

        skills = [
            skill.strip()
            for skill in raw_skills.replace('\n', ',').split(',')
            if skill.strip()
        ]

        unique_skills = []
        seen = set()

        for skill in skills:
            normalized = skill.casefold()

            if normalized not in seen:
                seen.add(normalized)
                unique_skills.append(skill)

        if not unique_skills:
            raise forms.ValidationError(
                'Duhet te shtosh te pakten nje aftesi.'
            )

        return unique_skills
