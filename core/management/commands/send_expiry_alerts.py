from django.core.management.base import BaseCommand
from django.core.mail import send_mass_mail
from datetime import date, timedelta
from core.models import Resource


class Command(BaseCommand):
    help = 'Send expiry alert emails for resources expiring in the next 7 days'

    def handle(self, *args, **options):
        today = date.today()
        seven_days_later = today + timedelta(days=7)
        
        # Get resources expiring in the next 7 days
        expiring_resources = Resource.objects.filter(
            end_date__gte=today,
            end_date__lte=seven_days_later
        )
        
        if not expiring_resources.exists():
            self.stdout.write(
                self.style.SUCCESS('No resources expiring in the next 7 days.')
            )
            return
        
        # Prepare email messages
        messages = []
        for resource in expiring_resources:
            subject = f'[ValidityTracker] Alert: "{resource.title}" is expiring soon!'
            message = f"""
Hello,

This is an automated alert from ValidityTracker.

The following resource is expiring soon:

    Title: {resource.title}
    Description: {resource.description or 'N/A'}
    Start Date: {resource.start_date}
    End Date: {resource.end_date}
    Days Remaining: {resource.days_remaining}

Please take the necessary action before the expiration date.

Best regards,
ValidityTracker System
            """.strip()
            
            from_email = 'noreply@validitytracker.com'
            recipient_list = [resource.owner_email]
            
            messages.append((subject, message, from_email, recipient_list))
            
            # Also print to console for testing purposes
            self.stdout.write(f"📧 Alert prepared for: {resource.title} -> {resource.owner_email}")
            self.stdout.write(f"   Days remaining: {resource.days_remaining}")
        
        # Send emails (in production, configure EMAIL settings in settings.py)
        # For testing, we just print to console
        try:
            # Uncomment the line below when email backend is configured:
            # send_mass_mail(messages, fail_silently=False)
            self.stdout.write('\n' + '-' * 50)
            self.stdout.write(
                self.style.SUCCESS(
                    f'Successfully processed {len(messages)} expiry alerts!'
                )
            )
            self.stdout.write(
                self.style.WARNING(
                    'Note: Emails are printed to console (email backend not configured).'
                )
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Error sending emails: {e}')
            )
