
import os
import base64
import mimetypes
from pathlib import Path

import requests

from django.utils import timezone

from .models import JobMatchDelivery


def send_match_email(delivery):
    """
    Dergon automatikisht CV-ne te kompania
    kur CareerAI identifikon nje perputhje.
    Cdo CV dergohet vecmas per secilen pozite.
    """

    if delivery.delivery_status == 'sent':
        return True

    match = delivery.match
    cv = delivery.cv

    candidate = match.candidate
    job = match.job
    company = job.company

    recipient_email = company.user.email

    api_key = os.getenv('BREVO_API_KEY')
    sender_email = os.getenv('BREVO_SENDER_EMAIL')
    sender_name = os.getenv('BREVO_SENDER_NAME', 'CareerAI')

    if not cv or not cv.file:
        print("EMAIL ERROR: CV-ja nuk ekziston.")

        delivery.delivery_status = 'failed'
        delivery.save(update_fields=['delivery_status'])

        match.delivery_status = 'failed'
        match.save(update_fields=['delivery_status'])

        return False

    if not api_key or not sender_email or not recipient_email:
        print("BREVO ERROR: Mungojne te dhenat e emailit.")

        delivery.delivery_status = 'failed'
        delivery.save(update_fields=['delivery_status'])

        match.delivery_status = 'failed'
        match.save(update_fields=['delivery_status'])

        return False

    try:
        file_name = Path(cv.file.name).name
        mime_type, _ = mimetypes.guess_type(file_name)

        with cv.file.open('rb') as file:
            file_content = file.read()

        encoded_file = base64.b64encode(
            file_content
        ).decode('utf-8')

        matched_skills = match.matched_skills or []

        payload = {
            'sender': {
                'name': sender_name,
                'email': sender_email,
            },
            'to': [
                {
                    'email': recipient_email,
                    'name': company.company_name,
                }
            ],
            'subject': f'CV e re per poziten: {job.title}',
            'textContent': (
                f'Pershendetje {company.company_name},\n\n'
                f'CareerAI ka identifikuar nje perputhje '
                f'midis profilit te nje kandidati dhe '
                f'pozites suaj: {job.title}.\n\n'
                f'Kandidati: {candidate.full_name}\n'
                f'Perputhja: {match.match_percentage}%\n'
                f'Aftesite e perbashketa: '
                f'{", ".join(matched_skills)}\n\n'
                f'CV-ja e kandidatit eshte bashkengjitur '
                f'ne kete email per shqyrtim.\n\n'
                f'Ky email eshte derguar automatikisht '
                f'nga sistemi CareerAI.\n\n'
                f'CareerAI'
            ),
            'attachment': [
                {
                    'name': file_name,
                    'content': encoded_file,
                }
            ],
        }

        if mime_type:
            payload['attachment'][0]['contentType'] = mime_type

        response = requests.post(
            'https://api.brevo.com/v3/smtp/email',
            headers={
                'accept': 'application/json',
                'api-key': api_key,
                'content-type': 'application/json',
            },
            json=payload,
            timeout=30,
        )

        response.raise_for_status()

        delivery.delivery_status = 'sent'
        delivery.sent_at = timezone.now()
        delivery.save(
            update_fields=['delivery_status', 'sent_at']
        )

        match.delivery_status = 'sent'
        match.sent_at = timezone.now()
        match.save(
            update_fields=['delivery_status', 'sent_at']
        )

        print('BREVO SUCCESS:', response.status_code)

        return True

    except requests.RequestException as error:
        print('BREVO ERROR:', error)

        if error.response is not None:
            print('BREVO RESPONSE:', error.response.text)

        delivery.delivery_status = 'failed'
        delivery.save(update_fields=['delivery_status'])

        match.delivery_status = 'failed'
        match.save(update_fields=['delivery_status'])

        return False

    except Exception as error:
        print('EMAIL ERROR:', error)

        delivery.delivery_status = 'failed'
        delivery.save(update_fields=['delivery_status'])

        match.delivery_status = 'failed'
        match.save(update_fields=['delivery_status'])

        return False
