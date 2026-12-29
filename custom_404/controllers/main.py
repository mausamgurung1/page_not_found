import logging

from odoo import _
from odoo.http import route
from odoo.addons.web.controllers.action import Action, MissingActionError

_logger = logging.getLogger(__name__)


class Custom404Action(Action):

    @route()
    def load(self, action_id, context=None):
        try:
            return super().load(action_id, context=context)
        except MissingActionError as exc:
            # Open the animated page instead of the "Missing Action" dialog
            _logger.info("404: %s", exc)
            action = {
                'type': 'ir.actions.client',
                'tag': 'custom_404',
                'name': _('Page not found'),
            }
            if isinstance(action_id, str) and not action_id.isdigit():
                action['path'] = action_id  # keep the typed URL in the address bar
            return action
