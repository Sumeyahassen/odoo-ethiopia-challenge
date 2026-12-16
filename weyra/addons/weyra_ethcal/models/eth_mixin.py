
from odoo import api, models # type: ignore

from ..utils import ethiopian_date as eth


class WeyraEthMixin(models.AbstractModel):
    """Helpers to show Gregorian dates as Ethiopian dates.

    Inherit it in any model:  _inherit = ["weyra.eth.mixin"]
    """

    _name = "weyra.eth.mixin"
    _description = "Weyra Ethiopian date helpers"

    @api.model
    def eth_format(self, value, lang=None):
        """Return the Ethiopian text of a date. `lang` is 'am' or 'en' (default: user language)."""
        lang = lang or ("am" if (self.env.lang or "").startswith("am") else "en")
        return eth.format_ethiopian(value, lang)
