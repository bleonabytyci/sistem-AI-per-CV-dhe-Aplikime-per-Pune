
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction

from .forms import (
    CVUploadForm,
    CandidateRegistrationForm,
    CompanyRegistrationForm,
    EmailLoginForm,
    JobCreateForm
)

from .models import (
    JobRequirement,
    JobMatch,
    JobMatchDelivery
)

from .utils import extract_text_from_cv, extract_skills_from_cv
from .matching import calculate_job_matches
from .email_service import send_match_email


@login_required(login_url='candidate_login')
def upload_cv(request):
    if not hasattr(request.user, 'candidate_profile'):
        messages.error(
            request,
            'Kjo faqe eshte vetem per kandidatet.'
        )
        return redirect('home')

    candidate = request.user.candidate_profile

    if request.method == 'POST':
        form = CVUploadForm(request.POST, request.FILES)

        if form.is_valid():
            cv = form.save(commit=False)
            cv.candidate = candidate
            cv.save()

            try:
                with cv.file.open('rb') as file:
                    cv.extracted_text = extract_text_from_cv(file)

                skills = extract_skills_from_cv(cv.extracted_text)

                candidate.skills = ', '.join(skills)
                candidate.save(update_fields=['skills'])

                cv.save(update_fields=['extracted_text'])

                # Gjej perputhjet me vendet aktive te punes.
                matches = calculate_job_matches(candidate)

                sent_count = 0
                failed_count = 0
                already_sent_count = 0

                # Krijo nje regjistrim te vecante per cdo CV
                # dhe per cdo pozite qe perputhet.
                for match in matches:

                    delivery, created = JobMatchDelivery.objects.get_or_create(
                        match=match,
                        cv=cv
                    )

                    # Nese kjo CV i eshte derguar me pare
                    # kesaj pozite, mos e dergo perseri.
                    if delivery.delivery_status == 'sent':
                        already_sent_count += 1
                        continue

                    # Dergo automatikisht CV-ne te kompania.
                    if send_match_email(delivery):
                        sent_count += 1
                    else:
                        failed_count += 1

                messages.success(
                    request,
                    f'CV-ja u analizua me sukses! '
                    f'Aftesite e identifikuara: '
                    f'{", ".join(skills) if skills else "Asnje."} '
                    f'U gjeten {len(matches)} perputhje. '
                    f'CV-ja u dergua automatikisht te '
                    f'{sent_count} kompani.'
                )

                if already_sent_count:
                    messages.info(
                        request,
                        f'{already_sent_count} dergime '
                        f'per kete CV ishin kryer me pare.'
                    )

                if failed_count:
                    messages.warning(
                        request,
                        f'Dergimi i CV-se deshtoi per '
                        f'{failed_count} perputhje. '
                        f'Kontrollo konfigurimin e emailit.'
                    )

                if not matches:
                    messages.info(
                        request,
                        'Nuk u gjet asnje perputhje me '
                        'aftesite e vendeve aktive te punes.'
                    )

            except Exception as error:
                print('CV ANALYSIS ERROR:', error)

                messages.warning(
                    request,
                    'CV-ja u ngarkua, por analiza ose '
                    'procesi i perputhjes nuk mundi te perfundonte.'
                )

            return redirect('candidate_dashboard')

    else:
        form = CVUploadForm()

    return render(
        request,
        'accounts/upload_cv.html',
        {'form': form}
    )


def candidate_register(request):
    if request.method == 'POST':
        form = CandidateRegistrationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Llogaria e kandidatit u krijua me sukses!'
            )

            return redirect('candidate_login')

    else:
        form = CandidateRegistrationForm()

    return render(
        request,
        'accounts/register_candidate.html',
        {'form': form}
    )


def company_register(request):
    if request.method == 'POST':
        form = CompanyRegistrationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Llogaria e kompanise u krijua me sukses!'
            )

            return redirect('company_login')

    else:
        form = CompanyRegistrationForm()

    return render(
        request,
        'accounts/register_company.html',
        {'form': form}
    )


def role_login(request, role):
    if role not in ['candidate', 'company']:
        return redirect('home')

    if request.method == 'POST':
        form = EmailLoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            user_record = User.objects.filter(
                email__iexact=email
            ).first()

            if user_record:
                user = authenticate(
                    request,
                    username=user_record.username,
                    password=password
                )
            else:
                user = None

            if user is None:
                messages.error(
                    request,
                    'Email ose password i pasakte.'
                )

            elif role == 'candidate' and not hasattr(
                user, 'candidate_profile'
            ):
                messages.error(
                    request,
                    'Kjo llogari nuk eshte regjistruar si kandidat.'
                )

            elif role == 'company' and not hasattr(
                user, 'company_profile'
            ):
                messages.error(
                    request,
                    'Kjo llogari nuk eshte regjistruar si kompani.'
                )

            else:
                login(request, user)

                if role == 'candidate':
                    return redirect('candidate_dashboard')

                return redirect('company_dashboard')

    else:
        form = EmailLoginForm()

    return render(
        request,
        'accounts/login.html',
        {
            'form': form,
            'role': role
        }
    )


@login_required(login_url='candidate_login')
def candidate_dashboard(request):
    if not hasattr(request.user, 'candidate_profile'):
        messages.error(
            request,
            'Kjo faqe eshte vetem per kandidatet.'
        )
        return redirect('home')

    candidate = request.user.candidate_profile

    cvs = candidate.cvs.all().order_by('-uploaded_at')

    matches = JobMatch.objects.filter(
        candidate=candidate
    ).select_related(
        'job',
        'job__company'
    ).order_by('-match_percentage')

    notifications = request.user.notifications.all().order_by(
        '-created_at'
    )[:5]

    return render(
        request,
        'accounts/candidate_dashboard.html',
        {
            'candidate': candidate,
            'cvs': cvs,
            'matches': matches,
            'notifications': notifications,
            'total_matches': matches.count(),
            'total_cvs': cvs.count(),
            'latest_cv': cvs.first(),
        }
    )


@login_required(login_url='company_login')
def company_dashboard(request):
    if not hasattr(request.user, 'company_profile'):
        messages.error(
            request,
            'Kjo faqe eshte vetem per kompanite.'
        )
        return redirect('home')

    company = request.user.company_profile

    jobs = company.jobs.all().order_by('-created_at')

    return render(
        request,
        'accounts/company_dashboard.html',
        {
            'company': company,
            'jobs': jobs
        }
    )


@login_required(login_url='company_login')
def company_create_job(request):
    if not hasattr(request.user, 'company_profile'):
        messages.error(
            request,
            'Vetem kompanite mund te publikojne vende pune.'
        )
        return redirect('home')

    company = request.user.company_profile

    if request.method == 'POST':
        form = JobCreateForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                job = form.save(commit=False)
                job.company = company
                job.save()

                skills = form.cleaned_data['required_skills']

                JobRequirement.objects.bulk_create([
                    JobRequirement(
                        job=job,
                        skill_name=skill
                    )
                    for skill in skills
                ])

            messages.success(
                request,
                'Vendi i punes u publikua me sukses!'
            )

            return redirect('company_dashboard')

    else:
        form = JobCreateForm()

    return render(
        request,
        'accounts/create_job.html',
        {
            'form': form,
            'company': company
        }
    )
