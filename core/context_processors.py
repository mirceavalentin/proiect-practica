from datetime import date, timedelta
from .models import Resource


def expiring_resources(request):
    """
    Context processor that makes 'expiring_count' and 'expiring_resources' available globally.
    Counts and lists resources expiring in the next 7 days (including today).
    """
    today = date.today()
    seven_days_later = today + timedelta(days=7)
    
    expiring_list = Resource.objects.filter(
        end_date__gte=today,
        end_date__lte=seven_days_later
    ).order_by('end_date')[:10]  # Limit to 10 for dropdown
    
    return {
        'expiring_count': expiring_list.count(),
        'expiring_resources_list': expiring_list
    }

