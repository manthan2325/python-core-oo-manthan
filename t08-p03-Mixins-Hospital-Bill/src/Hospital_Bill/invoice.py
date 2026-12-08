
"""
Problem: Cooperative Mixins for Hospital Invoice
Author: Manthan Hanchate

Demonstrate multiple inheritance, cooperative super(),
method resolution order, and reusable model behaviors.
"""

from datetime import datetime


# Mixin for auditing save operations
class AuditMixin:

    def save(self):
        self.log.append("audit:begin")
        super().save()


# Mixin for adding creation timestamp
class TimestampMixin:

    def save(self):
        self.created_at = datetime.now()
        self.log.append("timestamp:set")
        super().save()


# Mixin for soft deletion
class SoftDeleteMixin:

    def save(self):
        self.log.append("softdelete:check")
        super().save()

    def delete(self):
        self.deleted = True


# Base model
class Base:

    def __init__(self, invoice_id):
        self.invoice_id = invoice_id
        self.log = []
        self.deleted = False

    def save(self):
        self.log.append("base:persisted")


# Invoice combines all the mixins
class Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base):

    pass


# Create and save invoice
inv = Invoice(invoice_id=77)

inv.save()

# Print method resolution order
print([c.__name__ for c in Invoice.__mro__])

# Print execution log
print(inv.log)
