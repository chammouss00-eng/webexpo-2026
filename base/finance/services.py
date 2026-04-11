from .models import TaxDue


class TaxService:
    """Service class for handling all tax-related business logic."""

    @staticmethod
    def get_unpaid_taxes_for_user(user_id):
        """
        Retrieve all unpaid tax dues for a specific user.
        
        Args:
            user_id: The ID of the citizen/user
            
        Returns:
            QuerySet of unpaid TaxDue objects ordered by due date
        """
        return TaxDue.objects.filter(
            citizen_id=user_id,
            status__in=['pending', 'overdue']
        ).select_related('tax').order_by('due_date')

    @staticmethod
    def get_unpaid_taxes_summary(user_id):
        """
        Get a summary of unpaid taxes including count and total amount.
        
        Args:
            user_id: The ID of the citizen/user
            
        Returns:
            Dictionary with 'unpaid_dues', 'total_unpaid', and 'total_amount'
        """
        unpaid_dues = TaxService.get_unpaid_taxes_for_user(user_id)
        total_amount = sum(due.amount for due in unpaid_dues)
        
        return {
            'unpaid_dues': unpaid_dues,
            'total_unpaid': unpaid_dues.count(),
            'total_amount': total_amount,
        }

    @staticmethod
    def get_unpaid_taxes_preview(user_id, limit=5):
        """
        Get a limited preview of unpaid taxes.
        
        Args:
            user_id: The ID of the citizen/user
            limit: Maximum number of tax dues to return (default 5)
            
        Returns:
            Dictionary with preview data and count
        """
        unpaid_dues = TaxService.get_unpaid_taxes_for_user(user_id)[:limit]
        return {
            'unpaid_dues': unpaid_dues,
            'unpaid_count': len(unpaid_dues),
        }

    @staticmethod
    def get_tax_due_by_id(tax_due_id, user_id):
        """
        Get a specific tax due record for a user.
        
        Args:
            tax_due_id: The ID of the tax due record
            user_id: The ID of the citizen/user (for security)
            
        Returns:
            TaxDue object or None if not found
        """
        try:
            return TaxDue.objects.select_related('tax').get(
                id=tax_due_id,
                citizen_id=user_id
            )
        except TaxDue.DoesNotExist:
            return None

    @staticmethod
    def get_overdue_taxes_count(user_id):
        """
        Get count of overdue tax dues.
        
        Args:
            user_id: The ID of the citizen/user
            
        Returns:
            Integer count of overdue taxes
        """
        return TaxDue.objects.filter(
            citizen_id=user_id,
            status='overdue'
        ).count()

    @staticmethod
    def get_pending_taxes_count(user_id):
        """
        Get count of pending tax dues.
        
        Args:
            user_id: The ID of the citizen/user
            
        Returns:
            Integer count of pending taxes
        """
        return TaxDue.objects.filter(
            citizen_id=user_id,
            status='pending'
        ).count()
