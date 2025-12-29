# Copyright 2017-2020 Onestein (<https://www.onestein.eu>)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = "sale.order"

    active = fields.Boolean(copy=False, default=True)

    def toggle_active(self):
        # If user is archiving (active -> False), lock first then archive
        to_archive = self.filtered(lambda so: so.active)
        if to_archive:
            # Lock orders before archiving
            to_archive.action_lock()

        return super().toggle_active()