from django.db import models
from django.utils import timezone
from datetime import date


class Resource(models.Model):
    """
    Model for tracking resource validity (contracts, documents, etc.)
    with expiration tracking and alerts.
    """
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    start_date = models.DateField()
    end_date = models.DateField(db_index=True)
    owner_email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['end_date']
        verbose_name = 'Resource'
        verbose_name_plural = 'Resources'

    def __str__(self):
        return self.title

    @property
    def days_remaining(self):
        """Returns the number of days until expiration."""
        delta = self.end_date - date.today()
        return delta.days

    @property
    def is_expiring_soon(self):
        """Returns True if the resource expires within 7 days (but is not yet expired)."""
        return 0 <= self.days_remaining <= 7

    @property
    def status_color(self):
        """
        Returns a Bootstrap color class based on expiration status:
        - 'danger' if expired (days_remaining < 0)
        - 'warning' if expiring soon (0-7 days)
        - 'success' if valid (more than 7 days)
        """
        if self.days_remaining < 0:
            return 'danger'
        elif self.is_expiring_soon:
            return 'warning'
        else:
            return 'success'
